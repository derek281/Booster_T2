# Source atlas · Part 90

[Complete project analysis](../../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md) · [Section 10 index](../10_source_atlas.md) · [Previous part](part_089.md)

<a id="f-05ab2894ab1352"></a>

#### 10.1248 Booster_T2/tools/t2_simulated_pickup.py

- Package and format — · python · mode depends on caller. 169 lines.
- Role Script a two-palm Revo2 pickup for the simulated corridor football..
- Entry Python import / console entry point if registered.
- References [Booster_T2/tools/t2_revo2_model.py](part_089.md#f-6a17120865fa8e).
- Referenced by [Booster_T2/tools/run_t2_gazebo_walk.py](part_089.md#f-b5896f9323314c).
- Definitions split_football L19, SimulatedPickup L36, __init__ L39, mirrored_pose L67, solve_palm L81, begin L99, cancel L125, update L129, grasp_geometry_in_base L152, lifted L168, residual L86.

**Original source with line numbers**

```python
    1  """Script a two-palm Revo2 pickup for the simulated corridor football."""
    2  
    3  from xml.etree import ElementTree as ET
    4  
    5  import mujoco
    6  import numpy as np
    7  from scipy.optimize import least_squares
    8  from scipy.spatial.transform import Rotation
    9  
   10  from t2_revo2_model import mujoco_description
   11  
   12  
   13  BALL_MODEL = "mission_football"
   14  SIDES = ("left", "right")
   15  ARM_JOINTS = ("shoulder_pitch", "shoulder_roll", "elbow_pitch", "elbow_yaw",
   16                "wrist_pitch", "wrist_yaw", "wrist_roll")
   17  
   18  
   19  def split_football(world):
   20      display = world.find("model[@name='sports_balls']/link")
   21      visual = display.find("visual[@name='football']")
   22      pose = visual.find("pose")
   23      model = ET.SubElement(world, "model", name=BALL_MODEL)
   24      ET.SubElement(model, "static").text = "true"
   25      origin = tuple(map(float, pose.text.split()[:3]))
   26      ET.SubElement(model, "pose").text = pose.text
   27      link = ET.SubElement(model, "link", name="ball")
   28      visual.remove(pose)
   29      display.remove(visual)
   30      link.append(visual)
   31      collision = display.find("collision[@name='football_collision']")
   32      display.remove(collision)
   33      return origin
   34  
   35  
   36  class SimulatedPickup:
   37      """Render arm IK and a grasp attachment while the gait owns the base dynamics."""
   38  
   39      def __init__(self, controller, ball_position):
   40          self.model = mujoco_description().compile()
   41          self.data = mujoco.MjData(self.model)
   42          self.trunk = self.model.body("trunk").id
   43          self.waist = self.model.joint("waist_pitch_joint").qposadr[0]
   44          self.waist_pivot = self.model.body("waist_pitch_link").pos.copy()
   45          self.lean = 0.66
   46          source = controller.mj_model
   47          common = [source.joint(i).name for i in range(1, source.njnt)]
   48          self.source_qpos = [source.joint(name).qposadr[0] for name in common]
   49          self.target_qpos = [self.model.joint(name).qposadr[0] for name in common]
   50          self.arms = np.asarray([[self.model.joint(f"{side}_{name}_joint").id
   51                                   for name in ARM_JOINTS] for side in SIDES])
   52          self.addresses = self.model.jnt_qposadr[self.arms]
   53          self.fingers = [i for i in range(self.model.njnt) if self.model.joint(i).name not in common]
   54          self.hand_bodies = {self.model.jnt_bodyid[index] for index in self.fingers}
   55          for side in SIDES:
   56              for suffix in ("base_link", "wrist_roll_link", "wrist_yaw_link", "wrist_pitch_link"):
   57                  self.hand_bodies.add(self.model.body(f"{side}_{suffix}").id)
   58          self.ball = np.array(ball_position, dtype=float)
   59          self.started = None
   60          self.reach = None
   61          self.carry = None
   62          self.held = False
   63          self.ball_offset = None
   64          self.source = controller.mj_data
   65          self.update()
   66  
   67      def mirrored_pose(self, lean=0.):
   68          trunk = self.source.body("trunk")
   69          self.model.body_pos[self.trunk] = trunk.xpos
   70          self.model.body_quat[self.trunk] = trunk.xquat
   71          self.data.qpos[self.target_qpos] = self.source.qpos[self.source_qpos]
   72          if lean:
   73              q = trunk.xquat
   74              base = Rotation.from_quat((q[1], q[2], q[3], q[0]))
   75              pitched = base * Rotation.from_euler("y", lean)
   76              x, y, z, w = pitched.as_quat()
   77              self.model.body_quat[self.trunk] = (w, x, y, z)
   78              self.model.body_pos[self.trunk] += base.apply(self.waist_pivot) - pitched.apply(self.waist_pivot)
   79              self.data.qpos[self.waist] -= lean
   80  
   81      def solve_palm(self, side, ids, addresses, target, inward):
   82          palm = self.data.body(f"{side}_base_link")
   83          initial = self.data.qpos[addresses].copy()
   84          lower, upper = self.model.jnt_range[ids].T
   85  
   86          def residual(angles):
   87              self.data.qpos[addresses] = angles
   88              mujoco.mj_forward(self.model, self.data)
   89              # The mounted palm's local Z points toward the interior grip.
   90              normal = palm.xmat.reshape(3, 3)[:, 2]
   91              return np.r_[palm.xpos - target, 0.055 * (normal - inward),
   92                           0.002 * (angles - initial)]
   93  
   94          solution = least_squares(residual, np.clip(initial, lower, upper), bounds=(lower, upper),
   95                                   max_nfev=75, ftol=1e-5)
   96          error = np.linalg.norm(residual(solution.x)[:3])
   97          return solution.x, error
   98  
   99      def begin(self):
  100          self.mirrored_pose()
  101          mujoco.mj_forward(self.model, self.data)
  102          trunk = self.source.body("trunk")
  103          forward = trunk.xmat.reshape(3, 3)[:, 0].copy()
  104          forward[2] = 0.
  105          forward /= np.linalg.norm(forward)
  106          lateral = np.array([-forward[1], forward[0], 0.])
  107          base_angles = self.data.qpos[self.addresses].copy()
  108          poses = []
  109          for lean, center in ((self.lean, self.ball), (0., self.ball - 0.24 * forward + [0., 0., 0.20])):
  110              self.mirrored_pose(lean)
  111              angles = []
  112              for side, sign, ids, addresses in zip(SIDES, (1, -1), self.arms, self.addresses, strict=True):
  113                  target = center + sign * 0.115 * lateral - 0.17 * forward + [0., 0., 0.025]
  114                  solution, error = self.solve_palm(side, ids, addresses, target, -sign * lateral)
  115                  palm = self.data.body(f"{side}_base_link").xpos
  116                  if error > 0.065 or np.linalg.norm(palm - center) > 0.255:
  117                      self.data.qpos[self.addresses] = base_angles
  118                      return False
  119                  angles.append(solution)
  120              poses.append(np.asarray(angles))
  121          self.reach, self.carry = poses
  122          self.started = self.source.time
  123          return True
  124  
  125      def cancel(self):
  126          if not self.held:
  127              self.started = None
  128  
  129      def update(self):
  130          if self.started is None:
  131              self.mirrored_pose()
  132          closure = 0.
  133          if self.started is not None:
  134              elapsed = self.source.time - self.started
  135              reach_phase = np.clip(elapsed / 1.2, 0., 1.)
  136              lift_phase = np.clip((elapsed - 1.65) / 1.0, 0., 1.)
  137              self.mirrored_pose(self.lean * reach_phase * (1 - lift_phase))
  138              closure = float(np.clip((elapsed - 1.2) / 0.45, 0., 1.))
  139              rest = self.data.qpos[self.addresses]
  140              approach = (1 - reach_phase) * rest + reach_phase * self.reach
  141              self.data.qpos[self.addresses] = (1 - lift_phase) * approach + lift_phase * self.carry
  142          self.data.qpos[self.model.jnt_qposadr[self.fingers]] = closure * 0.48 * self.model.jnt_range[self.fingers, 1]
  143          mujoco.mj_forward(self.model, self.data)
  144          if self.started is not None and closure >= 1.0:
  145              midpoint = sum((self.data.body(f"{side}_base_link").xpos for side in SIDES)) / 2
  146              rotation = self.source.body("trunk").xmat.reshape(3, 3)
  147              if self.ball_offset is None:
  148                  self.ball_offset = rotation.T @ (self.ball - midpoint)
  149              self.ball = midpoint + rotation @ self.ball_offset
  150              self.held = True
  151  
  152      def grasp_geometry_in_base(self):
  153          if not self.held:
  154              return ()
  155          trunk = self.source.body("trunk")
  156          direction = trunk.xmat.reshape(3, 3)[:2, 0].copy()
  157          direction /= np.linalg.norm(direction)
  158          lateral = np.array((-direction[1], direction[0]))
  159          regions = [(self.ball, 0.16)]
  160          regions.extend((self.data.xpos[index], 0.095) for index in self.hand_bodies)
  161          result = []
  162          for center, radius in regions:
  163              delta = center[:2] - trunk.xpos[:2]
  164              result.append((np.array((delta @ direction, delta @ lateral, center[2])), radius))
  165          return result
  166  
  167      @property
  168      def lifted(self):
  169          return self.held and self.source.time - self.started >= 2.65
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Script a two-palm Revo2 pickup for the simulated corridor football.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | from xml.etree import ElementTree as ET | Python import | from xml.etree import ElementTree as ET | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | import mujoco | Python import | import mujoco | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | import numpy as np | Python import | import numpy as np | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 | from scipy.optimize import least_squares | Python import | from scipy.optimize import least_squares | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 | from scipy.spatial.transform import Rotation | Python import | from scipy.spatial.transform import Rotation | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | from t2_revo2_model import mujoco_description | Python import | from t2_revo2_model import mujoco_description | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | BALL_MODEL = "mission_football" | Assignment / annotation | Updates BALL_MODEL from 'mission_football'. | Evaluated in module / file scope; state changes may affect later calls. | BALL_MODEL |
| 14 | SIDES = ("left", "right") | Assignment / annotation | Updates SIDES from ('left', 'right'). | Evaluated in module / file scope; state changes may affect later calls. | SIDES |
| 15 | ARM_JOINTS = ("shoulder_pitch", "shoulder_roll", "elbow_pitch", "elbow_yaw", | Assignment / annotation | Updates ARM_JOINTS from ('shoulder_pitch', 'shoulder_roll', 'elbow_pitch', 'elbow_yaw', 'wrist_pitch', 'wrist_yaw', 'wrist_roll'). | Evaluated in module / file scope; state changes may affect later calls. | ARM_JOINTS |
| 16 | "wrist_pitch", "wrist_yaw", "wrist_roll") | Statement / continuation | Contributes "wrist_pitch", "wrist_yaw", "wrist_roll") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | def split_football(world): | Function definition | Binds split_football with arguments world . | Defines the callable during module or class initialization; body runs on invocation. | split_football |
| 20 | display = world.find("model[@name='sports_balls']/link") | Assignment / annotation | Updates display from world.find("model[@name='sports_balls']/link"). | Evaluated in split_football; state changes may affect later calls. | display |
| 21 | visual = display.find("visual[@name='football']") | Assignment / annotation | Updates visual from display.find("visual[@name='football']"). | Evaluated in split_football; state changes may affect later calls. | visual |
| 22 | pose = visual.find("pose") | Assignment / annotation | Updates pose from visual.find('pose'). | Evaluated in split_football; state changes may affect later calls. | pose |
| 23 | model = ET.SubElement(world, "model", name=BALL_MODEL) | Assignment / annotation | Updates model from ET.SubElement(world, 'model', name=BALL_MODEL). | Evaluated in split_football; state changes may affect later calls. | model |
| 24 | ET.SubElement(model, "static").text = "true" | Assignment / annotation | Updates ET.SubElement(model, 'static').text from 'true'. | Evaluated in split_football; state changes may affect later calls. | ET.SubElement(model, 'static').text |
| 25 | origin = tuple(map(float, pose.text.split()[:3])) | Assignment / annotation | Updates origin from tuple(map(float, pose.text.split()[:3])). | Evaluated in split_football; state changes may affect later calls. | origin |
| 26 | ET.SubElement(model, "pose").text = pose.text | Assignment / annotation | Updates ET.SubElement(model, 'pose').text from pose.text. | Evaluated in split_football; state changes may affect later calls. | ET.SubElement(model, 'pose').text |
| 27 | link = ET.SubElement(model, "link", name="ball") | Assignment / annotation | Updates link from ET.SubElement(model, 'link', name='ball'). | Evaluated in split_football; state changes may affect later calls. | link |
| 28 | visual.remove(pose) | Function or method call | Applies visual.remove to pose. | Runs when split_football reaches the expression. | visual.remove |
| 29 | display.remove(visual) | Function or method call | Applies display.remove to visual. | Runs when split_football reaches the expression. | display.remove |
| 30 | link.append(visual) | Function or method call | Applies link.append to visual. | Runs when split_football reaches the expression. | link.append |
| 31 | collision = display.find("collision[@name='football_collision']") | Assignment / annotation | Updates collision from display.find("collision[@name='football_collision']"). | Evaluated in split_football; state changes may affect later calls. | collision |
| 32 | display.remove(collision) | Function or method call | Applies display.remove to collision. | Runs when split_football reaches the expression. | display.remove |
| 33 | return origin | Return | Exits with origin. | Control and any result return to the caller. | Caller |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | class SimulatedPickup: | Class definition | Binds SimulatedPickup with bases object. | Class body is evaluated when the definition is reached. | SimulatedPickup |
| 37 | """Render arm IK and a grasp attachment while the gait owns the base dynamics.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | def __init__(self, controller, ball_position): | Function definition | Binds __init__ with arguments self, controller, ball_position . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 40 | self.model = mujoco_description().compile() | Assignment / annotation | Updates self.model from mujoco_description().compile(). | Evaluated in SimulatedPickup.__init__; state changes may affect later calls. | self.model |
| 41 | self.data = mujoco.MjData(self.model) | Assignment / annotation | Updates self.data from mujoco.MjData(self.model). | Evaluated in SimulatedPickup.__init__; state changes may affect later calls. | self.data |
| 42 | self.trunk = self.model.body("trunk").id | Assignment / annotation | Updates self.trunk from self.model.body('trunk').id. | Evaluated in SimulatedPickup.__init__; state changes may affect later calls. | self.trunk |
| 43 | self.waist = self.model.joint("waist_pitch_joint").qposadr[0] | Assignment / annotation | Updates self.waist from self.model.joint('waist_pitch_joint').qposadr[0]. | Evaluated in SimulatedPickup.__init__; state changes may affect later calls. | self.waist |
| 44 | self.waist_pivot = self.model.body("waist_pitch_link").pos.copy() | Assignment / annotation | Updates self.waist_pivot from self.model.body('waist_pitch_link').pos.copy(). | Evaluated in SimulatedPickup.__init__; state changes may affect later calls. | self.waist_pivot |
| 45 | self.lean = 0.66 | Assignment / annotation | Updates self.lean from 0.66. | Evaluated in SimulatedPickup.__init__; state changes may affect later calls. | self.lean |
| 46 | source = controller.mj_model | Assignment / annotation | Updates source from controller.mj_model. | Evaluated in SimulatedPickup.__init__; state changes may affect later calls. | source |
| 47 | common = [source.joint(i).name for i in range(1, source.njnt)] | Assignment / annotation | Updates common from [source.joint(i).name for i in range(1, source.njnt)]. | Evaluated in SimulatedPickup.__init__; state changes may affect later calls. | common |
| 48 | self.source_qpos = [source.joint(name).qposadr[0] for name in common] | Assignment / annotation | Updates self.source_qpos from [source.joint(name).qposadr[0] for name in common]. | Evaluated in SimulatedPickup.__init__; state changes may affect later calls. | self.source_qpos |
| 49 | self.target_qpos = [self.model.joint(name).qposadr[0] for name in common] | Assignment / annotation | Updates self.target_qpos from [self.model.joint(name).qposadr[0] for name in common]. | Evaluated in SimulatedPickup.__init__; state changes may affect later calls. | self.target_qpos |
| 50 | self.arms = np.asarray([[self.model.joint(f"{side}_{name}_joint").id | Assignment / annotation | Updates self.arms from np.asarray([[self.model.joint(f'{side}_{name}_joint').id for name in ARM_JOINTS] for side in SIDES]). | Evaluated in SimulatedPickup.__init__; state changes may affect later calls. | self.arms |
| 51 | for name in ARM_JOINTS] for side in SIDES]) | Statement / continuation | Contributes for name in ARM_JOINTS] for side in SIDES]) to the surrounding expression, declaration or configuration. | Interpreted in SimulatedPickup.__init__; effects depend on adjacent lines. | Enclosing construct |
| 52 | self.addresses = self.model.jnt_qposadr[self.arms] | Assignment / annotation | Updates self.addresses from self.model.jnt_qposadr[self.arms]. | Evaluated in SimulatedPickup.__init__; state changes may affect later calls. | self.addresses |
| 53 | self.fingers = [i for i in range(self.model.njnt) if self.model.joint(i).name not in common] | Assignment / annotation | Updates self.fingers from [i for i in range(self.model.njnt) if self.model.joint(i).name not in common]. | Evaluated in SimulatedPickup.__init__; state changes may affect later calls. | self.fingers |
| 54 | self.hand_bodies = {self.model.jnt_bodyid[index] for index in self.fingers} | Assignment / annotation | Updates self.hand_bodies from {self.model.jnt_bodyid[index] for index in self.fingers}. | Evaluated in SimulatedPickup.__init__; state changes may affect later calls. | self.hand_bodies |
| 55 | for side in SIDES: | Iteration | Binds side for members of SIDES. | Repeats the enclosed operations in SimulatedPickup.__init__. | Loop body |
| 56 | for suffix in ("base_link", "wrist_roll_link", "wrist_yaw_link", "wrist_pitch_link"): | Iteration | Binds suffix for members of ('base_link', 'wrist_roll_link', 'wrist_yaw_link', 'wrist_pitch_link'). | Repeats the enclosed operations in SimulatedPickup.__init__. | Loop body |
| 57 | self.hand_bodies.add(self.model.body(f"{side}_{suffix}").id) | Function or method call | Applies self.hand_bodies.add to self.model.body(f'{side}_{suffix}').id. | Runs when SimulatedPickup.__init__ reaches the expression. | self.hand_bodies.add |
| 58 | self.ball = np.array(ball_position, dtype=float) | Assignment / annotation | Updates self.ball from np.array(ball_position, dtype=float). | Evaluated in SimulatedPickup.__init__; state changes may affect later calls. | self.ball |
| 59 | self.started = None | Assignment / annotation | Updates self.started from None. | Evaluated in SimulatedPickup.__init__; state changes may affect later calls. | self.started |
| 60 | self.reach = None | Assignment / annotation | Updates self.reach from None. | Evaluated in SimulatedPickup.__init__; state changes may affect later calls. | self.reach |
| 61 | self.carry = None | Assignment / annotation | Updates self.carry from None. | Evaluated in SimulatedPickup.__init__; state changes may affect later calls. | self.carry |
| 62 | self.held = False | Assignment / annotation | Updates self.held from False. | Evaluated in SimulatedPickup.__init__; state changes may affect later calls. | self.held |
| 63 | self.ball_offset = None | Assignment / annotation | Updates self.ball_offset from None. | Evaluated in SimulatedPickup.__init__; state changes may affect later calls. | self.ball_offset |
| 64 | self.source = controller.mj_data | Assignment / annotation | Updates self.source from controller.mj_data. | Evaluated in SimulatedPickup.__init__; state changes may affect later calls. | self.source |
| 65 | self.update() | Function or method call | Applies self.update to the configured arguments. | Runs when SimulatedPickup.__init__ reaches the expression. | self.update |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | def mirrored_pose(self, lean=0.): | Function definition | Binds mirrored_pose with arguments self, lean=0.0 . | Defines the callable during module or class initialization; body runs on invocation. | mirrored_pose |
| 68 | trunk = self.source.body("trunk") | Assignment / annotation | Updates trunk from self.source.body('trunk'). | Evaluated in SimulatedPickup.mirrored_pose; state changes may affect later calls. | trunk |
| 69 | self.model.body_pos[self.trunk] = trunk.xpos | Assignment / annotation | Updates self.model.body_pos[self.trunk] from trunk.xpos. | Evaluated in SimulatedPickup.mirrored_pose; state changes may affect later calls. | self.model.body_pos[self.trunk] |
| 70 | self.model.body_quat[self.trunk] = trunk.xquat | Assignment / annotation | Updates self.model.body_quat[self.trunk] from trunk.xquat. | Evaluated in SimulatedPickup.mirrored_pose; state changes may affect later calls. | self.model.body_quat[self.trunk] |
| 71 | self.data.qpos[self.target_qpos] = self.source.qpos[self.source_qpos] | Assignment / annotation | Updates self.data.qpos[self.target_qpos] from self.source.qpos[self.source_qpos]. | Evaluated in SimulatedPickup.mirrored_pose; state changes may affect later calls. | self.data.qpos[self.target_qpos] |
| 72 | if lean: | Conditional | Checks lean. | Only the matching branch executes in SimulatedPickup.mirrored_pose. | Branch body |
| 73 | q = trunk.xquat | Assignment / annotation | Updates q from trunk.xquat. | Evaluated in SimulatedPickup.mirrored_pose; state changes may affect later calls. | q |
| 74 | base = Rotation.from_quat((q[1], q[2], q[3], q[0])) | Assignment / annotation | Updates base from Rotation.from_quat((q[1], q[2], q[3], q[0])). | Evaluated in SimulatedPickup.mirrored_pose; state changes may affect later calls. | base |
| 75 | pitched = base * Rotation.from_euler("y", lean) | Assignment / annotation | Updates pitched from base * Rotation.from_euler('y', lean). | Evaluated in SimulatedPickup.mirrored_pose; state changes may affect later calls. | pitched |
| 76 | x, y, z, w = pitched.as_quat() | Assignment / annotation | Updates (x, y, z, w) from pitched.as_quat(). | Evaluated in SimulatedPickup.mirrored_pose; state changes may affect later calls. | (x, y, z, w) |
| 77 | self.model.body_quat[self.trunk] = (w, x, y, z) | Assignment / annotation | Updates self.model.body_quat[self.trunk] from (w, x, y, z). | Evaluated in SimulatedPickup.mirrored_pose; state changes may affect later calls. | self.model.body_quat[self.trunk] |
| 78 | self.model.body_pos[self.trunk] += base.apply(self.waist_pivot) - pitched.apply(self.waist_pivot) | Assignment / annotation | Updates self.model.body_pos[self.trunk] from base.apply(self.waist_pivot) - pitched.apply(self.waist_pivot). | Evaluated in SimulatedPickup.mirrored_pose; state changes may affect later calls. | self.model.body_pos[self.trunk] |
| 79 | self.data.qpos[self.waist] -= lean | Assignment / annotation | Updates self.data.qpos[self.waist] from lean. | Evaluated in SimulatedPickup.mirrored_pose; state changes may affect later calls. | self.data.qpos[self.waist] |
| 80 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 81 | def solve_palm(self, side, ids, addresses, target, inward): | Function definition | Binds solve_palm with arguments self, side, ids, addresses, target, inward . | Defines the callable during module or class initialization; body runs on invocation. | solve_palm |
| 82 | palm = self.data.body(f"{side}_base_link") | Assignment / annotation | Updates palm from self.data.body(f'{side}_base_link'). | Evaluated in SimulatedPickup.solve_palm; state changes may affect later calls. | palm |
| 83 | initial = self.data.qpos[addresses].copy() | Assignment / annotation | Updates initial from self.data.qpos[addresses].copy(). | Evaluated in SimulatedPickup.solve_palm; state changes may affect later calls. | initial |
| 84 | lower, upper = self.model.jnt_range[ids].T | Assignment / annotation | Updates (lower, upper) from self.model.jnt_range[ids].T. | Evaluated in SimulatedPickup.solve_palm; state changes may affect later calls. | (lower, upper) |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 | def residual(angles): | Function definition | Binds residual with arguments angles . | Defines the callable during module or class initialization; body runs on invocation. | residual |
| 87 | self.data.qpos[addresses] = angles | Assignment / annotation | Updates self.data.qpos[addresses] from angles. | Evaluated in SimulatedPickup.solve_palm.residual; state changes may affect later calls. | self.data.qpos[addresses] |
| 88 | mujoco.mj_forward(self.model, self.data) | Function or method call | Applies mujoco.mj_forward to self.model, self.data. | Runs when SimulatedPickup.solve_palm.residual reaches the expression. | mujoco.mj_forward |
| 89 | # The mounted palm's local Z points toward the interior grip. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 90 | normal = palm.xmat.reshape(3, 3)[:, 2] | Assignment / annotation | Updates normal from palm.xmat.reshape(3, 3)[:, 2]. | Evaluated in SimulatedPickup.solve_palm.residual; state changes may affect later calls. | normal |
| 91 | return np.r_[palm.xpos - target, 0.055 * (normal - inward), | Return | Exits with np.r_[palm.xpos - target, 0.055 * (normal - inward), 0.002 * (angles - initial)]. | Control and any result return to the caller. | Caller |
| 92 | 0.002 * (angles - initial)] | Statement / continuation | Contributes 0.002 * (angles - initial)] to the surrounding expression, declaration or configuration. | Interpreted in SimulatedPickup.solve_palm.residual; effects depend on adjacent lines. | Enclosing construct |
| 93 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 94 | solution = least_squares(residual, np.clip(initial, lower, upper), bounds=(lower, upper), | Assignment / annotation | Updates solution from least_squares(residual, np.clip(initial, lower, upper), bounds=(lower, upper), max_nfev=75, ftol=1e-05). | Evaluated in SimulatedPickup.solve_palm; state changes may affect later calls. | solution |
| 95 | max_nfev=75, ftol=1e-5) | Statement / continuation | Contributes max_nfev=75, ftol=1e-5) to the surrounding expression, declaration or configuration. | Interpreted in SimulatedPickup.solve_palm; effects depend on adjacent lines. | Enclosing construct |
| 96 | error = np.linalg.norm(residual(solution.x)[:3]) | Assignment / annotation | Updates error from np.linalg.norm(residual(solution.x)[:3]). | Evaluated in SimulatedPickup.solve_palm; state changes may affect later calls. | error |
| 97 | return solution.x, error | Return | Exits with (solution.x, error). | Control and any result return to the caller. | Caller |
| 98 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 99 | def begin(self): | Function definition | Binds begin with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | begin |
| 100 | self.mirrored_pose() | Function or method call | Applies self.mirrored_pose to the configured arguments. | Runs when SimulatedPickup.begin reaches the expression. | self.mirrored_pose |
| 101 | mujoco.mj_forward(self.model, self.data) | Function or method call | Applies mujoco.mj_forward to self.model, self.data. | Runs when SimulatedPickup.begin reaches the expression. | mujoco.mj_forward |
| 102 | trunk = self.source.body("trunk") | Assignment / annotation | Updates trunk from self.source.body('trunk'). | Evaluated in SimulatedPickup.begin; state changes may affect later calls. | trunk |
| 103 | forward = trunk.xmat.reshape(3, 3)[:, 0].copy() | Assignment / annotation | Updates forward from trunk.xmat.reshape(3, 3)[:, 0].copy(). | Evaluated in SimulatedPickup.begin; state changes may affect later calls. | forward |
| 104 | forward[2] = 0. | Assignment / annotation | Updates forward[2] from 0.0. | Evaluated in SimulatedPickup.begin; state changes may affect later calls. | forward[2] |
| 105 | forward /= np.linalg.norm(forward) | Assignment / annotation | Updates forward from np.linalg.norm(forward). | Evaluated in SimulatedPickup.begin; state changes may affect later calls. | forward |
| 106 | lateral = np.array([-forward[1], forward[0], 0.]) | Assignment / annotation | Updates lateral from np.array([-forward[1], forward[0], 0.0]). | Evaluated in SimulatedPickup.begin; state changes may affect later calls. | lateral |
| 107 | base_angles = self.data.qpos[self.addresses].copy() | Assignment / annotation | Updates base_angles from self.data.qpos[self.addresses].copy(). | Evaluated in SimulatedPickup.begin; state changes may affect later calls. | base_angles |
| 108 | poses = [] | Assignment / annotation | Updates poses from []. | Evaluated in SimulatedPickup.begin; state changes may affect later calls. | poses |
| 109 | for lean, center in ((self.lean, self.ball), (0., self.ball - 0.24 * forward + [0., 0., 0.20])): | Iteration | Binds (lean, center) for members of ((self.lean, self.ball), (0.0, self.ball - 0.24 * forward + [0.0, 0.0, 0.2])). | Repeats the enclosed operations in SimulatedPickup.begin. | Loop body |
| 110 | self.mirrored_pose(lean) | Function or method call | Applies self.mirrored_pose to lean. | Runs when SimulatedPickup.begin reaches the expression. | self.mirrored_pose |
| 111 | angles = [] | Assignment / annotation | Updates angles from []. | Evaluated in SimulatedPickup.begin; state changes may affect later calls. | angles |
| 112 | for side, sign, ids, addresses in zip(SIDES, (1, -1), self.arms, self.addresses, strict=True): | Iteration | Binds (side, sign, ids, addresses) for members of zip(SIDES, (1, -1), self.arms, self.addresses, strict=True). | Repeats the enclosed operations in SimulatedPickup.begin. | Loop body |
| 113 | target = center + sign * 0.115 * lateral - 0.17 * forward + [0., 0., 0.025] | Assignment / annotation | Updates target from center + sign * 0.115 * lateral - 0.17 * forward + [0.0, 0.0, 0.025]. | Evaluated in SimulatedPickup.begin; state changes may affect later calls. | target |
| 114 | solution, error = self.solve_palm(side, ids, addresses, target, -sign * lateral) | Assignment / annotation | Updates (solution, error) from self.solve_palm(side, ids, addresses, target, -sign * lateral). | Evaluated in SimulatedPickup.begin; state changes may affect later calls. | (solution, error) |
| 115 | palm = self.data.body(f"{side}_base_link").xpos | Assignment / annotation | Updates palm from self.data.body(f'{side}_base_link').xpos. | Evaluated in SimulatedPickup.begin; state changes may affect later calls. | palm |
| 116 | if error &gt; 0.065 or np.linalg.norm(palm - center) &gt; 0.255: | Conditional | Checks error &gt; 0.065 or np.linalg.norm(palm - center) &gt; 0.255. | Only the matching branch executes in SimulatedPickup.begin. | Branch body |
| 117 | self.data.qpos[self.addresses] = base_angles | Assignment / annotation | Updates self.data.qpos[self.addresses] from base_angles. | Evaluated in SimulatedPickup.begin; state changes may affect later calls. | self.data.qpos[self.addresses] |
| 118 | return False | Return | Exits with False. | Control and any result return to the caller. | Caller |
| 119 | angles.append(solution) | Function or method call | Applies angles.append to solution. | Runs when SimulatedPickup.begin reaches the expression. | angles.append |
| 120 | poses.append(np.asarray(angles)) | Function or method call | Applies poses.append to np.asarray(angles). | Runs when SimulatedPickup.begin reaches the expression. | poses.append |
| 121 | self.reach, self.carry = poses | Assignment / annotation | Updates (self.reach, self.carry) from poses. | Evaluated in SimulatedPickup.begin; state changes may affect later calls. | (self.reach, self.carry) |
| 122 | self.started = self.source.time | Assignment / annotation | Updates self.started from self.source.time. | Evaluated in SimulatedPickup.begin; state changes may affect later calls. | self.started |
| 123 | return True | Return | Exits with True. | Control and any result return to the caller. | Caller |
| 124 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 125 | def cancel(self): | Function definition | Binds cancel with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | cancel |
| 126 | if not self.held: | Conditional | Checks not self.held. | Only the matching branch executes in SimulatedPickup.cancel. | Branch body |
| 127 | self.started = None | Assignment / annotation | Updates self.started from None. | Evaluated in SimulatedPickup.cancel; state changes may affect later calls. | self.started |
| 128 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 129 | def update(self): | Function definition | Binds update with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | update |
| 130 | if self.started is None: | Conditional | Checks self.started is None. | Only the matching branch executes in SimulatedPickup.update. | Branch body |
| 131 | self.mirrored_pose() | Function or method call | Applies self.mirrored_pose to the configured arguments. | Runs when SimulatedPickup.update reaches the expression. | self.mirrored_pose |
| 132 | closure = 0. | Assignment / annotation | Updates closure from 0.0. | Evaluated in SimulatedPickup.update; state changes may affect later calls. | closure |
| 133 | if self.started is not None: | Conditional | Checks self.started is not None. | Only the matching branch executes in SimulatedPickup.update. | Branch body |
| 134 | elapsed = self.source.time - self.started | Assignment / annotation | Updates elapsed from self.source.time - self.started. | Evaluated in SimulatedPickup.update; state changes may affect later calls. | elapsed |
| 135 | reach_phase = np.clip(elapsed / 1.2, 0., 1.) | Assignment / annotation | Updates reach_phase from np.clip(elapsed / 1.2, 0.0, 1.0). | Evaluated in SimulatedPickup.update; state changes may affect later calls. | reach_phase |
| 136 | lift_phase = np.clip((elapsed - 1.65) / 1.0, 0., 1.) | Assignment / annotation | Updates lift_phase from np.clip((elapsed - 1.65) / 1.0, 0.0, 1.0). | Evaluated in SimulatedPickup.update; state changes may affect later calls. | lift_phase |
| 137 | self.mirrored_pose(self.lean * reach_phase * (1 - lift_phase)) | Function or method call | Applies self.mirrored_pose to self.lean * reach_phase * (1 - lift_phase). | Runs when SimulatedPickup.update reaches the expression. | self.mirrored_pose |
| 138 | closure = float(np.clip((elapsed - 1.2) / 0.45, 0., 1.)) | Assignment / annotation | Updates closure from float(np.clip((elapsed - 1.2) / 0.45, 0.0, 1.0)). | Evaluated in SimulatedPickup.update; state changes may affect later calls. | closure |
| 139 | rest = self.data.qpos[self.addresses] | Assignment / annotation | Updates rest from self.data.qpos[self.addresses]. | Evaluated in SimulatedPickup.update; state changes may affect later calls. | rest |
| 140 | approach = (1 - reach_phase) * rest + reach_phase * self.reach | Assignment / annotation | Updates approach from (1 - reach_phase) * rest + reach_phase * self.reach. | Evaluated in SimulatedPickup.update; state changes may affect later calls. | approach |
| 141 | self.data.qpos[self.addresses] = (1 - lift_phase) * approach + lift_phase * self.carry | Assignment / annotation | Updates self.data.qpos[self.addresses] from (1 - lift_phase) * approach + lift_phase * self.carry. | Evaluated in SimulatedPickup.update; state changes may affect later calls. | self.data.qpos[self.addresses] |
| 142 | self.data.qpos[self.model.jnt_qposadr[self.fingers]] = closure * 0.48 * self.model.jnt_range[self.fingers, 1] | Assignment / annotation | Updates self.data.qpos[self.model.jnt_qposadr[self.fingers]] from closure * 0.48 * self.model.jnt_range[self.fingers, 1]. | Evaluated in SimulatedPickup.update; state changes may affect later calls. | self.data.qpos[self.model.jnt_qposadr[self.fingers]] |
| 143 | mujoco.mj_forward(self.model, self.data) | Function or method call | Applies mujoco.mj_forward to self.model, self.data. | Runs when SimulatedPickup.update reaches the expression. | mujoco.mj_forward |
| 144 | if self.started is not None and closure &gt;= 1.0: | Conditional | Checks self.started is not None and closure &gt;= 1.0. | Only the matching branch executes in SimulatedPickup.update. | Branch body |
| 145 | midpoint = sum((self.data.body(f"{side}_base_link").xpos for side in SIDES)) / 2 | Assignment / annotation | Updates midpoint from sum((self.data.body(f'{side}_base_link').xpos for side in SIDES)) / 2. | Evaluated in SimulatedPickup.update; state changes may affect later calls. | midpoint |
| 146 | rotation = self.source.body("trunk").xmat.reshape(3, 3) | Assignment / annotation | Updates rotation from self.source.body('trunk').xmat.reshape(3, 3). | Evaluated in SimulatedPickup.update; state changes may affect later calls. | rotation |
| 147 | if self.ball_offset is None: | Conditional | Checks self.ball_offset is None. | Only the matching branch executes in SimulatedPickup.update. | Branch body |
| 148 | self.ball_offset = rotation.T @ (self.ball - midpoint) | Assignment / annotation | Updates self.ball_offset from rotation.T @ (self.ball - midpoint). | Evaluated in SimulatedPickup.update; state changes may affect later calls. | self.ball_offset |
| 149 | self.ball = midpoint + rotation @ self.ball_offset | Assignment / annotation | Updates self.ball from midpoint + rotation @ self.ball_offset. | Evaluated in SimulatedPickup.update; state changes may affect later calls. | self.ball |
| 150 | self.held = True | Assignment / annotation | Updates self.held from True. | Evaluated in SimulatedPickup.update; state changes may affect later calls. | self.held |
| 151 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 152 | def grasp_geometry_in_base(self): | Function definition | Binds grasp_geometry_in_base with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | grasp_geometry_in_base |
| 153 | if not self.held: | Conditional | Checks not self.held. | Only the matching branch executes in SimulatedPickup.grasp_geometry_in_base. | Branch body |
| 154 | return () | Return | Exits with (). | Control and any result return to the caller. | Caller |
| 155 | trunk = self.source.body("trunk") | Assignment / annotation | Updates trunk from self.source.body('trunk'). | Evaluated in SimulatedPickup.grasp_geometry_in_base; state changes may affect later calls. | trunk |
| 156 | direction = trunk.xmat.reshape(3, 3)[:2, 0].copy() | Assignment / annotation | Updates direction from trunk.xmat.reshape(3, 3)[:2, 0].copy(). | Evaluated in SimulatedPickup.grasp_geometry_in_base; state changes may affect later calls. | direction |
| 157 | direction /= np.linalg.norm(direction) | Assignment / annotation | Updates direction from np.linalg.norm(direction). | Evaluated in SimulatedPickup.grasp_geometry_in_base; state changes may affect later calls. | direction |
| 158 | lateral = np.array((-direction[1], direction[0])) | Assignment / annotation | Updates lateral from np.array((-direction[1], direction[0])). | Evaluated in SimulatedPickup.grasp_geometry_in_base; state changes may affect later calls. | lateral |
| 159 | regions = [(self.ball, 0.16)] | Assignment / annotation | Updates regions from [(self.ball, 0.16)]. | Evaluated in SimulatedPickup.grasp_geometry_in_base; state changes may affect later calls. | regions |
| 160 | regions.extend((self.data.xpos[index], 0.095) for index in self.hand_bodies) | Function or method call | Applies regions.extend to ((self.data.xpos[index], 0.095) for index in self.hand_bodies). | Runs when SimulatedPickup.grasp_geometry_in_base reaches the expression. | regions.extend |
| 161 | result = [] | Assignment / annotation | Updates result from []. | Evaluated in SimulatedPickup.grasp_geometry_in_base; state changes may affect later calls. | result |
| 162 | for center, radius in regions: | Iteration | Binds (center, radius) for members of regions. | Repeats the enclosed operations in SimulatedPickup.grasp_geometry_in_base. | Loop body |
| 163 | delta = center[:2] - trunk.xpos[:2] | Assignment / annotation | Updates delta from center[:2] - trunk.xpos[:2]. | Evaluated in SimulatedPickup.grasp_geometry_in_base; state changes may affect later calls. | delta |
| 164 | result.append((np.array((delta @ direction, delta @ lateral, center[2])), radius)) | Function or method call | Applies result.append to (np.array((delta @ direction, delta @ lateral, center[2])), radius). | Runs when SimulatedPickup.grasp_geometry_in_base reaches the expression. | result.append |
| 165 | return result | Return | Exits with result. | Control and any result return to the caller. | Caller |
| 166 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 167 | @property | Statement / continuation | Contributes @property to the surrounding expression, declaration or configuration. | Interpreted in SimulatedPickup; effects depend on adjacent lines. | Enclosing construct |
| 168 | def lifted(self): | Function definition | Binds lifted with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | lifted |
| 169 | return self.held and self.source.time - self.started &gt;= 2.65 | Return | Exits with self.held and self.source.time - self.started &gt;= 2.65. | Control and any result return to the caller. | Caller |

<a id="f-16218a809bca62"></a>

#### 10.1249 Booster_T2/tools/t2_stair_physics_trial.py

- Package and format — · python · mode depends on caller. 127 lines.
- Role Evaluate the stock T2 walking policy on corridor steps using only MuJoCo..
- Entry Python import / console entry point if registered.
- References [Booster_T2/tools/run_t2_walk.py](part_089.md#f-18a2351b1eaaa4), [Booster_T2/tools/t2_corridor_course.py](part_089.md#f-f62d6c87446e24), [Booster_T2/tools/t2_corridor_stairs.py](part_089.md#f-ac08116b3c3592).
- Referenced by [Booster_T2/tools/run_t2_walk.sh](part_089.md#f-42d88aa5ee82da).
- Definitions run_trial L18, main L105.

**Original source with line numbers**

```python
    1  """Evaluate the stock T2 walking policy on corridor steps using only MuJoCo."""
    2  
    3  import argparse
    4  import json
    5  import math
    6  from pathlib import Path
    7  from tempfile import TemporaryDirectory
    8  
    9  import mujoco
   10  import numpy as np
   11  import torch
   12  
   13  from run_t2_walk import STOP_COMMAND, T2WalkTaskCfg, WalkController
   14  from t2_corridor_course import with_corridor_collisions
   15  from t2_corridor_stairs import END, STANDARD_RISE, START, WIDTH, treads
   16  
   17  
   18  def run_trial(path, rise, speed):
   19      config = T2WalkTaskCfg()
   20      config.robot.mjcf_path = str(path)
   21      controller = WalkController(config)
   22      controller.verify_model_order()
   23      model, data = controller.mj_model, controller.mj_data
   24      trunk = model.body("trunk").id
   25      feet = {model.geom(f"{side}_ankle_collision").id for side in ("left", "right")}
   26      terrain = {i for i in range(model.ngeom) if model.geom(i).name.startswith("corridor_")}
   27      landing_x, landing_length, landing_z = tuple(treads(rise))[4]
   28      force = np.zeros(6)
   29      max_x = float(data.qpos[0])
   30      max_tilt = 0.
   31      landing_contact = False
   32      upper_contact = False
   33      stopped_at = None
   34      result = "timeout"
   35      contact_pair = None
   36  
   37      controller.update_state()
   38      controller.start()
   39      try:
   40          while data.time < 55.:
   41              if data.time < 2. or stopped_at is not None:
   42                  command = STOP_COMMAND
   43              else:
   44                  rotation = data.xmat[trunk].reshape(3, 3)
   45                  yaw = math.atan2(rotation[1, 0], rotation[0, 0])
   46                  command = (speed, float(np.clip(-data.qpos[1], -.15, .15)),
   47                             float(np.clip(-2 * yaw, -.55, .55)))
   48  
   49              controller.vel_command.lin_vel_x, controller.vel_command.lin_vel_y, controller.vel_command.ang_vel_yaw = command
   50              controller.update_state()
   51              controller.ctrl_step(controller.policy_step())
   52  
   53              x, y = data.qpos[:2]
   54              max_x = max(max_x, float(x))
   55              tilt = math.degrees(math.acos(float(np.clip(data.xmat[trunk, 8], -1, 1))))
   56              max_tilt = max(max_tilt, tilt)
   57              for i, contact in enumerate(data.contact):
   58                  first, second = int(contact.geom1), int(contact.geom2)
   59                  if first not in terrain:
   60                      first, second = second, first
   61                  if first not in terrain or second in terrain or model.geom_bodyid[second] == 0:
   62                      continue
   63                  mujoco.mj_contactForce(model, data, i, force)
   64                  if force[0] <= 20.:
   65                      continue
   66                  if second not in feet:
   67                      contact_pair = [model.geom(first).name, model.geom(second).name]
   68                      result = "non_foot_contact"
   69                      break
   70                  cx, _, cz = contact.pos
   71                  landing_contact |= bool(landing_x <= cx <= landing_x + landing_length
   72                                          and abs(cz - landing_z) < .045)
   73                  upper_contact |= bool(cx >= END and abs(cz) < .045)
   74              if contact_pair is not None:
   75                  break
   76              if tilt > 45:
   77                  result = "excessive_tilt"
   78                  break
   79              if START <= x <= END and abs(y) > WIDTH / 2:
   80                  result = "left_stair_lane"
   81                  break
   82              if stopped_at is None and x >= END + .30:
   83                  stopped_at = data.time
   84              if stopped_at is not None and data.time - stopped_at >= 1.5:
   85                  result = ("complete" if landing_contact and upper_contact and x >= END + .15
   86                            and np.linalg.norm(data.qvel[:3]) < .15 and tilt < 15
   87                            else "unstable_finish")
   88                  break
   89      finally:
   90          controller.stop()
   91  
   92      return {
   93          "rise_m": rise,
   94          "speed_m_s": speed,
   95          "result": result,
   96          "simulation_seconds": round(float(data.time), 3),
   97          "furthest_x_m": round(max_x, 3),
   98          "max_trunk_tilt_deg": round(max_tilt, 2),
   99          "landing_foot_contact": landing_contact,
  100          "upper_floor_foot_contact": upper_contact,
  101          "non_foot_contact": contact_pair,
  102      }
  103  
  104  
  105  def main():
  106      parser = argparse.ArgumentParser(description=__doc__)
  107      parser.add_argument("--rise", type=float, default=STANDARD_RISE)
  108      parser.add_argument("--speeds", type=float, nargs="+", default=[.16, .22, .30])
  109      parser.add_argument("--output", type=Path)
  110      args = parser.parse_args()
  111      if not (math.isfinite(args.rise) and 0 < args.rise <= STANDARD_RISE):
  112          parser.error("Use a rise between 0 and 0.25 m.")
  113      if any(not math.isfinite(speed) or not .05 <= speed <= .50 for speed in args.speeds):
  114          parser.error("Use speeds from 0.05 to 0.50 m/s.")
  115      torch.set_num_threads(1)
  116      with TemporaryDirectory(prefix="t2-stair-physics-") as work:
  117          path, _ = with_corridor_collisions(Path(work), stair_rise=args.rise)
  118          results = [run_trial(path, args.rise, speed) for speed in args.speeds]
  119      report = json.dumps(results, indent=2) + "\n"
  120      if args.output:
  121          args.output.write_text(report)
  122      print(report, end="")
  123      return 0 if all(item["result"] == "complete" for item in results) else 1
  124  
  125  
  126  if __name__ == "__main__":
  127      raise SystemExit(main())
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Evaluate the stock T2 walking policy on corridor steps using only MuJoCo.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | import argparse | Python import | import argparse | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 | import json | Python import | import json | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 | import math | Python import | import math | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 | from tempfile import TemporaryDirectory | Python import | from tempfile import TemporaryDirectory | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | import mujoco | Python import | import mujoco | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 | import numpy as np | Python import | import numpy as np | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 | import torch | Python import | import torch | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | from run_t2_walk import STOP_COMMAND, T2WalkTaskCfg, WalkController | Python import | from run_t2_walk import STOP_COMMAND, T2WalkTaskCfg, WalkController | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 | from t2_corridor_course import with_corridor_collisions | Python import | from t2_corridor_course import with_corridor_collisions | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 | from t2_corridor_stairs import END, STANDARD_RISE, START, WIDTH, treads | Python import | from t2_corridor_stairs import END, STANDARD_RISE, START, WIDTH, treads | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | def run_trial(path, rise, speed): | Function definition | Binds run_trial with arguments path, rise, speed . | Defines the callable during module or class initialization; body runs on invocation. | run_trial |
| 19 | config = T2WalkTaskCfg() | Assignment / annotation | Updates config from T2WalkTaskCfg(). | Evaluated in run_trial; state changes may affect later calls. | config |
| 20 | config.robot.mjcf_path = str(path) | Assignment / annotation | Updates config.robot.mjcf_path from str(path). | Evaluated in run_trial; state changes may affect later calls. | config.robot.mjcf_path |
| 21 | controller = WalkController(config) | Assignment / annotation | Updates controller from WalkController(config). | Evaluated in run_trial; state changes may affect later calls. | controller |
| 22 | controller.verify_model_order() | Function or method call | Applies controller.verify_model_order to the configured arguments. | Runs when run_trial reaches the expression. | controller.verify_model_order |
| 23 | model, data = controller.mj_model, controller.mj_data | Assignment / annotation | Updates (model, data) from (controller.mj_model, controller.mj_data). | Evaluated in run_trial; state changes may affect later calls. | (model, data) |
| 24 | trunk = model.body("trunk").id | Assignment / annotation | Updates trunk from model.body('trunk').id. | Evaluated in run_trial; state changes may affect later calls. | trunk |
| 25 | feet = {model.geom(f"{side}_ankle_collision").id for side in ("left", "right")} | Assignment / annotation | Updates feet from {model.geom(f'{side}_ankle_collision').id for side in ('left', 'right')}. | Evaluated in run_trial; state changes may affect later calls. | feet |
| 26 | terrain = {i for i in range(model.ngeom) if model.geom(i).name.startswith("corridor_")} | Assignment / annotation | Updates terrain from {i for i in range(model.ngeom) if model.geom(i).name.startswith('corridor_')}. | Evaluated in run_trial; state changes may affect later calls. | terrain |
| 27 | landing_x, landing_length, landing_z = tuple(treads(rise))[4] | Assignment / annotation | Updates (landing_x, landing_length, landing_z) from tuple(treads(rise))[4]. | Evaluated in run_trial; state changes may affect later calls. | (landing_x, landing_length, landing_z) |
| 28 | force = np.zeros(6) | Assignment / annotation | Updates force from np.zeros(6). | Evaluated in run_trial; state changes may affect later calls. | force |
| 29 | max_x = float(data.qpos[0]) | Assignment / annotation | Updates max_x from float(data.qpos[0]). | Evaluated in run_trial; state changes may affect later calls. | max_x |
| 30 | max_tilt = 0. | Assignment / annotation | Updates max_tilt from 0.0. | Evaluated in run_trial; state changes may affect later calls. | max_tilt |
| 31 | landing_contact = False | Assignment / annotation | Updates landing_contact from False. | Evaluated in run_trial; state changes may affect later calls. | landing_contact |
| 32 | upper_contact = False | Assignment / annotation | Updates upper_contact from False. | Evaluated in run_trial; state changes may affect later calls. | upper_contact |
| 33 | stopped_at = None | Assignment / annotation | Updates stopped_at from None. | Evaluated in run_trial; state changes may affect later calls. | stopped_at |
| 34 | result = "timeout" | Assignment / annotation | Updates result from 'timeout'. | Evaluated in run_trial; state changes may affect later calls. | result |
| 35 | contact_pair = None | Assignment / annotation | Updates contact_pair from None. | Evaluated in run_trial; state changes may affect later calls. | contact_pair |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | controller.update_state() | Function or method call | Applies controller.update_state to the configured arguments. | Runs when run_trial reaches the expression. | controller.update_state |
| 38 | controller.start() | Function or method call | Applies controller.start to the configured arguments. | Runs when run_trial reaches the expression. | controller.start |
| 39 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in run_trial; effects depend on adjacent lines. | Enclosing construct |
| 40 | while data.time &lt; 55.: | Conditional loop | Repeats while data.time &lt; 55.0 is true. | Runs until the guard changes or control exits. | Loop body |
| 41 | if data.time &lt; 2. or stopped_at is not None: | Conditional | Checks data.time &lt; 2.0 or stopped_at is not None. | Only the matching branch executes in run_trial. | Branch body |
| 42 | command = STOP_COMMAND | Assignment / annotation | Updates command from STOP_COMMAND. | Evaluated in run_trial; state changes may affect later calls. | command |
| 43 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in run_trial; effects depend on adjacent lines. | Enclosing construct |
| 44 | rotation = data.xmat[trunk].reshape(3, 3) | Assignment / annotation | Updates rotation from data.xmat[trunk].reshape(3, 3). | Evaluated in run_trial; state changes may affect later calls. | rotation |
| 45 | yaw = math.atan2(rotation[1, 0], rotation[0, 0]) | Assignment / annotation | Updates yaw from math.atan2(rotation[1, 0], rotation[0, 0]). | Evaluated in run_trial; state changes may affect later calls. | yaw |
| 46 | command = (speed, float(np.clip(-data.qpos[1], -.15, .15)), | Assignment / annotation | Updates command from (speed, float(np.clip(-data.qpos[1], -0.15, 0.15)), float(np.clip(-2 * yaw, -0.55, 0.55))). | Evaluated in run_trial; state changes may affect later calls. | command |
| 47 | float(np.clip(-2 * yaw, -.55, .55))) | Function or method call | Applies float to np.clip(-2 * yaw, -0.55, 0.55). | Runs when run_trial reaches the expression. | float |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | controller.vel_command.lin_vel_x, controller.vel_command.lin_vel_y, controller.vel_command.ang_vel_yaw = command | Assignment / annotation | Updates (controller.vel_command.lin_vel_x, controller.vel_command.lin_vel_y, controller.vel_command.an… from command. | Evaluated in run_trial; state changes may affect later calls. | (controller.vel_command.lin_vel_x, controller.vel_command.lin_vel_y, controller.vel_command.an… |
| 50 | controller.update_state() | Function or method call | Applies controller.update_state to the configured arguments. | Runs when run_trial reaches the expression. | controller.update_state |
| 51 | controller.ctrl_step(controller.policy_step()) | Function or method call | Applies controller.ctrl_step to controller.policy_step(). | Runs when run_trial reaches the expression. | controller.ctrl_step |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | x, y = data.qpos[:2] | Assignment / annotation | Updates (x, y) from data.qpos[:2]. | Evaluated in run_trial; state changes may affect later calls. | (x, y) |
| 54 | max_x = max(max_x, float(x)) | Assignment / annotation | Updates max_x from max(max_x, float(x)). | Evaluated in run_trial; state changes may affect later calls. | max_x |
| 55 | tilt = math.degrees(math.acos(float(np.clip(data.xmat[trunk, 8], -1, 1)))) | Assignment / annotation | Updates tilt from math.degrees(math.acos(float(np.clip(data.xmat[trunk, 8], -1, 1)))). | Evaluated in run_trial; state changes may affect later calls. | tilt |
| 56 | max_tilt = max(max_tilt, tilt) | Assignment / annotation | Updates max_tilt from max(max_tilt, tilt). | Evaluated in run_trial; state changes may affect later calls. | max_tilt |
| 57 | for i, contact in enumerate(data.contact): | Iteration | Binds (i, contact) for members of enumerate(data.contact). | Repeats the enclosed operations in run_trial. | Loop body |
| 58 | first, second = int(contact.geom1), int(contact.geom2) | Assignment / annotation | Updates (first, second) from (int(contact.geom1), int(contact.geom2)). | Evaluated in run_trial; state changes may affect later calls. | (first, second) |
| 59 | if first not in terrain: | Conditional | Checks first not in terrain. | Only the matching branch executes in run_trial. | Branch body |
| 60 | first, second = second, first | Assignment / annotation | Updates (first, second) from (second, first). | Evaluated in run_trial; state changes may affect later calls. | (first, second) |
| 61 | if first not in terrain or second in terrain or model.geom_bodyid[second] == 0: | Conditional | Checks first not in terrain or second in terrain or model.geom_bodyid[second] == 0. | Only the matching branch executes in run_trial. | Branch body |
| 62 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in run_trial; effects depend on adjacent lines. | Enclosing construct |
| 63 | mujoco.mj_contactForce(model, data, i, force) | Function or method call | Applies mujoco.mj_contactForce to model, data, i, force. | Runs when run_trial reaches the expression. | mujoco.mj_contactForce |
| 64 | if force[0] &lt;= 20.: | Conditional | Checks force[0] &lt;= 20.0. | Only the matching branch executes in run_trial. | Branch body |
| 65 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in run_trial; effects depend on adjacent lines. | Enclosing construct |
| 66 | if second not in feet: | Conditional | Checks second not in feet. | Only the matching branch executes in run_trial. | Branch body |
| 67 | contact_pair = [model.geom(first).name, model.geom(second).name] | Assignment / annotation | Updates contact_pair from [model.geom(first).name, model.geom(second).name]. | Evaluated in run_trial; state changes may affect later calls. | contact_pair |
| 68 | result = "non_foot_contact" | Assignment / annotation | Updates result from 'non_foot_contact'. | Evaluated in run_trial; state changes may affect later calls. | result |
| 69 | break | Statement / continuation | Contributes break to the surrounding expression, declaration or configuration. | Interpreted in run_trial; effects depend on adjacent lines. | Enclosing construct |
| 70 | cx, _, cz = contact.pos | Assignment / annotation | Updates (cx, _, cz) from contact.pos. | Evaluated in run_trial; state changes may affect later calls. | (cx, _, cz) |
| 71 | landing_contact \|= bool(landing_x &lt;= cx &lt;= landing_x + landing_length | Assignment / annotation | Updates landing_contact from bool(landing_x &lt;= cx &lt;= landing_x + landing_length and abs(cz - landing_z) &lt; 0.045). | Evaluated in run_trial; state changes may affect later calls. | landing_contact |
| 72 | and abs(cz - landing_z) &lt; .045) | Function or method call | Applies abs to cz - landing_z. | Runs when run_trial reaches the expression. | abs |
| 73 | upper_contact \|= bool(cx &gt;= END and abs(cz) &lt; .045) | Assignment / annotation | Updates upper_contact from bool(cx &gt;= END and abs(cz) &lt; 0.045). | Evaluated in run_trial; state changes may affect later calls. | upper_contact |
| 74 | if contact_pair is not None: | Conditional | Checks contact_pair is not None. | Only the matching branch executes in run_trial. | Branch body |
| 75 | break | Statement / continuation | Contributes break to the surrounding expression, declaration or configuration. | Interpreted in run_trial; effects depend on adjacent lines. | Enclosing construct |
| 76 | if tilt &gt; 45: | Conditional | Checks tilt &gt; 45. | Only the matching branch executes in run_trial. | Branch body |
| 77 | result = "excessive_tilt" | Assignment / annotation | Updates result from 'excessive_tilt'. | Evaluated in run_trial; state changes may affect later calls. | result |
| 78 | break | Statement / continuation | Contributes break to the surrounding expression, declaration or configuration. | Interpreted in run_trial; effects depend on adjacent lines. | Enclosing construct |
| 79 | if START &lt;= x &lt;= END and abs(y) &gt; WIDTH / 2: | Conditional | Checks START &lt;= x &lt;= END and abs(y) &gt; WIDTH / 2. | Only the matching branch executes in run_trial. | Branch body |
| 80 | result = "left_stair_lane" | Assignment / annotation | Updates result from 'left_stair_lane'. | Evaluated in run_trial; state changes may affect later calls. | result |
| 81 | break | Statement / continuation | Contributes break to the surrounding expression, declaration or configuration. | Interpreted in run_trial; effects depend on adjacent lines. | Enclosing construct |
| 82 | if stopped_at is None and x &gt;= END + .30: | Conditional | Checks stopped_at is None and x &gt;= END + 0.3. | Only the matching branch executes in run_trial. | Branch body |
| 83 | stopped_at = data.time | Assignment / annotation | Updates stopped_at from data.time. | Evaluated in run_trial; state changes may affect later calls. | stopped_at |
| 84 | if stopped_at is not None and data.time - stopped_at &gt;= 1.5: | Conditional | Checks stopped_at is not None and data.time - stopped_at &gt;= 1.5. | Only the matching branch executes in run_trial. | Branch body |
| 85 | result = ("complete" if landing_contact and upper_contact and x &gt;= END + .15 | Assignment / annotation | Updates result from 'complete' if landing_contact and upper_contact and (x &gt;= END + 0.15) and (np.linalg.norm(data.qvel[:3]) &lt; 0.15) and (tilt &lt; 15) else 'unstable_finish'. | Evaluated in run_trial; state changes may affect later calls. | result |
| 86 | and np.linalg.norm(data.qvel[:3]) &lt; .15 and tilt &lt; 15 | Function or method call | Applies np.linalg.norm to data.qvel[:3]. | Runs when run_trial reaches the expression. | np.linalg.norm |
| 87 | else "unstable_finish") | Statement / continuation | Contributes else "unstable_finish") to the surrounding expression, declaration or configuration. | Interpreted in run_trial; effects depend on adjacent lines. | Enclosing construct |
| 88 | break | Statement / continuation | Contributes break to the surrounding expression, declaration or configuration. | Interpreted in run_trial; effects depend on adjacent lines. | Enclosing construct |
| 89 | finally: | Statement / continuation | Contributes finally: to the surrounding expression, declaration or configuration. | Interpreted in run_trial; effects depend on adjacent lines. | Enclosing construct |
| 90 | controller.stop() | Function or method call | Applies controller.stop to the configured arguments. | Runs when run_trial reaches the expression. | controller.stop |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 | return { | Return | Exits with {'rise_m': rise, 'speed_m_s': speed, 'result': result, 'simulation_seconds': round(float(data.time), 3), 'furthest_x_m': round(max_x, 3), 'max_t…. | Control and any result return to the caller. | Caller |
| 93 | "rise_m": rise, | Statement / continuation | Contributes "rise_m": rise, to the surrounding expression, declaration or configuration. | Interpreted in run_trial; effects depend on adjacent lines. | Enclosing construct |
| 94 | "speed_m_s": speed, | Statement / continuation | Contributes "speed_m_s": speed, to the surrounding expression, declaration or configuration. | Interpreted in run_trial; effects depend on adjacent lines. | Enclosing construct |
| 95 | "result": result, | Statement / continuation | Contributes "result": result, to the surrounding expression, declaration or configuration. | Interpreted in run_trial; effects depend on adjacent lines. | Enclosing construct |
| 96 | "simulation_seconds": round(float(data.time), 3), | Function or method call | Applies round to float(data.time), 3. | Runs when run_trial reaches the expression. | round |
| 97 | "furthest_x_m": round(max_x, 3), | Function or method call | Applies round to max_x, 3. | Runs when run_trial reaches the expression. | round |
| 98 | "max_trunk_tilt_deg": round(max_tilt, 2), | Function or method call | Applies round to max_tilt, 2. | Runs when run_trial reaches the expression. | round |
| 99 | "landing_foot_contact": landing_contact, | Statement / continuation | Contributes "landing_foot_contact": landing_contact, to the surrounding expression, declaration or configuration. | Interpreted in run_trial; effects depend on adjacent lines. | Enclosing construct |
| 100 | "upper_floor_foot_contact": upper_contact, | Statement / continuation | Contributes "upper_floor_foot_contact": upper_contact, to the surrounding expression, declaration or configuration. | Interpreted in run_trial; effects depend on adjacent lines. | Enclosing construct |
| 101 | "non_foot_contact": contact_pair, | Statement / continuation | Contributes "non_foot_contact": contact_pair, to the surrounding expression, declaration or configuration. | Interpreted in run_trial; effects depend on adjacent lines. | Enclosing construct |
| 102 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 105 | def main(): | Function definition | Binds main with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | main |
| 106 | parser = argparse.ArgumentParser(description=__doc__) | Assignment / annotation | Updates parser from argparse.ArgumentParser(description=__doc__). | Evaluated in main; state changes may affect later calls. | parser |
| 107 | parser.add_argument("--rise", type=float, default=STANDARD_RISE) | Function or method call | Applies parser.add_argument to '--rise'. | Runs when main reaches the expression. | parser.add_argument |
| 108 | parser.add_argument("--speeds", type=float, nargs="+", default=[.16, .22, .30]) | Function or method call | Applies parser.add_argument to '--speeds'. | Runs when main reaches the expression. | parser.add_argument |
| 109 | parser.add_argument("--output", type=Path) | Function or method call | Applies parser.add_argument to '--output'. | Runs when main reaches the expression. | parser.add_argument |
| 110 | args = parser.parse_args() | Assignment / annotation | Updates args from parser.parse_args(). | Evaluated in main; state changes may affect later calls. | args |
| 111 | if not (math.isfinite(args.rise) and 0 &lt; args.rise &lt;= STANDARD_RISE): | Conditional | Checks not (math.isfinite(args.rise) and 0 &lt; args.rise &lt;= STANDARD_RISE). | Only the matching branch executes in main. | Branch body |
| 112 | parser.error("Use a rise between 0 and 0.25 m.") | Function or method call | Applies parser.error to 'Use a rise between 0 and 0.25 m.'. | Runs when main reaches the expression. | parser.error |
| 113 | if any(not math.isfinite(speed) or not .05 &lt;= speed &lt;= .50 for speed in args.speeds): | Conditional | Checks any((not math.isfinite(speed) or not 0.05 &lt;= speed &lt;= 0.5 for speed in args.speeds)). | Only the matching branch executes in main. | Branch body |
| 114 | parser.error("Use speeds from 0.05 to 0.50 m/s.") | Function or method call | Applies parser.error to 'Use speeds from 0.05 to 0.50 m/s.'. | Runs when main reaches the expression. | parser.error |
| 115 | torch.set_num_threads(1) | Function or method call | Applies torch.set_num_threads to 1. | Runs when main reaches the expression. | torch.set_num_threads |
| 116 | with TemporaryDirectory(prefix="t2-stair-physics-") as work: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 117 | path, _ = with_corridor_collisions(Path(work), stair_rise=args.rise) | Assignment / annotation | Updates (path, _) from with_corridor_collisions(Path(work), stair_rise=args.rise). | Evaluated in main; state changes may affect later calls. | (path, _) |
| 118 | results = [run_trial(path, args.rise, speed) for speed in args.speeds] | Assignment / annotation | Updates results from [run_trial(path, args.rise, speed) for speed in args.speeds]. | Evaluated in main; state changes may affect later calls. | results |
| 119 | report = json.dumps(results, indent=2) + "\\n" | Assignment / annotation | Updates report from json.dumps(results, indent=2) + '\\n'. | Evaluated in main; state changes may affect later calls. | report |
| 120 | if args.output: | Conditional | Checks args.output. | Only the matching branch executes in main. | Branch body |
| 121 | args.output.write_text(report) | Function or method call | Applies args.output.write_text to report. | Runs when main reaches the expression. | args.output.write_text |
| 122 | print(report, end="") | Function or method call | Applies print to report. | Runs when main reaches the expression. | print |
| 123 | return 0 if all(item["result"] == "complete" for item in results) else 1 | Return | Exits with 0 if all((item['result'] == 'complete' for item in results)) else 1. | Control and any result return to the caller. | Caller |
| 124 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 125 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 126 | if __name__ == "__main__": | Conditional | Checks __name__ == '__main__'. | Only the matching branch executes in module / file scope. | Branch body |
| 127 | raise SystemExit(main()) | Exception | Raises SystemExit(main()). | Unwinds until a compatible handler catches it. | Exception handlers |

<a id="f-055d715a7aead9"></a>

#### 10.1250 Booster_T2/tools/t2_stair_traversal.py

- Package and format — · python · mode depends on caller. 136 lines.
- Role Recognize the corridor stair course from live RGB-D and cross it in MuJoCo..
- Entry Python import / console entry point if registered.
- References [Booster_T2/tools/run_t2_walk.py](part_089.md#f-18a2351b1eaaa4), [Booster_T2/tools/t2_corridor_stairs.py](part_089.md#f-ac08116b3c3592).
- Referenced by [Booster_T2/tools/run_t2_gazebo_walk.py](part_089.md#f-b5896f9323314c).
- Definitions StairTraversal L22, __init__ L23, receive L41, update_cloud L45, matches_descent L64, blocked L73, command L88.

**Original source with line numbers**

```python
    1  """Recognize the corridor stair course from live RGB-D and cross it in MuJoCo."""
    2  
    3  import math
    4  import time
    5  
    6  import numpy as np
    7  from rclpy.qos import qos_profile_sensor_data
    8  from rclpy.time import Time
    9  from scipy.spatial.transform import Rotation
   10  from sensor_msgs.msg import PointCloud2
   11  from sensor_msgs_py import point_cloud2
   12  from tf2_ros import Buffer, TransformException, TransformListener
   13  
   14  from run_t2_walk import STOP_COMMAND
   15  from t2_corridor_stairs import END, START, WALKABLE_RISE, WIDTH, treads
   16  
   17  
   18  CLOUD_TOPIC = "/booster_t2/gazebo/cloud"
   19  STEEP_APPROACH = START - 0.60
   20  
   21  
   22  class StairTraversal:
   23      def __init__(self, node, odom_frame, rise):
   24          self.buffer = Buffer()
   25          self.listener = TransformListener(self.buffer, node)
   26          self.frame = odom_frame
   27          self.subscription = node.create_subscription(
   28              PointCloud2, CLOUD_TOPIC, self.receive, qos_profile_sensor_data,
   29          )
   30          self.cloud = None
   31          self.received_at = -math.inf
   32          self.points = None
   33          self.confirmations = 0
   34          self.recognized = False
   35          self.reached_landing = False
   36          self.done = False
   37          self.stopped_at = None
   38          self.treads = tuple(treads(rise))
   39          self.can_cross = rise <= WALKABLE_RISE
   40  
   41      def receive(self, msg):
   42          if msg.header.frame_id == "camera_optical_frame" and msg.data:
   43              self.cloud = msg
   44  
   45      def update_cloud(self):
   46          if self.cloud is None:
   47              return
   48          msg = self.cloud
   49          try:
   50              tf = self.buffer.lookup_transform(self.frame, msg.header.frame_id,
   51                                                Time.from_msg(msg.header.stamp))
   52          except TransformException:
   53              return
   54          xyz = point_cloud2.read_points_numpy(msg, field_names=("x", "y", "z"), skip_nans=True)
   55          xyz = xyz[np.isfinite(xyz).all(axis=1)]
   56          translation, q = tf.transform.translation, tf.transform.rotation
   57          points = Rotation.from_quat((q.x, q.y, q.z, q.w)).apply(xyz)
   58          self.points = points + (translation.x, translation.y, translation.z)
   59          self.received_at = time.monotonic()
   60          self.cloud = None
   61          if not self.recognized:
   62              self.confirmations = self.confirmations + 1 if self.matches_descent() else 0
   63  
   64      def matches_descent(self):
   65          x, y, z = self.points.T
   66          for start, length, height in self.treads[:5 if self.can_cross else 2]:
   67              on_tread = ((x > start + 0.04) & (x < start + length - 0.04)
   68                          & (abs(z - height) < 0.018) & (abs(y) < WIDTH / 2 - 0.05))
   69              if np.count_nonzero(on_tread) < 10 or np.ptp(y[on_tread]) < 0.27:
   70                  return False
   71          return True
   72  
   73      def blocked(self, forward):
   74          x, y, z = self.points.T
   75          expected = np.zeros_like(z)
   76          for start, length, height in self.treads:
   77              band = (x > start - 0.06) & (x < start + length + 0.06)
   78              expected[band] = height
   79          far = forward + 1.05
   80          if not self.can_cross:
   81              # The descending flight is outside the floor we intend to walk on.
   82              far = min(far, START - 0.08)
   83          return np.count_nonzero(
   84              (x > forward + 0.27) & (x < far) & (abs(y) < 0.30)
   85              & (z > expected + 0.12) & (z < 1.55)
   86          ) >= 12
   87  
   88      def command(self, data):
   89          self.update_cloud()
   90          if data.time < 3:
   91              return STOP_COMMAND
   92          if data.time > 40:
   93              if not self.recognized:
   94                  raise RuntimeError("Stair recognition timed out before confirming the descending profile.")
   95              if not self.can_cross:
   96                  raise RuntimeError("The T2 did not reach the stopping point on the stair approach.")
   97              raise RuntimeError("Stair traversal timed out before the T2 reached the far floor.")
   98          if not self.recognized and self.confirmations >= 3:
   99              self.recognized = True
  100              if not self.can_cross:
  101                  print("RGB-D recognized the 25 cm stairs. Walking to the stopping distance.",
  102                        flush=True)
  103              else:
  104                  print("RGB-D recognized five descending treads. Starting stair traversal.", flush=True)
  105          if time.monotonic() - self.received_at > 1.0:
  106              return STOP_COMMAND
  107  
  108          x, y, _, w, qx, qy, qz = data.qpos[:7]
  109          yaw = math.atan2(2 * (w*qz + qx*qy), 1 - 2 * (qy*qy + qz*qz))
  110          steering = float(np.clip(-y, -0.16, 0.16)), float(np.clip(-2*yaw, -0.55, 0.55))
  111          if not self.can_cross:
  112              if x < STEEP_APPROACH and self.stopped_at is None and not self.blocked(x):
  113                  return 0.16, *steering
  114              if self.recognized and (x >= STEEP_APPROACH or self.stopped_at is not None):
  115                  if self.stopped_at is None:
  116                      self.stopped_at = data.time
  117                  self.done = data.time - self.stopped_at >= 1.5
  118                  if self.done:
  119                      print(f"T2 stopped {START - x:.2f} m before the 25 cm staircase. "
  120                            "The current walking policy cannot traverse this height.", flush=True)
  121              return STOP_COMMAND
  122          if not self.recognized:
  123              return STOP_COMMAND
  124          if self.blocked(x):
  125              return STOP_COMMAND
  126          if abs(y) > WIDTH / 2 - 0.12 and START < x < END:
  127              raise RuntimeError("The T2 drifted too close to the staircase edge.")
  128          if not self.reached_landing and x >= self.treads[4][0] + 0.20:
  129              self.reached_landing = True
  130              print("T2 reached the lower landing. Crossing it and climbing to corridor level.", flush=True)
  131          if x >= END + 0.38 or self.stopped_at is not None:
  132              if self.stopped_at is None:
  133                  self.stopped_at = data.time
  134              self.done = data.time - self.stopped_at >= 1.5
  135              return STOP_COMMAND
  136          return 0.30, *steering
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Recognize the corridor stair course from live RGB-D and cross it in MuJoCo.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | import math | Python import | import math | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | import numpy as np | Python import | import numpy as np | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 | from rclpy.qos import qos_profile_sensor_data | Python import | from rclpy.qos import qos_profile_sensor_data | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 | from rclpy.time import Time | Python import | from rclpy.time import Time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 | from scipy.spatial.transform import Rotation | Python import | from scipy.spatial.transform import Rotation | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 | from sensor_msgs.msg import PointCloud2 | Python import | from sensor_msgs.msg import PointCloud2 | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 | from sensor_msgs_py import point_cloud2 | Python import | from sensor_msgs_py import point_cloud2 | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 | from tf2_ros import Buffer, TransformException, TransformListener | Python import | from tf2_ros import Buffer, TransformException, TransformListener | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | from run_t2_walk import STOP_COMMAND | Python import | from run_t2_walk import STOP_COMMAND | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 | from t2_corridor_stairs import END, START, WALKABLE_RISE, WIDTH, treads | Python import | from t2_corridor_stairs import END, START, WALKABLE_RISE, WIDTH, treads | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | CLOUD_TOPIC = "/booster_t2/gazebo/cloud" | Assignment / annotation | Updates CLOUD_TOPIC from '/booster_t2/gazebo/cloud'. | Evaluated in module / file scope; state changes may affect later calls. | CLOUD_TOPIC |
| 19 | STEEP_APPROACH = START - 0.60 | Assignment / annotation | Updates STEEP_APPROACH from START - 0.6. | Evaluated in module / file scope; state changes may affect later calls. | STEEP_APPROACH |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | class StairTraversal: | Class definition | Binds StairTraversal with bases object. | Class body is evaluated when the definition is reached. | StairTraversal |
| 23 | def __init__(self, node, odom_frame, rise): | Function definition | Binds __init__ with arguments self, node, odom_frame, rise . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 24 | self.buffer = Buffer() | Assignment / annotation | Updates self.buffer from Buffer(). | Evaluated in StairTraversal.__init__; state changes may affect later calls. | self.buffer |
| 25 | self.listener = TransformListener(self.buffer, node) | TF listener setup | Feeds the transform buffer from compatible TF publishers. | self.buffer, node. Runs in StairTraversal.__init__. | TransformListener |
| 26 | self.frame = odom_frame | Assignment / annotation | Updates self.frame from odom_frame. | Evaluated in StairTraversal.__init__; state changes may affect later calls. | self.frame |
| 27 | self.subscription = node.create_subscription( | Subscription registration | Registers a reader and hands compatible received messages to the configured callback. | PointCloud2, CLOUD_TOPIC, self.receive, qos_profile_sensor_data. Runs in StairTraversal.__init__. | node.create_subscription |
| 28 | PointCloud2, CLOUD_TOPIC, self.receive, qos_profile_sensor_data, | Statement / continuation | Contributes PointCloud2, CLOUD_TOPIC, self.receive, qos_profile_sensor_data, to the surrounding expression, declaration or configuration. | Interpreted in StairTraversal.__init__; effects depend on adjacent lines. | Enclosing construct |
| 29 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 30 | self.cloud = None | Assignment / annotation | Updates self.cloud from None. | Evaluated in StairTraversal.__init__; state changes may affect later calls. | self.cloud |
| 31 | self.received_at = -math.inf | Assignment / annotation | Updates self.received_at from -math.inf. | Evaluated in StairTraversal.__init__; state changes may affect later calls. | self.received_at |
| 32 | self.points = None | Assignment / annotation | Updates self.points from None. | Evaluated in StairTraversal.__init__; state changes may affect later calls. | self.points |
| 33 | self.confirmations = 0 | Assignment / annotation | Updates self.confirmations from 0. | Evaluated in StairTraversal.__init__; state changes may affect later calls. | self.confirmations |
| 34 | self.recognized = False | Assignment / annotation | Updates self.recognized from False. | Evaluated in StairTraversal.__init__; state changes may affect later calls. | self.recognized |
| 35 | self.reached_landing = False | Assignment / annotation | Updates self.reached_landing from False. | Evaluated in StairTraversal.__init__; state changes may affect later calls. | self.reached_landing |
| 36 | self.done = False | Assignment / annotation | Updates self.done from False. | Evaluated in StairTraversal.__init__; state changes may affect later calls. | self.done |
| 37 | self.stopped_at = None | Assignment / annotation | Updates self.stopped_at from None. | Evaluated in StairTraversal.__init__; state changes may affect later calls. | self.stopped_at |
| 38 | self.treads = tuple(treads(rise)) | Assignment / annotation | Updates self.treads from tuple(treads(rise)). | Evaluated in StairTraversal.__init__; state changes may affect later calls. | self.treads |
| 39 | self.can_cross = rise &lt;= WALKABLE_RISE | Assignment / annotation | Updates self.can_cross from rise &lt;= WALKABLE_RISE. | Evaluated in StairTraversal.__init__; state changes may affect later calls. | self.can_cross |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | def receive(self, msg): | Function definition | Binds receive with arguments self, msg . | Defines the callable during module or class initialization; body runs on invocation. | receive |
| 42 | if msg.header.frame_id == "camera_optical_frame" and msg.data: | Conditional | Checks msg.header.frame_id == 'camera_optical_frame' and msg.data. | Only the matching branch executes in StairTraversal.receive. | Branch body |
| 43 | self.cloud = msg | Assignment / annotation | Updates self.cloud from msg. | Evaluated in StairTraversal.receive; state changes may affect later calls. | self.cloud |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | def update_cloud(self): | Function definition | Binds update_cloud with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | update_cloud |
| 46 | if self.cloud is None: | Conditional | Checks self.cloud is None. | Only the matching branch executes in StairTraversal.update_cloud. | Branch body |
| 47 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 48 | msg = self.cloud | Assignment / annotation | Updates msg from self.cloud. | Evaluated in StairTraversal.update_cloud; state changes may affect later calls. | msg |
| 49 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in StairTraversal.update_cloud; effects depend on adjacent lines. | Enclosing construct |
| 50 | tf = self.buffer.lookup_transform(self.frame, msg.header.frame_id, | Assignment / annotation | Updates tf from self.buffer.lookup_transform(self.frame, msg.header.frame_id, Time.from_msg(msg.header.stamp)). | Evaluated in StairTraversal.update_cloud; state changes may affect later calls. | tf |
| 51 | Time.from_msg(msg.header.stamp)) | Function or method call | Applies Time.from_msg to msg.header.stamp. | Runs when StairTraversal.update_cloud reaches the expression. | Time.from_msg |
| 52 | except TransformException: | Statement / continuation | Contributes except TransformException: to the surrounding expression, declaration or configuration. | Interpreted in StairTraversal.update_cloud; effects depend on adjacent lines. | Enclosing construct |
| 53 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 54 | xyz = point_cloud2.read_points_numpy(msg, field_names=("x", "y", "z"), skip_nans=True) | Assignment / annotation | Updates xyz from point_cloud2.read_points_numpy(msg, field_names=('x', 'y', 'z'), skip_nans=True). | Evaluated in StairTraversal.update_cloud; state changes may affect later calls. | xyz |
| 55 | xyz = xyz[np.isfinite(xyz).all(axis=1)] | Assignment / annotation | Updates xyz from xyz[np.isfinite(xyz).all(axis=1)]. | Evaluated in StairTraversal.update_cloud; state changes may affect later calls. | xyz |
| 56 | translation, q = tf.transform.translation, tf.transform.rotation | Assignment / annotation | Updates (translation, q) from (tf.transform.translation, tf.transform.rotation). | Evaluated in StairTraversal.update_cloud; state changes may affect later calls. | (translation, q) |
| 57 | points = Rotation.from_quat((q.x, q.y, q.z, q.w)).apply(xyz) | Assignment / annotation | Updates points from Rotation.from_quat((q.x, q.y, q.z, q.w)).apply(xyz). | Evaluated in StairTraversal.update_cloud; state changes may affect later calls. | points |
| 58 | self.points = points + (translation.x, translation.y, translation.z) | Assignment / annotation | Updates self.points from points + (translation.x, translation.y, translation.z). | Evaluated in StairTraversal.update_cloud; state changes may affect later calls. | self.points |
| 59 | self.received_at = time.monotonic() | Assignment / annotation | Updates self.received_at from time.monotonic(). | Evaluated in StairTraversal.update_cloud; state changes may affect later calls. | self.received_at |
| 60 | self.cloud = None | Assignment / annotation | Updates self.cloud from None. | Evaluated in StairTraversal.update_cloud; state changes may affect later calls. | self.cloud |
| 61 | if not self.recognized: | Conditional | Checks not self.recognized. | Only the matching branch executes in StairTraversal.update_cloud. | Branch body |
| 62 | self.confirmations = self.confirmations + 1 if self.matches_descent() else 0 | Assignment / annotation | Updates self.confirmations from self.confirmations + 1 if self.matches_descent() else 0. | Evaluated in StairTraversal.update_cloud; state changes may affect later calls. | self.confirmations |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | def matches_descent(self): | Function definition | Binds matches_descent with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | matches_descent |
| 65 | x, y, z = self.points.T | Assignment / annotation | Updates (x, y, z) from self.points.T. | Evaluated in StairTraversal.matches_descent; state changes may affect later calls. | (x, y, z) |
| 66 | for start, length, height in self.treads[:5 if self.can_cross else 2]: | Iteration | Binds (start, length, height) for members of self.treads[:5 if self.can_cross else 2]. | Repeats the enclosed operations in StairTraversal.matches_descent. | Loop body |
| 67 | on_tread = ((x &gt; start + 0.04) & (x &lt; start + length - 0.04) | Assignment / annotation | Updates on_tread from (x &gt; start + 0.04) & (x &lt; start + length - 0.04) & (abs(z - height) &lt; 0.018) & (abs(y) &lt; WIDTH / 2 - 0.05). | Evaluated in StairTraversal.matches_descent; state changes may affect later calls. | on_tread |
| 68 | & (abs(z - height) &lt; 0.018) & (abs(y) &lt; WIDTH / 2 - 0.05)) | Function or method call | Applies abs to y. | Runs when StairTraversal.matches_descent reaches the expression. | abs |
| 69 | if np.count_nonzero(on_tread) &lt; 10 or np.ptp(y[on_tread]) &lt; 0.27: | Conditional | Checks np.count_nonzero(on_tread) &lt; 10 or np.ptp(y[on_tread]) &lt; 0.27. | Only the matching branch executes in StairTraversal.matches_descent. | Branch body |
| 70 | return False | Return | Exits with False. | Control and any result return to the caller. | Caller |
| 71 | return True | Return | Exits with True. | Control and any result return to the caller. | Caller |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 | def blocked(self, forward): | Function definition | Binds blocked with arguments self, forward . | Defines the callable during module or class initialization; body runs on invocation. | blocked |
| 74 | x, y, z = self.points.T | Assignment / annotation | Updates (x, y, z) from self.points.T. | Evaluated in StairTraversal.blocked; state changes may affect later calls. | (x, y, z) |
| 75 | expected = np.zeros_like(z) | Assignment / annotation | Updates expected from np.zeros_like(z). | Evaluated in StairTraversal.blocked; state changes may affect later calls. | expected |
| 76 | for start, length, height in self.treads: | Iteration | Binds (start, length, height) for members of self.treads. | Repeats the enclosed operations in StairTraversal.blocked. | Loop body |
| 77 | band = (x &gt; start - 0.06) & (x &lt; start + length + 0.06) | Assignment / annotation | Updates band from (x &gt; start - 0.06) & (x &lt; start + length + 0.06). | Evaluated in StairTraversal.blocked; state changes may affect later calls. | band |
| 78 | expected[band] = height | Assignment / annotation | Updates expected[band] from height. | Evaluated in StairTraversal.blocked; state changes may affect later calls. | expected[band] |
| 79 | far = forward + 1.05 | Assignment / annotation | Updates far from forward + 1.05. | Evaluated in StairTraversal.blocked; state changes may affect later calls. | far |
| 80 | if not self.can_cross: | Conditional | Checks not self.can_cross. | Only the matching branch executes in StairTraversal.blocked. | Branch body |
| 81 | # The descending flight is outside the floor we intend to walk on. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 82 | far = min(far, START - 0.08) | Assignment / annotation | Updates far from min(far, START - 0.08). | Evaluated in StairTraversal.blocked; state changes may affect later calls. | far |
| 83 | return np.count_nonzero( | Return | Exits with np.count_nonzero((x &gt; forward + 0.27) & (x &lt; far) & (abs(y) &lt; 0.3) & (z &gt; expected + 0.12) & (z &lt; 1.55)) &gt;= 12. | Control and any result return to the caller. | Caller |
| 84 | (x &gt; forward + 0.27) & (x &lt; far) & (abs(y) &lt; 0.30) | Function or method call | Applies abs to y. | Runs when StairTraversal.blocked reaches the expression. | abs |
| 85 | & (z &gt; expected + 0.12) & (z &lt; 1.55) | Statement / continuation | Contributes & (z &gt; expected + 0.12) & (z &lt; 1.55) to the surrounding expression, declaration or configuration. | Interpreted in StairTraversal.blocked; effects depend on adjacent lines. | Enclosing construct |
| 86 | ) &gt;= 12 | Statement / continuation | Contributes ) &gt;= 12 to the surrounding expression, declaration or configuration. | Interpreted in StairTraversal.blocked; effects depend on adjacent lines. | Enclosing construct |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 88 | def command(self, data): | Function definition | Binds command with arguments self, data . | Defines the callable during module or class initialization; body runs on invocation. | command |
| 89 | self.update_cloud() | Function or method call | Applies self.update_cloud to the configured arguments. | Runs when StairTraversal.command reaches the expression. | self.update_cloud |
| 90 | if data.time &lt; 3: | Conditional | Checks data.time &lt; 3. | Only the matching branch executes in StairTraversal.command. | Branch body |
| 91 | return STOP_COMMAND | Return | Exits with STOP_COMMAND. | Control and any result return to the caller. | Caller |
| 92 | if data.time &gt; 40: | Conditional | Checks data.time &gt; 40. | Only the matching branch executes in StairTraversal.command. | Branch body |
| 93 | if not self.recognized: | Conditional | Checks not self.recognized. | Only the matching branch executes in StairTraversal.command. | Branch body |
| 94 | raise RuntimeError("Stair recognition timed out before confirming the descending profile.") | Exception | Raises RuntimeError('Stair recognition timed out before confirming the descending profile.'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 95 | if not self.can_cross: | Conditional | Checks not self.can_cross. | Only the matching branch executes in StairTraversal.command. | Branch body |
| 96 | raise RuntimeError("The T2 did not reach the stopping point on the stair approach.") | Exception | Raises RuntimeError('The T2 did not reach the stopping point on the stair approach.'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 97 | raise RuntimeError("Stair traversal timed out before the T2 reached the far floor.") | Exception | Raises RuntimeError('Stair traversal timed out before the T2 reached the far floor.'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 98 | if not self.recognized and self.confirmations &gt;= 3: | Conditional | Checks not self.recognized and self.confirmations &gt;= 3. | Only the matching branch executes in StairTraversal.command. | Branch body |
| 99 | self.recognized = True | Assignment / annotation | Updates self.recognized from True. | Evaluated in StairTraversal.command; state changes may affect later calls. | self.recognized |
| 100 | if not self.can_cross: | Conditional | Checks not self.can_cross. | Only the matching branch executes in StairTraversal.command. | Branch body |
| 101 | print("RGB-D recognized the 25 cm stairs. Walking to the stopping distance.", | Function or method call | Applies print to 'RGB-D recognized the 25 cm stairs. Walking to the stopping distance.'. | Runs when StairTraversal.command reaches the expression. | print |
| 102 | flush=True) | Statement / continuation | Contributes flush=True) to the surrounding expression, declaration or configuration. | Interpreted in StairTraversal.command; effects depend on adjacent lines. | Enclosing construct |
| 103 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in StairTraversal.command; effects depend on adjacent lines. | Enclosing construct |
| 104 | print("RGB-D recognized five descending treads. Starting stair traversal.", flush=True) | Function or method call | Applies print to 'RGB-D recognized five descending treads. Starting stair traversal.'. | Runs when StairTraversal.command reaches the expression. | print |
| 105 | if time.monotonic() - self.received_at &gt; 1.0: | Conditional | Checks time.monotonic() - self.received_at &gt; 1.0. | Only the matching branch executes in StairTraversal.command. | Branch body |
| 106 | return STOP_COMMAND | Return | Exits with STOP_COMMAND. | Control and any result return to the caller. | Caller |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 | x, y, _, w, qx, qy, qz = data.qpos[:7] | Assignment / annotation | Updates (x, y, _, w, qx, qy, qz) from data.qpos[:7]. | Evaluated in StairTraversal.command; state changes may affect later calls. | (x, y, _, w, qx, qy, qz) |
| 109 | yaw = math.atan2(2 * (w*qz + qx*qy), 1 - 2 * (qy*qy + qz*qz)) | Assignment / annotation | Updates yaw from math.atan2(2 * (w * qz + qx * qy), 1 - 2 * (qy * qy + qz * qz)). | Evaluated in StairTraversal.command; state changes may affect later calls. | yaw |
| 110 | steering = float(np.clip(-y, -0.16, 0.16)), float(np.clip(-2*yaw, -0.55, 0.55)) | Assignment / annotation | Updates steering from (float(np.clip(-y, -0.16, 0.16)), float(np.clip(-2 * yaw, -0.55, 0.55))). | Evaluated in StairTraversal.command; state changes may affect later calls. | steering |
| 111 | if not self.can_cross: | Conditional | Checks not self.can_cross. | Only the matching branch executes in StairTraversal.command. | Branch body |
| 112 | if x &lt; STEEP_APPROACH and self.stopped_at is None and not self.blocked(x): | Conditional | Checks x &lt; STEEP_APPROACH and self.stopped_at is None and (not self.blocked(x)). | Only the matching branch executes in StairTraversal.command. | Branch body |
| 113 | return 0.16, *steering | Return | Exits with (0.16, *steering). | Control and any result return to the caller. | Caller |
| 114 | if self.recognized and (x &gt;= STEEP_APPROACH or self.stopped_at is not None): | Conditional | Checks self.recognized and (x &gt;= STEEP_APPROACH or self.stopped_at is not None). | Only the matching branch executes in StairTraversal.command. | Branch body |
| 115 | if self.stopped_at is None: | Conditional | Checks self.stopped_at is None. | Only the matching branch executes in StairTraversal.command. | Branch body |
| 116 | self.stopped_at = data.time | Assignment / annotation | Updates self.stopped_at from data.time. | Evaluated in StairTraversal.command; state changes may affect later calls. | self.stopped_at |
| 117 | self.done = data.time - self.stopped_at &gt;= 1.5 | Assignment / annotation | Updates self.done from data.time - self.stopped_at &gt;= 1.5. | Evaluated in StairTraversal.command; state changes may affect later calls. | self.done |
| 118 | if self.done: | Conditional | Checks self.done. | Only the matching branch executes in StairTraversal.command. | Branch body |
| 119 | print(f"T2 stopped {START - x:.2f} m before the 25 cm staircase. " | Function or method call | Applies print to f'T2 stopped {START - x:.2f} m before the 25 cm staircase. The current walking policy cannot traverse this height.'. | Runs when StairTraversal.command reaches the expression. | print |
| 120 | "The current walking policy cannot traverse this height.", flush=True) | Statement / continuation | Contributes "The current walking policy cannot traverse this height.", flush=True) to the surrounding expression, declaration or configuration. | Interpreted in StairTraversal.command; effects depend on adjacent lines. | Enclosing construct |
| 121 | return STOP_COMMAND | Return | Exits with STOP_COMMAND. | Control and any result return to the caller. | Caller |
| 122 | if not self.recognized: | Conditional | Checks not self.recognized. | Only the matching branch executes in StairTraversal.command. | Branch body |
| 123 | return STOP_COMMAND | Return | Exits with STOP_COMMAND. | Control and any result return to the caller. | Caller |
| 124 | if self.blocked(x): | Conditional | Checks self.blocked(x). | Only the matching branch executes in StairTraversal.command. | Branch body |
| 125 | return STOP_COMMAND | Return | Exits with STOP_COMMAND. | Control and any result return to the caller. | Caller |
| 126 | if abs(y) &gt; WIDTH / 2 - 0.12 and START &lt; x &lt; END: | Conditional | Checks abs(y) &gt; WIDTH / 2 - 0.12 and START &lt; x &lt; END. | Only the matching branch executes in StairTraversal.command. | Branch body |
| 127 | raise RuntimeError("The T2 drifted too close to the staircase edge.") | Exception | Raises RuntimeError('The T2 drifted too close to the staircase edge.'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 128 | if not self.reached_landing and x &gt;= self.treads[4][0] + 0.20: | Conditional | Checks not self.reached_landing and x &gt;= self.treads[4][0] + 0.2. | Only the matching branch executes in StairTraversal.command. | Branch body |
| 129 | self.reached_landing = True | Assignment / annotation | Updates self.reached_landing from True. | Evaluated in StairTraversal.command; state changes may affect later calls. | self.reached_landing |
| 130 | print("T2 reached the lower landing. Crossing it and climbing to corridor level.", flush=True) | Function or method call | Applies print to 'T2 reached the lower landing. Crossing it and climbing to corridor level.'. | Runs when StairTraversal.command reaches the expression. | print |
| 131 | if x &gt;= END + 0.38 or self.stopped_at is not None: | Conditional | Checks x &gt;= END + 0.38 or self.stopped_at is not None. | Only the matching branch executes in StairTraversal.command. | Branch body |
| 132 | if self.stopped_at is None: | Conditional | Checks self.stopped_at is None. | Only the matching branch executes in StairTraversal.command. | Branch body |
| 133 | self.stopped_at = data.time | Assignment / annotation | Updates self.stopped_at from data.time. | Evaluated in StairTraversal.command; state changes may affect later calls. | self.stopped_at |
| 134 | self.done = data.time - self.stopped_at &gt;= 1.5 | Assignment / annotation | Updates self.done from data.time - self.stopped_at &gt;= 1.5. | Evaluated in StairTraversal.command; state changes may affect later calls. | self.done |
| 135 | return STOP_COMMAND | Return | Exits with STOP_COMMAND. | Control and any result return to the caller. | Caller |
| 136 | return 0.30, *steering | Return | Exits with (0.3, *steering). | Control and any result return to the caller. | Caller |

<a id="f-0fb94c426aef2c"></a>

#### 10.1251 Booster_T2/tools/t2_steep_stair_preview.py

- Package and format — · python · mode depends on caller. 137 lines.
- Role Preview T2 stair footsteps using MuJoCo kinematics and the corridor geometry..
- Entry Python import / console entry point if registered.
- References [Booster_T2/tools/t2_corridor_stairs.py](part_089.md#f-ac08116b3c3592).
- Referenced by [Booster_T2/tools/run_t2_gazebo_walk.py](part_089.md#f-b5896f9323314c).
- Definitions smooth L19, Step L24, course_steps L30, SteepStairPreview L52, __init__ L55, set_pose L76, advance L114, residual L85.

**Original source with line numbers**

```python
    1  """Preview T2 stair footsteps using MuJoCo kinematics and the corridor geometry."""
    2  
    3  from dataclasses import dataclass
    4  
    5  import mujoco
    6  import numpy as np
    7  from scipy.optimize import least_squares
    8  
    9  from t2_corridor_stairs import END, LANDING, START, STANDARD_RISE, treads
   10  
   11  
   12  SIDES = ("left", "right")
   13  JOINTS = ("hip_pitch", "hip_roll", "hip_yaw", "knee_pitch", "ankle_pitch", "ankle_roll")
   14  STEP_SECONDS = 0.85
   15  SOLE_CLEARANCE = 0.075
   16  FOOT_TRACK = (0.115, -0.115)
   17  
   18  
   19  def smooth(t):
   20      return t * t * (3 - 2 * t)
   21  
   22  
   23  @dataclass(frozen=True)
   24  class Step:
   25      foot: int
   26      target: tuple[float, float]
   27      announcement: str = ""
   28  
   29  
   30  def course_steps():
   31      """Step onto every tread in sequence, with alternating steps on the landing."""
   32      centers = [(start + length / 2, height) for start, length, height in treads(STANDARD_RISE)]
   33      waypoints = [(0.28, 0.), (0.56, 0.), (0.84, 0.), (START - 0.19, 0.)]
   34      # Leave room for the calf beside the higher tread.
   35      waypoints.extend((x + .018, height) for x, height in centers[:4])
   36      landing_x = centers[4][0] - LANDING / 2
   37      landing_z = centers[4][1]
   38      waypoints.extend((landing_x + offset, landing_z) for offset in (.16, .44, .72, 1., 1.28, 1.56, 1.84))
   39      waypoints.extend((x - .018, height) for x, height in centers[5:])
   40      waypoints.extend(((END + 0.18, 0.), (END + 0.46, 0.), (END + 0.74, 0.)))
   41      for index, target in enumerate(waypoints):
   42          lead = index % 2
   43          yield Step(lead, target)
   44          announcement = ""
   45          if np.isclose(target[0], landing_x + .16):
   46              announcement = "25 cm preview: both feet reached the lower landing."
   47          elif np.isclose(target[0], END + .18):
   48              announcement = "25 cm preview: both feet reached the upper corridor floor."
   49          yield Step(1 - lead, target, announcement)
   50  
   51  
   52  class SteepStairPreview:
   53      """Kinematic pose playback. No motor torques or balance dynamics are simulated."""
   54  
   55      def __init__(self, model, data):
   56          self.model = model
   57          self.data = data
   58          self.feet = np.array([[0., 0.], [0., 0.]])
   59          self.steps = iter(course_steps())
   60          self.step = next(self.steps, None)
   61          self.elapsed = 0.
   62          self.done = False
   63          self.legs = []
   64          for side in SIDES:
   65              ids = [model.joint(f"{side}_{name}_joint").id for name in JOINTS]
   66              self.legs.append((model.jnt_qposadr[ids], model.jnt_range[ids].T,
   67                                model.geom(f"{side}_ankle_collision").id))
   68              data.joint(f"{side}_shoulder_roll_joint").qpos[0] = -1.15 if side == "left" else 1.15
   69          self.addresses = np.concatenate([leg[0] for leg in self.legs])
   70          self.limits = np.concatenate([leg[1] for leg in self.legs], axis=1)
   71          data.qpos[self.addresses] = [-.37, 0., 0., .93, -.56, 0.] * 2
   72          data.qpos[2] = .93
   73          self.pitch = 0.
   74          self.set_pose(self.feet, self.feet.mean(axis=0))
   75  
   76      def set_pose(self, feet, center):
   77          model, data = self.model, self.data
   78          geoms = [geom for _, _, geom in self.legs]
   79          targets = np.column_stack((feet[:, 0], FOOT_TRACK, feet[:, 1] + .005))
   80          reference = np.array((center[0] - .04, center[1] + .90, 0.))
   81          previous = np.r_[data.qpos[[0, 2]], self.pitch, data.qpos[self.addresses]]
   82          lower = np.r_[center[0] - .38, center[1] + .65, -.55, self.limits[0]]
   83          upper = np.r_[center[0] + .38, center[1] + 1.08, .55, self.limits[1]]
   84  
   85          def residual(pose):
   86              data.qpos[[0, 2]] = pose[:2]
   87              data.qpos[3:7] = (np.cos(pose[2] / 2), 0., np.sin(pose[2] / 2), 0.)
   88              data.qpos[self.addresses] = pose[3:]
   89              mujoco.mj_kinematics(model, data)
   90              rotations = data.geom_xmat[geoms].reshape(2, 3, 3)
   91              soles = data.geom_xpos[geoms].copy()
   92              # Allow heel and toe contacts and constrain the lowest sole corner.
   93              soles[:, 2] -= np.sum(np.abs(rotations[:, 2, :]) * model.geom_size[geoms], axis=1)
   94              return np.r_[
   95                  (soles - targets).ravel(),
   96                  .18 * (rotations[:, :, 1] - [0., 1., 0.]).ravel(),
   97                  .040 * rotations[:, 2, 0],
   98                  .022 * (pose[:3] - reference),
   99                  .007 * (pose - previous),
  100              ]
  101  
  102          starts = (previous, np.r_[reference - [.14, .03, 0.], [-.45, 0., 0., 1.0, -.55, 0.] * 2])
  103          for initial in starts:
  104              fit = least_squares(residual, np.clip(initial, lower, upper),
  105                                  bounds=(lower, upper), max_nfev=45, gtol=1e-6)
  106              error = residual(fit.x)
  107              if np.max(np.abs(error[:6])) <= .006 and np.max(np.abs(error[6:12])) <= .020:
  108                  break
  109          else:
  110              raise RuntimeError(f"Stair preview cannot reach foot placements {feet.tolist()}.")
  111          self.pitch = fit.x[2]
  112          mujoco.mj_forward(model, data)
  113  
  114      def advance(self, dt):
  115          self.elapsed = min(self.elapsed + dt, STEP_SECONDS)
  116          progress = self.elapsed / STEP_SECONDS
  117          swing = self.step.foot
  118          start = self.feet[swing]
  119          end = np.asarray(self.step.target)
  120          lift = max(start[1], end[1]) + SOLE_CLEARANCE
  121          feet = self.feet.copy()
  122          feet[swing, 0] = start[0] + smooth(float(np.clip((progress - .25) * 2, 0, 1))) * (end[0] - start[0])
  123          if progress < .25:
  124              feet[swing, 1] = start[1] + smooth(progress * 4) * (lift - start[1])
  125          elif progress < .75:
  126              feet[swing, 1] = lift
  127          else:
  128              feet[swing, 1] = lift + smooth((progress - .75) * 4) * (end[1] - lift)
  129          center = self.feet.mean(axis=0) + (end - start) * smooth(progress) / 2
  130          self.set_pose(feet, center)
  131          if self.elapsed >= STEP_SECONDS:
  132              self.feet[swing] = end
  133              if self.step.announcement:
  134                  print(self.step.announcement, flush=True)
  135              self.step = next(self.steps, None)
  136              self.done = self.step is None
  137              self.elapsed = 0.
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Preview T2 stair footsteps using MuJoCo kinematics and the corridor geometry.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | from dataclasses import dataclass | Python import | from dataclasses import dataclass | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | import mujoco | Python import | import mujoco | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | import numpy as np | Python import | import numpy as np | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 | from scipy.optimize import least_squares | Python import | from scipy.optimize import least_squares | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | from t2_corridor_stairs import END, LANDING, START, STANDARD_RISE, treads | Python import | from t2_corridor_stairs import END, LANDING, START, STANDARD_RISE, treads | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | SIDES = ("left", "right") | Assignment / annotation | Updates SIDES from ('left', 'right'). | Evaluated in module / file scope; state changes may affect later calls. | SIDES |
| 13 | JOINTS = ("hip_pitch", "hip_roll", "hip_yaw", "knee_pitch", "ankle_pitch", "ankle_roll") | Assignment / annotation | Updates JOINTS from ('hip_pitch', 'hip_roll', 'hip_yaw', 'knee_pitch', 'ankle_pitch', 'ankle_roll'). | Evaluated in module / file scope; state changes may affect later calls. | JOINTS |
| 14 | STEP_SECONDS = 0.85 | Assignment / annotation | Updates STEP_SECONDS from 0.85. | Evaluated in module / file scope; state changes may affect later calls. | STEP_SECONDS |
| 15 | SOLE_CLEARANCE = 0.075 | Assignment / annotation | Updates SOLE_CLEARANCE from 0.075. | Evaluated in module / file scope; state changes may affect later calls. | SOLE_CLEARANCE |
| 16 | FOOT_TRACK = (0.115, -0.115) | Assignment / annotation | Updates FOOT_TRACK from (0.115, -0.115). | Evaluated in module / file scope; state changes may affect later calls. | FOOT_TRACK |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | def smooth(t): | Function definition | Binds smooth with arguments t . | Defines the callable during module or class initialization; body runs on invocation. | smooth |
| 20 | return t * t * (3 - 2 * t) | Return | Exits with t * t * (3 - 2 * t). | Control and any result return to the caller. | Caller |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | @dataclass(frozen=True) | Function or method call | Applies dataclass to the configured arguments. | Runs when module / file scope reaches the expression. | dataclass |
| 24 | class Step: | Class definition | Binds Step with bases object. | Class body is evaluated when the definition is reached. | Step |
| 25 | foot: int | Assignment / annotation | Updates foot from (annotation only). | Evaluated in Step; state changes may affect later calls. | foot |
| 26 | target: tuple[float, float] | Assignment / annotation | Updates target from (annotation only). | Evaluated in Step; state changes may affect later calls. | target |
| 27 | announcement: str = "" | Assignment / annotation | Updates announcement from ''. | Evaluated in Step; state changes may affect later calls. | announcement |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | def course_steps(): | Function definition | Binds course_steps with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | course_steps |
| 31 | """Step onto every tread in sequence, with alternating steps on the landing.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 32 | centers = [(start + length / 2, height) for start, length, height in treads(STANDARD_RISE)] | Assignment / annotation | Updates centers from [(start + length / 2, height) for start, length, height in treads(STANDARD_RISE)]. | Evaluated in course_steps; state changes may affect later calls. | centers |
| 33 | waypoints = [(0.28, 0.), (0.56, 0.), (0.84, 0.), (START - 0.19, 0.)] | Assignment / annotation | Updates waypoints from [(0.28, 0.0), (0.56, 0.0), (0.84, 0.0), (START - 0.19, 0.0)]. | Evaluated in course_steps; state changes may affect later calls. | waypoints |
| 34 | # Leave room for the calf beside the higher tread. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 35 | waypoints.extend((x + .018, height) for x, height in centers[:4]) | Function or method call | Applies waypoints.extend to ((x + 0.018, height) for x, height in centers[:4]). | Runs when course_steps reaches the expression. | waypoints.extend |
| 36 | landing_x = centers[4][0] - LANDING / 2 | Assignment / annotation | Updates landing_x from centers[4][0] - LANDING / 2. | Evaluated in course_steps; state changes may affect later calls. | landing_x |
| 37 | landing_z = centers[4][1] | Assignment / annotation | Updates landing_z from centers[4][1]. | Evaluated in course_steps; state changes may affect later calls. | landing_z |
| 38 | waypoints.extend((landing_x + offset, landing_z) for offset in (.16, .44, .72, 1., 1.28, 1.56, 1.84)) | Function or method call | Applies waypoints.extend to ((landing_x + offset, landing_z) for offset in (0.16, 0.44, 0.72, 1.0, 1.28, 1.56, 1.84)). | Runs when course_steps reaches the expression. | waypoints.extend |
| 39 | waypoints.extend((x - .018, height) for x, height in centers[5:]) | Function or method call | Applies waypoints.extend to ((x - 0.018, height) for x, height in centers[5:]). | Runs when course_steps reaches the expression. | waypoints.extend |
| 40 | waypoints.extend(((END + 0.18, 0.), (END + 0.46, 0.), (END + 0.74, 0.))) | Function or method call | Applies waypoints.extend to ((END + 0.18, 0.0), (END + 0.46, 0.0), (END + 0.74, 0.0)). | Runs when course_steps reaches the expression. | waypoints.extend |
| 41 | for index, target in enumerate(waypoints): | Iteration | Binds (index, target) for members of enumerate(waypoints). | Repeats the enclosed operations in course_steps. | Loop body |
| 42 | lead = index % 2 | Assignment / annotation | Updates lead from index % 2. | Evaluated in course_steps; state changes may affect later calls. | lead |
| 43 | yield Step(lead, target) | Function or method call | Applies Step to lead, target. | Runs when course_steps reaches the expression. | Step |
| 44 | announcement = "" | Assignment / annotation | Updates announcement from ''. | Evaluated in course_steps; state changes may affect later calls. | announcement |
| 45 | if np.isclose(target[0], landing_x + .16): | Conditional | Checks np.isclose(target[0], landing_x + 0.16). | Only the matching branch executes in course_steps. | Branch body |
| 46 | announcement = "25 cm preview: both feet reached the lower landing." | Assignment / annotation | Updates announcement from '25 cm preview: both feet reached the lower landing.'. | Evaluated in course_steps; state changes may affect later calls. | announcement |
| 47 | elif np.isclose(target[0], END + .18): | Conditional | Checks np.isclose(target[0], END + 0.18). | Only the matching branch executes in course_steps. | Branch body |
| 48 | announcement = "25 cm preview: both feet reached the upper corridor floor." | Assignment / annotation | Updates announcement from '25 cm preview: both feet reached the upper corridor floor.'. | Evaluated in course_steps; state changes may affect later calls. | announcement |
| 49 | yield Step(1 - lead, target, announcement) | Function or method call | Applies Step to 1 - lead, target, announcement. | Runs when course_steps reaches the expression. | Step |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | class SteepStairPreview: | Class definition | Binds SteepStairPreview with bases object. | Class body is evaluated when the definition is reached. | SteepStairPreview |
| 53 | """Kinematic pose playback. No motor torques or balance dynamics are simulated.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | def __init__(self, model, data): | Function definition | Binds __init__ with arguments self, model, data . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 56 | self.model = model | Assignment / annotation | Updates self.model from model. | Evaluated in SteepStairPreview.__init__; state changes may affect later calls. | self.model |
| 57 | self.data = data | Assignment / annotation | Updates self.data from data. | Evaluated in SteepStairPreview.__init__; state changes may affect later calls. | self.data |
| 58 | self.feet = np.array([[0., 0.], [0., 0.]]) | Assignment / annotation | Updates self.feet from np.array([[0.0, 0.0], [0.0, 0.0]]). | Evaluated in SteepStairPreview.__init__; state changes may affect later calls. | self.feet |
| 59 | self.steps = iter(course_steps()) | Assignment / annotation | Updates self.steps from iter(course_steps()). | Evaluated in SteepStairPreview.__init__; state changes may affect later calls. | self.steps |
| 60 | self.step = next(self.steps, None) | Assignment / annotation | Updates self.step from next(self.steps, None). | Evaluated in SteepStairPreview.__init__; state changes may affect later calls. | self.step |
| 61 | self.elapsed = 0. | Assignment / annotation | Updates self.elapsed from 0.0. | Evaluated in SteepStairPreview.__init__; state changes may affect later calls. | self.elapsed |
| 62 | self.done = False | Assignment / annotation | Updates self.done from False. | Evaluated in SteepStairPreview.__init__; state changes may affect later calls. | self.done |
| 63 | self.legs = [] | Assignment / annotation | Updates self.legs from []. | Evaluated in SteepStairPreview.__init__; state changes may affect later calls. | self.legs |
| 64 | for side in SIDES: | Iteration | Binds side for members of SIDES. | Repeats the enclosed operations in SteepStairPreview.__init__. | Loop body |
| 65 | ids = [model.joint(f"{side}_{name}_joint").id for name in JOINTS] | Assignment / annotation | Updates ids from [model.joint(f'{side}_{name}_joint').id for name in JOINTS]. | Evaluated in SteepStairPreview.__init__; state changes may affect later calls. | ids |
| 66 | self.legs.append((model.jnt_qposadr[ids], model.jnt_range[ids].T, | Function or method call | Applies self.legs.append to (model.jnt_qposadr[ids], model.jnt_range[ids].T, model.geom(f'{side}_ankle_collision').id). | Runs when SteepStairPreview.__init__ reaches the expression. | self.legs.append |
| 67 | model.geom(f"{side}_ankle_collision").id)) | Function or method call | Applies model.geom to f'{side}_ankle_collision'. | Runs when SteepStairPreview.__init__ reaches the expression. | model.geom |
| 68 | data.joint(f"{side}_shoulder_roll_joint").qpos[0] = -1.15 if side == "left" else 1.15 | Assignment / annotation | Updates data.joint(f'{side}_shoulder_roll_joint').qpos[0] from -1.15 if side == 'left' else 1.15. | Evaluated in SteepStairPreview.__init__; state changes may affect later calls. | data.joint(f'{side}_shoulder_roll_joint').qpos[0] |
| 69 | self.addresses = np.concatenate([leg[0] for leg in self.legs]) | Assignment / annotation | Updates self.addresses from np.concatenate([leg[0] for leg in self.legs]). | Evaluated in SteepStairPreview.__init__; state changes may affect later calls. | self.addresses |
| 70 | self.limits = np.concatenate([leg[1] for leg in self.legs], axis=1) | Assignment / annotation | Updates self.limits from np.concatenate([leg[1] for leg in self.legs], axis=1). | Evaluated in SteepStairPreview.__init__; state changes may affect later calls. | self.limits |
| 71 | data.qpos[self.addresses] = [-.37, 0., 0., .93, -.56, 0.] * 2 | Assignment / annotation | Updates data.qpos[self.addresses] from [-0.37, 0.0, 0.0, 0.93, -0.56, 0.0] * 2. | Evaluated in SteepStairPreview.__init__; state changes may affect later calls. | data.qpos[self.addresses] |
| 72 | data.qpos[2] = .93 | Assignment / annotation | Updates data.qpos[2] from 0.93. | Evaluated in SteepStairPreview.__init__; state changes may affect later calls. | data.qpos[2] |
| 73 | self.pitch = 0. | Assignment / annotation | Updates self.pitch from 0.0. | Evaluated in SteepStairPreview.__init__; state changes may affect later calls. | self.pitch |
| 74 | self.set_pose(self.feet, self.feet.mean(axis=0)) | Function or method call | Applies self.set_pose to self.feet, self.feet.mean(axis=0). | Runs when SteepStairPreview.__init__ reaches the expression. | self.set_pose |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 | def set_pose(self, feet, center): | Function definition | Binds set_pose with arguments self, feet, center . | Defines the callable during module or class initialization; body runs on invocation. | set_pose |
| 77 | model, data = self.model, self.data | Assignment / annotation | Updates (model, data) from (self.model, self.data). | Evaluated in SteepStairPreview.set_pose; state changes may affect later calls. | (model, data) |
| 78 | geoms = [geom for _, _, geom in self.legs] | Assignment / annotation | Updates geoms from [geom for _, _, geom in self.legs]. | Evaluated in SteepStairPreview.set_pose; state changes may affect later calls. | geoms |
| 79 | targets = np.column_stack((feet[:, 0], FOOT_TRACK, feet[:, 1] + .005)) | Assignment / annotation | Updates targets from np.column_stack((feet[:, 0], FOOT_TRACK, feet[:, 1] + 0.005)). | Evaluated in SteepStairPreview.set_pose; state changes may affect later calls. | targets |
| 80 | reference = np.array((center[0] - .04, center[1] + .90, 0.)) | Assignment / annotation | Updates reference from np.array((center[0] - 0.04, center[1] + 0.9, 0.0)). | Evaluated in SteepStairPreview.set_pose; state changes may affect later calls. | reference |
| 81 | previous = np.r_[data.qpos[[0, 2]], self.pitch, data.qpos[self.addresses]] | Assignment / annotation | Updates previous from np.r_[data.qpos[[0, 2]], self.pitch, data.qpos[self.addresses]]. | Evaluated in SteepStairPreview.set_pose; state changes may affect later calls. | previous |
| 82 | lower = np.r_[center[0] - .38, center[1] + .65, -.55, self.limits[0]] | Assignment / annotation | Updates lower from np.r_[center[0] - 0.38, center[1] + 0.65, -0.55, self.limits[0]]. | Evaluated in SteepStairPreview.set_pose; state changes may affect later calls. | lower |
| 83 | upper = np.r_[center[0] + .38, center[1] + 1.08, .55, self.limits[1]] | Assignment / annotation | Updates upper from np.r_[center[0] + 0.38, center[1] + 1.08, 0.55, self.limits[1]]. | Evaluated in SteepStairPreview.set_pose; state changes may affect later calls. | upper |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 | def residual(pose): | Function definition | Binds residual with arguments pose . | Defines the callable during module or class initialization; body runs on invocation. | residual |
| 86 | data.qpos[[0, 2]] = pose[:2] | Assignment / annotation | Updates data.qpos[[0, 2]] from pose[:2]. | Evaluated in SteepStairPreview.set_pose.residual; state changes may affect later calls. | data.qpos[[0, 2]] |
| 87 | data.qpos[3:7] = (np.cos(pose[2] / 2), 0., np.sin(pose[2] / 2), 0.) | Assignment / annotation | Updates data.qpos[3:7] from (np.cos(pose[2] / 2), 0.0, np.sin(pose[2] / 2), 0.0). | Evaluated in SteepStairPreview.set_pose.residual; state changes may affect later calls. | data.qpos[3:7] |
| 88 | data.qpos[self.addresses] = pose[3:] | Assignment / annotation | Updates data.qpos[self.addresses] from pose[3:]. | Evaluated in SteepStairPreview.set_pose.residual; state changes may affect later calls. | data.qpos[self.addresses] |
| 89 | mujoco.mj_kinematics(model, data) | Function or method call | Applies mujoco.mj_kinematics to model, data. | Runs when SteepStairPreview.set_pose.residual reaches the expression. | mujoco.mj_kinematics |
| 90 | rotations = data.geom_xmat[geoms].reshape(2, 3, 3) | Assignment / annotation | Updates rotations from data.geom_xmat[geoms].reshape(2, 3, 3). | Evaluated in SteepStairPreview.set_pose.residual; state changes may affect later calls. | rotations |
| 91 | soles = data.geom_xpos[geoms].copy() | Assignment / annotation | Updates soles from data.geom_xpos[geoms].copy(). | Evaluated in SteepStairPreview.set_pose.residual; state changes may affect later calls. | soles |
| 92 | # Allow heel and toe contacts and constrain the lowest sole corner. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 93 | soles[:, 2] -= np.sum(np.abs(rotations[:, 2, :]) * model.geom_size[geoms], axis=1) | Assignment / annotation | Updates soles[:, 2] from np.sum(np.abs(rotations[:, 2, :]) * model.geom_size[geoms], axis=1). | Evaluated in SteepStairPreview.set_pose.residual; state changes may affect later calls. | soles[:, 2] |
| 94 | return np.r_[ | Return | Exits with np.r_[(soles - targets).ravel(), 0.18 * (rotations[:, :, 1] - [0.0, 1.0, 0.0]).ravel(), 0.04 * rotations[:, 2, 0], 0.022 * (pose[:3] - reference…. | Control and any result return to the caller. | Caller |
| 95 | (soles - targets).ravel(), | Function or method call | Applies (soles - targets).ravel to the configured arguments. | Runs when SteepStairPreview.set_pose.residual reaches the expression. | (soles - targets).ravel |
| 96 | .18 * (rotations[:, :, 1] - [0., 1., 0.]).ravel(), | Function or method call | Applies (rotations[:, :, 1] - [0.0, 1.0, 0.0]).ravel to the configured arguments. | Runs when SteepStairPreview.set_pose.residual reaches the expression. | (rotations[:, :, 1] - [0.0, 1.0, 0.0]).ravel |
| 97 | .040 * rotations[:, 2, 0], | Statement / continuation | Contributes .040 * rotations[:, 2, 0], to the surrounding expression, declaration or configuration. | Interpreted in SteepStairPreview.set_pose.residual; effects depend on adjacent lines. | Enclosing construct |
| 98 | .022 * (pose[:3] - reference), | Statement / continuation | Contributes .022 * (pose[:3] - reference), to the surrounding expression, declaration or configuration. | Interpreted in SteepStairPreview.set_pose.residual; effects depend on adjacent lines. | Enclosing construct |
| 99 | .007 * (pose - previous), | Statement / continuation | Contributes .007 * (pose - previous), to the surrounding expression, declaration or configuration. | Interpreted in SteepStairPreview.set_pose.residual; effects depend on adjacent lines. | Enclosing construct |
| 100 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 101 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 102 | starts = (previous, np.r_[reference - [.14, .03, 0.], [-.45, 0., 0., 1.0, -.55, 0.] * 2]) | Assignment / annotation | Updates starts from (previous, np.r_[reference - [0.14, 0.03, 0.0], [-0.45, 0.0, 0.0, 1.0, -0.55, 0.0] * 2]). | Evaluated in SteepStairPreview.set_pose; state changes may affect later calls. | starts |
| 103 | for initial in starts: | Iteration | Binds initial for members of starts. | Repeats the enclosed operations in SteepStairPreview.set_pose. | Loop body |
| 104 | fit = least_squares(residual, np.clip(initial, lower, upper), | Assignment / annotation | Updates fit from least_squares(residual, np.clip(initial, lower, upper), bounds=(lower, upper), max_nfev=45, gtol=1e-06). | Evaluated in SteepStairPreview.set_pose; state changes may affect later calls. | fit |
| 105 | bounds=(lower, upper), max_nfev=45, gtol=1e-6) | Statement / continuation | Contributes bounds=(lower, upper), max_nfev=45, gtol=1e-6) to the surrounding expression, declaration or configuration. | Interpreted in SteepStairPreview.set_pose; effects depend on adjacent lines. | Enclosing construct |
| 106 | error = residual(fit.x) | Assignment / annotation | Updates error from residual(fit.x). | Evaluated in SteepStairPreview.set_pose; state changes may affect later calls. | error |
| 107 | if np.max(np.abs(error[:6])) &lt;= .006 and np.max(np.abs(error[6:12])) &lt;= .020: | Conditional | Checks np.max(np.abs(error[:6])) &lt;= 0.006 and np.max(np.abs(error[6:12])) &lt;= 0.02. | Only the matching branch executes in SteepStairPreview.set_pose. | Branch body |
| 108 | break | Statement / continuation | Contributes break to the surrounding expression, declaration or configuration. | Interpreted in SteepStairPreview.set_pose; effects depend on adjacent lines. | Enclosing construct |
| 109 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in SteepStairPreview.set_pose; effects depend on adjacent lines. | Enclosing construct |
| 110 | raise RuntimeError(f"Stair preview cannot reach foot placements {feet.tolist()}.") | Exception | Raises RuntimeError(f'Stair preview cannot reach foot placements {feet.tolist()}.'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 111 | self.pitch = fit.x[2] | Assignment / annotation | Updates self.pitch from fit.x[2]. | Evaluated in SteepStairPreview.set_pose; state changes may affect later calls. | self.pitch |
| 112 | mujoco.mj_forward(model, data) | Function or method call | Applies mujoco.mj_forward to model, data. | Runs when SteepStairPreview.set_pose reaches the expression. | mujoco.mj_forward |
| 113 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 114 | def advance(self, dt): | Function definition | Binds advance with arguments self, dt . | Defines the callable during module or class initialization; body runs on invocation. | advance |
| 115 | self.elapsed = min(self.elapsed + dt, STEP_SECONDS) | Assignment / annotation | Updates self.elapsed from min(self.elapsed + dt, STEP_SECONDS). | Evaluated in SteepStairPreview.advance; state changes may affect later calls. | self.elapsed |
| 116 | progress = self.elapsed / STEP_SECONDS | Assignment / annotation | Updates progress from self.elapsed / STEP_SECONDS. | Evaluated in SteepStairPreview.advance; state changes may affect later calls. | progress |
| 117 | swing = self.step.foot | Assignment / annotation | Updates swing from self.step.foot. | Evaluated in SteepStairPreview.advance; state changes may affect later calls. | swing |
| 118 | start = self.feet[swing] | Assignment / annotation | Updates start from self.feet[swing]. | Evaluated in SteepStairPreview.advance; state changes may affect later calls. | start |
| 119 | end = np.asarray(self.step.target) | Assignment / annotation | Updates end from np.asarray(self.step.target). | Evaluated in SteepStairPreview.advance; state changes may affect later calls. | end |
| 120 | lift = max(start[1], end[1]) + SOLE_CLEARANCE | Assignment / annotation | Updates lift from max(start[1], end[1]) + SOLE_CLEARANCE. | Evaluated in SteepStairPreview.advance; state changes may affect later calls. | lift |
| 121 | feet = self.feet.copy() | Assignment / annotation | Updates feet from self.feet.copy(). | Evaluated in SteepStairPreview.advance; state changes may affect later calls. | feet |
| 122 | feet[swing, 0] = start[0] + smooth(float(np.clip((progress - .25) * 2, 0, 1))) * (end[0] - start[0]) | Assignment / annotation | Updates feet[swing, 0] from start[0] + smooth(float(np.clip((progress - 0.25) * 2, 0, 1))) * (end[0] - start[0]). | Evaluated in SteepStairPreview.advance; state changes may affect later calls. | feet[swing, 0] |
| 123 | if progress &lt; .25: | Conditional | Checks progress &lt; 0.25. | Only the matching branch executes in SteepStairPreview.advance. | Branch body |
| 124 | feet[swing, 1] = start[1] + smooth(progress * 4) * (lift - start[1]) | Assignment / annotation | Updates feet[swing, 1] from start[1] + smooth(progress * 4) * (lift - start[1]). | Evaluated in SteepStairPreview.advance; state changes may affect later calls. | feet[swing, 1] |
| 125 | elif progress &lt; .75: | Conditional | Checks progress &lt; 0.75. | Only the matching branch executes in SteepStairPreview.advance. | Branch body |
| 126 | feet[swing, 1] = lift | Assignment / annotation | Updates feet[swing, 1] from lift. | Evaluated in SteepStairPreview.advance; state changes may affect later calls. | feet[swing, 1] |
| 127 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in SteepStairPreview.advance; effects depend on adjacent lines. | Enclosing construct |
| 128 | feet[swing, 1] = lift + smooth((progress - .75) * 4) * (end[1] - lift) | Assignment / annotation | Updates feet[swing, 1] from lift + smooth((progress - 0.75) * 4) * (end[1] - lift). | Evaluated in SteepStairPreview.advance; state changes may affect later calls. | feet[swing, 1] |
| 129 | center = self.feet.mean(axis=0) + (end - start) * smooth(progress) / 2 | Assignment / annotation | Updates center from self.feet.mean(axis=0) + (end - start) * smooth(progress) / 2. | Evaluated in SteepStairPreview.advance; state changes may affect later calls. | center |
| 130 | self.set_pose(feet, center) | Function or method call | Applies self.set_pose to feet, center. | Runs when SteepStairPreview.advance reaches the expression. | self.set_pose |
| 131 | if self.elapsed &gt;= STEP_SECONDS: | Conditional | Checks self.elapsed &gt;= STEP_SECONDS. | Only the matching branch executes in SteepStairPreview.advance. | Branch body |
| 132 | self.feet[swing] = end | Assignment / annotation | Updates self.feet[swing] from end. | Evaluated in SteepStairPreview.advance; state changes may affect later calls. | self.feet[swing] |
| 133 | if self.step.announcement: | Conditional | Checks self.step.announcement. | Only the matching branch executes in SteepStairPreview.advance. | Branch body |
| 134 | print(self.step.announcement, flush=True) | Function or method call | Applies print to self.step.announcement. | Runs when SteepStairPreview.advance reaches the expression. | print |
| 135 | self.step = next(self.steps, None) | Assignment / annotation | Updates self.step from next(self.steps, None). | Evaluated in SteepStairPreview.advance; state changes may affect later calls. | self.step |
| 136 | self.done = self.step is None | Assignment / annotation | Updates self.done from self.step is None. | Evaluated in SteepStairPreview.advance; state changes may affect later calls. | self.done |
| 137 | self.elapsed = 0. | Assignment / annotation | Updates self.elapsed from 0.0. | Evaluated in SteepStairPreview.advance; state changes may affect later calls. | self.elapsed |


### Source group Workspace and external reference

<a id="f-e9333854d2039e"></a>

#### 10.1252 /opt/ros/kilted/share/rtabmap_launch/launch/rtabmap.launch.py

- Package and format — · python · mode depends on caller. 539 lines.
- Role Installed RTAB-Map launch and conditional ROS executable wiring.
- Entry ROS launch action.
- References [Booster_T2/dashboard/backend/app/robots/booster_t2/actions.py](part_037.md#f-c0bcadef58d2cf).
- Referenced by No incoming static filename match.
- Definitions ConditionalText L18, ConditionalBool L30, launch_setup L42, generate_launch_description L422, __init__ L19, perform L24, __init__ L31, perform L36.

**Original source with line numbers**

```python
    1  #
    2  # To avoid log buffering:
    3  # "stdbuf -o L ros2 launch rtabmap_launch rtabmap.launch.py ..."
    4  #
    5  
    6  import os
    7  
    8  from launch import LaunchDescription, Substitution, LaunchContext
    9  from launch.actions import DeclareLaunchArgument, SetEnvironmentVariable, LogInfo, OpaqueFunction
   10  from launch.substitutions import LaunchConfiguration, ThisLaunchFileDir, PythonExpression
   11  from launch.conditions import IfCondition, UnlessCondition
   12  from launch_ros.actions import Node
   13  from launch_ros.actions import SetParameter
   14  from typing import Text
   15  from ament_index_python.packages import get_package_share_directory
   16  
   17  #Based on https://answers.ros.org/question/363763/ros2-how-best-to-conditionally-include-a-prefix-in-a-launchpy-file/
   18  class ConditionalText(Substitution):
   19      def __init__(self, text_if, text_else, condition):
   20          self.text_if = text_if
   21          self.text_else = text_else
   22          self.condition = condition
   23  
   24      def perform(self, context: 'LaunchContext') -> Text:
   25          if self.condition == True or self.condition == 'true' or self.condition == 'True':
   26              return self.text_if
   27          else:
   28              return self.text_else
   29              
   30  class ConditionalBool(Substitution):
   31      def __init__(self, text_if, text_else, condition):
   32          self.text_if = text_if
   33          self.text_else = text_else
   34          self.condition = condition
   35  
   36      def perform(self, context: 'LaunchContext') -> bool:
   37          if self.condition:
   38              return self.text_if
   39          else:
   40              return self.text_else
   41              
   42  def launch_setup(context, *args, **kwargs):      
   43  
   44      rtabmap_viz_odometry_node_name = "rgbd_odometry"
   45      use_icp_odometry = LaunchConfiguration('icp_odometry').perform(context)
   46      use_icp_odometry = use_icp_odometry == 'true' or use_icp_odometry == 'True'
   47      use_stereo_odometry = LaunchConfiguration('stereo').perform(context)
   48      use_stereo_odometry = use_stereo_odometry == 'true' or use_stereo_odometry == 'True'
   49      if use_icp_odometry:
   50          rtabmap_viz_odometry_node_name = "icp_odometry"
   51      elif use_stereo_odometry:
   52          rtabmap_viz_odometry_node_name = "stereo_odometry"
   53  
   54      return [
   55          DeclareLaunchArgument('depth', default_value=ConditionalText('false', 'true', IfCondition(PythonExpression(["'", LaunchConfiguration('stereo'), "' == 'true'"]))._predicate_func(context)), description=''),
   56          DeclareLaunchArgument('subscribe_rgb', default_value=LaunchConfiguration('depth'), description=''),
   57          DeclareLaunchArgument('args',  default_value=LaunchConfiguration('rtabmap_args'), description='Can be used to pass RTAB-Map\'s parameters or other flags like --udebug and --delete_db_on_start/-d'),
   58          DeclareLaunchArgument('sync_queue_size',  default_value=LaunchConfiguration('queue_size'), description='Queue size of topic synchronizers.'),
   59          DeclareLaunchArgument('qos_image',       default_value=LaunchConfiguration('qos'), description='Specific QoS used for image input data: 0=system default, 1=Reliable, 2=Best Effort.'),
   60          DeclareLaunchArgument('qos_camera_info', default_value=LaunchConfiguration('qos'), description='Specific QoS used for camera info input data: 0=system default, 1=Reliable, 2=Best Effort.'),
   61          DeclareLaunchArgument('qos_scan',        default_value=LaunchConfiguration('qos'), description='Specific QoS used for scan input data: 0=system default, 1=Reliable, 2=Best Effort.'),
   62          DeclareLaunchArgument('qos_odom',        default_value=LaunchConfiguration('qos'), description='Specific QoS used for odometry input data: 0=system default, 1=Reliable, 2=Best Effort.'),
   63          DeclareLaunchArgument('qos_user_data',   default_value=LaunchConfiguration('qos'), description='Specific QoS used for user input data: 0=system default, 1=Reliable, 2=Best Effort.'),
   64          DeclareLaunchArgument('qos_imu',         default_value=LaunchConfiguration('qos'), description='Specific QoS used for imu input data: 0=system default, 1=Reliable, 2=Best Effort.'),
   65          DeclareLaunchArgument('qos_gps',         default_value=LaunchConfiguration('qos'), description='Specific QoS used for gps input data: 0=system default, 1=Reliable, 2=Best Effort.'),
   66          DeclareLaunchArgument('qos_env_sensor',         default_value=LaunchConfiguration('qos'), description='Specific QoS used for env sensor input data: 0=system default, 1=Reliable, 2=Best Effort.'),
   67          
   68          DeclareLaunchArgument('odom_log_level',  default_value=LaunchConfiguration('log_level'), description='Specific ROS logger level for odometry node.'),
   69          
   70          #These arguments should not be modified directly, see referred topics without "_relay" suffix above
   71          DeclareLaunchArgument('rgb_topic_relay',      default_value=ConditionalText(''.join([LaunchConfiguration('rgb_topic').perform(context), "_relay"]), ''.join(LaunchConfiguration('rgb_topic').perform(context)), LaunchConfiguration('compressed').perform(context)), description='Should not be modified manually!'),
   72          DeclareLaunchArgument('depth_topic_relay',      default_value=ConditionalText(''.join([LaunchConfiguration('depth_topic').perform(context), "_relay"]), ''.join(LaunchConfiguration('depth_topic').perform(context)), LaunchConfiguration('compressed').perform(context)), description='Should not be modified manually!'),
   73          DeclareLaunchArgument('left_image_topic_relay',      default_value=ConditionalText(''.join([LaunchConfiguration('left_image_topic').perform(context), "_relay"]), ''.join(LaunchConfiguration('left_image_topic').perform(context)), LaunchConfiguration('compressed').perform(context)), description='Should not be modified manually!'),
   74          DeclareLaunchArgument('right_image_topic_relay',      default_value=ConditionalText(''.join([LaunchConfiguration('right_image_topic').perform(context), "_relay"]), ''.join(LaunchConfiguration('right_image_topic').perform(context)), LaunchConfiguration('compressed').perform(context)), description='Should not be modified manually!'),
   75          DeclareLaunchArgument('rgbd_topic_relay',      default_value=ConditionalText(''.join(LaunchConfiguration('rgbd_topic').perform(context)), ''.join([LaunchConfiguration('rgbd_topic').perform(context), "_relay"]), LaunchConfiguration('rgbd_sync').perform(context)), description='Should not be modified manually!'),
   76      
   77          SetParameter(name='use_sim_time', value=LaunchConfiguration('use_sim_time')),
   78          # 'use_sim_time' will be set on all nodes following the line above
   79      
   80          # Relays RGB-Depth
   81          Node(
   82              package='image_transport', executable='republish', name='republish_rgb',
   83              condition=IfCondition(PythonExpression(["'", LaunchConfiguration('stereo'), "' != 'true' and ('", LaunchConfiguration('subscribe_rgbd'), "' != 'true' or '", LaunchConfiguration('rgbd_sync'),"'=='true') and '", LaunchConfiguration('compressed'), "' == 'true'"])),
   84              remappings=[
   85                  (['in/', LaunchConfiguration('rgb_image_transport')], [LaunchConfiguration('rgb_topic'), '/', LaunchConfiguration('rgb_image_transport')]),
   86                  ('out', LaunchConfiguration('rgb_topic_relay'))], 
   87              arguments=[LaunchConfiguration('rgb_image_transport'), 'raw'],
   88              namespace=LaunchConfiguration('namespace')),
   89          Node(
   90              package='image_transport', executable='republish', name='republish_depth',
   91              condition=IfCondition(PythonExpression(["'", LaunchConfiguration('stereo'), "' != 'true' and ('", LaunchConfiguration('subscribe_rgbd'), "' != 'true' or '", LaunchConfiguration('rgbd_sync'),"'=='true') and '", LaunchConfiguration('compressed'), "' == 'true'"])),
   92              remappings=[
   93                  (['in/', LaunchConfiguration('depth_image_transport')], [LaunchConfiguration('depth_topic'), '/', LaunchConfiguration('depth_image_transport')]),
   94                  ('out', LaunchConfiguration('depth_topic_relay'))], 
   95              arguments=[LaunchConfiguration('depth_image_transport'), 'raw'],
   96              namespace=LaunchConfiguration('namespace')),
   97          Node(
   98              package='rtabmap_sync', executable='rgbd_sync', name="rgbd_sync", output="screen",
   99              emulate_tty=True,
  100              condition=IfCondition(PythonExpression(["'", LaunchConfiguration('stereo'), "' != 'true' and '", LaunchConfiguration('rgbd_sync'), "' == 'true'"])),
  101              parameters=[{
  102                  "approx_sync": LaunchConfiguration('approx_rgbd_sync'),
  103                  "approx_sync_max_interval": LaunchConfiguration('approx_sync_max_interval'),
  104                  "topic_queue_size": LaunchConfiguration('topic_queue_size'),
  105                  "sync_queue_size": LaunchConfiguration('sync_queue_size'),
  106                  "qos": LaunchConfiguration('qos_image'),
  107                  "qos_camera_info": LaunchConfiguration('qos_camera_info'),
  108                  "depth_scale": LaunchConfiguration('depth_scale')}],
  109              remappings=[
  110                  ("rgb/image", LaunchConfiguration('rgb_topic_relay')),
  111                  ("depth/image", LaunchConfiguration('depth_topic_relay')),
  112                  ("rgb/camera_info", LaunchConfiguration('camera_info_topic')),
  113                  ("rgbd_image", LaunchConfiguration('rgbd_topic_relay'))],
  114              namespace=LaunchConfiguration('namespace')),
  115              
  116          # Relays Stereo
  117          Node(
  118              package='image_transport', executable='republish', name='republish_left',
  119              condition=IfCondition(PythonExpression(["'", LaunchConfiguration('stereo'), "' == 'true' and ('", LaunchConfiguration('subscribe_rgbd'), "' != 'true' or '", LaunchConfiguration('rgbd_sync'),"'=='true') and '", LaunchConfiguration('compressed'), "' == 'true'"])),
  120              remappings=[
  121                  (['in/', LaunchConfiguration('rgb_image_transport')], [LaunchConfiguration('left_image_topic'), '/', LaunchConfiguration('rgb_image_transport')]),
  122                  ('out', LaunchConfiguration('left_image_topic_relay'))], 
  123              arguments=[LaunchConfiguration('rgb_image_transport'), 'raw'],
  124              namespace=LaunchConfiguration('namespace')),
  125          Node(
  126              package='image_transport', executable='republish', name='republish_right',
  127              condition=IfCondition(PythonExpression(["'", LaunchConfiguration('stereo'), "' == 'true' and ('", LaunchConfiguration('subscribe_rgbd'), "' != 'true' or '", LaunchConfiguration('rgbd_sync'),"'=='true') and '", LaunchConfiguration('compressed'), "' == 'true'"])),
  128              remappings=[
  129                  (['in/', LaunchConfiguration('rgb_image_transport')], [LaunchConfiguration('right_image_topic'), '/', LaunchConfiguration('rgb_image_transport')]),
  130                  ('out', LaunchConfiguration('right_image_topic_relay'))], 
  131              arguments=[LaunchConfiguration('rgb_image_transport'), 'raw'],
  132              namespace=LaunchConfiguration('namespace')),
  133          Node(
  134              package='rtabmap_sync', executable='stereo_sync', name="stereo_sync", output="screen",
  135              emulate_tty=True,
  136              condition=IfCondition(PythonExpression(["'", LaunchConfiguration('stereo'), "' == 'true' and '", LaunchConfiguration('rgbd_sync'), "' == 'true'"])),
  137              parameters=[{
  138                  "approx_sync": LaunchConfiguration('approx_rgbd_sync'),
  139                  "approx_sync_max_interval": LaunchConfiguration('approx_sync_max_interval'),
  140                  "topic_queue_size": LaunchConfiguration('topic_queue_size'),
  141                  "sync_queue_size": LaunchConfiguration('sync_queue_size'),
  142                  "qos": LaunchConfiguration('qos_image'),
  143                  "qos_camera_info": LaunchConfiguration('qos_camera_info')}],
  144              remappings=[
  145                  ("left/image_rect", LaunchConfiguration('left_image_topic_relay')),
  146                  ("right/image_rect", LaunchConfiguration('right_image_topic_relay')),
  147                  ("left/camera_info", LaunchConfiguration('left_camera_info_topic')),
  148                  ("right/camera_info", LaunchConfiguration('right_camera_info_topic')),
  149                  ("rgbd_image", LaunchConfiguration('rgbd_topic_relay'))],
  150              namespace=LaunchConfiguration('namespace')),
  151              
  152          # Relay rgbd_image
  153          Node(
  154              package='rtabmap_util', executable='rgbd_relay', name="rgbd_relay", output="screen",
  155              emulate_tty=True,
  156              condition=IfCondition(PythonExpression(["'", LaunchConfiguration('rgbd_sync'), "' != 'true' and '", LaunchConfiguration('subscribe_rgbd'), "' == 'true' and '", LaunchConfiguration('compressed'), "' != 'true'"])),
  157              parameters=[{
  158                  "qos": LaunchConfiguration('qos_image')}],
  159              remappings=[
  160                  ("rgbd_image", LaunchConfiguration('rgbd_topic')),
  161                  ("rgbd_image_relay", LaunchConfiguration('rgbd_topic_relay'))],
  162              namespace=LaunchConfiguration('namespace')),
  163          Node(
  164              package='rtabmap_util', executable='rgbd_relay', name="rgbd_relay_uncompress", output="screen",
  165              emulate_tty=True,
  166              condition=IfCondition(PythonExpression(["'", LaunchConfiguration('rgbd_sync'), "' != 'true' and '", LaunchConfiguration('subscribe_rgbd'), "' == 'true' and '", LaunchConfiguration('compressed'), "' == 'true'"])),
  167              parameters=[{
  168                  "uncompress": True,
  169                  "qos": LaunchConfiguration('qos_image')}],
  170              remappings=[
  171                  ("rgbd_image", [LaunchConfiguration('rgbd_topic'), "/compressed"]),
  172                  ("rgbd_image_relay", LaunchConfiguration('rgbd_topic_relay'))],
  173              namespace=LaunchConfiguration('namespace')),
  174                  
  175          # RGB-D odometry
  176          Node(
  177              package='rtabmap_odom', executable='rgbd_odometry', name="rgbd_odometry", output="screen",
  178              emulate_tty=True,
  179              condition=IfCondition(PythonExpression(["'", LaunchConfiguration('icp_odometry'), "' != 'true' and '", LaunchConfiguration('visual_odometry'), "' == 'true' and '", LaunchConfiguration('stereo'), "' != 'true'"])),
  180              parameters=[{
  181                  "frame_id": LaunchConfiguration('frame_id'),
  182                  "odom_frame_id": LaunchConfiguration('vo_frame_id'),
  183                  "publish_tf": LaunchConfiguration('publish_tf_odom'),
  184                  "ground_truth_frame_id": LaunchConfiguration('ground_truth_frame_id').perform(context),
  185                  "ground_truth_base_frame_id": LaunchConfiguration('ground_truth_base_frame_id').perform(context),
  186                  "wait_for_transform": LaunchConfiguration('wait_for_transform'),
  187                  "wait_imu_to_init": LaunchConfiguration('wait_imu_to_init'),
  188                  "always_check_imu_tf": LaunchConfiguration('always_check_imu_tf'),
  189                  "approx_sync": LaunchConfiguration('approx_sync'),
  190                  "approx_sync_max_interval": LaunchConfiguration('approx_sync_max_interval'),
  191                  "config_path": LaunchConfiguration('cfg').perform(context),
  192                  "topic_queue_size": LaunchConfiguration('topic_queue_size'),
  193                  "sync_queue_size": LaunchConfiguration('sync_queue_size'),
  194                  "qos": LaunchConfiguration('qos_image'),
  195                  "qos_camera_info": LaunchConfiguration('qos_camera_info'),
  196                  "qos_imu": LaunchConfiguration('qos_imu'),
  197                  "subscribe_rgbd": LaunchConfiguration('subscribe_rgbd'),
  198                  "guess_frame_id": LaunchConfiguration('odom_guess_frame_id').perform(context),
  199                  "guess_min_translation": LaunchConfiguration('odom_guess_min_translation'),
  200                  "guess_min_rotation": LaunchConfiguration('odom_guess_min_rotation'),
  201                  "always_process_most_recent_frame": LaunchConfiguration('odom_always_process_most_recent_frame')}],
  202              remappings=[
  203                  ("rgb/image", LaunchConfiguration('rgb_topic_relay')),
  204                  ("depth/image", LaunchConfiguration('depth_topic_relay')),
  205                  ("rgb/camera_info", LaunchConfiguration('camera_info_topic')),
  206                  ("rgbd_image", LaunchConfiguration('rgbd_topic_relay')),
  207                  ("odom", LaunchConfiguration('odom_topic')),
  208                  ("imu", LaunchConfiguration('imu_topic'))],
  209              arguments=[LaunchConfiguration("args"), LaunchConfiguration("odom_args"), "--ros-args", "--log-level", [LaunchConfiguration('namespace'), '.rgbd_odometry:=', LaunchConfiguration('odom_log_level')], "--log-level", ['rgbd_odometry:=', LaunchConfiguration('odom_log_level')]],
  210              prefix=LaunchConfiguration('launch_prefix'),
  211              namespace=LaunchConfiguration('namespace')),
  212          
  213          # Stereo odometry
  214          Node(
  215              package='rtabmap_odom', executable='stereo_odometry', name="stereo_odometry", output="screen",
  216              emulate_tty=True,
  217              condition=IfCondition(PythonExpression(["'", LaunchConfiguration('icp_odometry'), "' != 'true' and '", LaunchConfiguration('visual_odometry'), "' == 'true' and '", LaunchConfiguration('stereo'), "' == 'true'"])),
  218              parameters=[{
  219                  "frame_id": LaunchConfiguration('frame_id'),
  220                  "odom_frame_id": LaunchConfiguration('vo_frame_id'),
  221                  "publish_tf": LaunchConfiguration('publish_tf_odom'),
  222                  "ground_truth_frame_id": LaunchConfiguration('ground_truth_frame_id').perform(context),
  223                  "ground_truth_base_frame_id": LaunchConfiguration('ground_truth_base_frame_id').perform(context),
  224                  "wait_for_transform": LaunchConfiguration('wait_for_transform'),
  225                  "wait_imu_to_init": LaunchConfiguration('wait_imu_to_init'),
  226                  "always_check_imu_tf": LaunchConfiguration('always_check_imu_tf'),
  227                  "approx_sync": LaunchConfiguration('approx_sync'),
  228                  "approx_sync_max_interval": LaunchConfiguration('approx_sync_max_interval'),
  229                  "config_path": LaunchConfiguration('cfg').perform(context),
  230                  "topic_queue_size": LaunchConfiguration('topic_queue_size'),
  231                  "sync_queue_size": LaunchConfiguration('sync_queue_size'),
  232                  "qos": LaunchConfiguration('qos_image'),
  233                  "qos_camera_info": LaunchConfiguration('qos_camera_info'),
  234                  "qos_imu": LaunchConfiguration('qos_imu'),
  235                  "subscribe_rgbd": LaunchConfiguration('subscribe_rgbd'),
  236                  "guess_frame_id": LaunchConfiguration('odom_guess_frame_id').perform(context),
  237                  "guess_min_translation": LaunchConfiguration('odom_guess_min_translation'),
  238                  "guess_min_rotation": LaunchConfiguration('odom_guess_min_rotation'),
  239                  "always_process_most_recent_frame": LaunchConfiguration('odom_always_process_most_recent_frame')}],
  240              remappings=[
  241                  ("left/image_rect", LaunchConfiguration('left_image_topic_relay')),
  242                  ("right/image_rect", LaunchConfiguration('right_image_topic_relay')),
  243                  ("left/camera_info", LaunchConfiguration('left_camera_info_topic')),
  244                  ("right/camera_info", LaunchConfiguration('right_camera_info_topic')),
  245                  ("rgbd_image", LaunchConfiguration('rgbd_topic_relay')),
  246                  ("odom", LaunchConfiguration('odom_topic')),
  247                  ("imu", LaunchConfiguration('imu_topic'))],
  248              arguments=[LaunchConfiguration("args"), LaunchConfiguration("odom_args"), "--ros-args", "--log-level", [LaunchConfiguration('namespace'), '.stereo_odometry:=', LaunchConfiguration('odom_log_level')], "--log-level", ['stereo_odometry:=', LaunchConfiguration('odom_log_level')]],
  249              prefix=LaunchConfiguration('launch_prefix'),
  250              namespace=LaunchConfiguration('namespace')),
  251              
  252          # ICP odometry
  253          Node(
  254              package='rtabmap_odom', executable='icp_odometry', name="icp_odometry", output="screen",
  255              emulate_tty=True,
  256              condition=IfCondition(LaunchConfiguration('icp_odometry')),
  257              parameters=[{
  258                  "frame_id": LaunchConfiguration('frame_id'),
  259                  "odom_frame_id": LaunchConfiguration('vo_frame_id'),
  260                  "publish_tf": LaunchConfiguration('publish_tf_odom'),
  261                  "ground_truth_frame_id": LaunchConfiguration('ground_truth_frame_id').perform(context),
  262                  "ground_truth_base_frame_id": LaunchConfiguration('ground_truth_base_frame_id').perform(context),
  263                  "wait_for_transform": LaunchConfiguration('wait_for_transform'),
  264                  "wait_imu_to_init": LaunchConfiguration('wait_imu_to_init'),
  265                  "always_check_imu_tf": LaunchConfiguration('always_check_imu_tf'),
  266                  "approx_sync": LaunchConfiguration('approx_sync'),
  267                  "config_path": LaunchConfiguration('cfg').perform(context),
  268                  "topic_queue_size": LaunchConfiguration('topic_queue_size'),
  269                  "sync_queue_size": LaunchConfiguration('sync_queue_size'),
  270                  "qos": LaunchConfiguration('qos_image'),
  271                  "qos_imu": LaunchConfiguration('qos_imu'),
  272                  "guess_frame_id": LaunchConfiguration('odom_guess_frame_id').perform(context),
  273                  "guess_min_translation": LaunchConfiguration('odom_guess_min_translation'),
  274                  "guess_min_rotation": LaunchConfiguration('odom_guess_min_rotation'),
  275                  "always_process_most_recent_frame": LaunchConfiguration('odom_always_process_most_recent_frame')}],
  276              remappings=[
  277                  ("scan", LaunchConfiguration('scan_topic')),
  278                  ("scan_cloud", LaunchConfiguration('scan_cloud_topic')),
  279                  ("odom", LaunchConfiguration('odom_topic')),
  280                  ("imu", LaunchConfiguration('imu_topic'))],
  281              arguments=[LaunchConfiguration("args"), LaunchConfiguration("odom_args"), "--ros-args", "--log-level", [LaunchConfiguration('namespace'), '.icp_odometry:=', LaunchConfiguration('odom_log_level')], "--log-level", ['icp_odometry:=', LaunchConfiguration('odom_log_level')]],
  282              prefix=LaunchConfiguration('launch_prefix'),
  283              namespace=LaunchConfiguration('namespace')),
  284  
  285          Node(
  286              package='rtabmap_slam', executable='rtabmap', name="rtabmap", output="screen",
  287              emulate_tty=True,
  288              parameters=[{
  289                  "subscribe_depth": LaunchConfiguration('depth'),
  290                  "subscribe_rgbd": LaunchConfiguration('subscribe_rgbd'),
  291                  "subscribe_rgb": LaunchConfiguration('subscribe_rgb'),
  292                  "subscribe_stereo": LaunchConfiguration('stereo'),
  293                  "subscribe_scan": LaunchConfiguration('subscribe_scan'),
  294                  "subscribe_scan_cloud": LaunchConfiguration('subscribe_scan_cloud'),
  295                  "subscribe_user_data": LaunchConfiguration('subscribe_user_data'),
  296                  "subscribe_odom_info": ConditionalBool(True, False, IfCondition(PythonExpression(["'", LaunchConfiguration('icp_odometry'), "' == 'true' or '", LaunchConfiguration('visual_odometry'), "' == 'true'"]))._predicate_func(context)).perform(context),
  297                  "frame_id": LaunchConfiguration('frame_id'),
  298                  "map_frame_id": LaunchConfiguration('map_frame_id'),
  299                  "odom_frame_id": LaunchConfiguration('odom_frame_id').perform(context),
  300                  "publish_tf": LaunchConfiguration('publish_tf_map'),
  301                  "initial_pose": LaunchConfiguration('initial_pose'),
  302                  "use_action_for_goal": LaunchConfiguration('use_action_for_goal'),
  303                  "ground_truth_frame_id": LaunchConfiguration('ground_truth_frame_id').perform(context),
  304                  "ground_truth_base_frame_id": LaunchConfiguration('ground_truth_base_frame_id').perform(context),
  305                  "odom_tf_angular_variance": LaunchConfiguration('odom_tf_angular_variance'),
  306                  "odom_tf_linear_variance": LaunchConfiguration('odom_tf_linear_variance'),
  307                  "odom_sensor_sync": LaunchConfiguration('odom_sensor_sync'),
  308                  "wait_for_transform": LaunchConfiguration('wait_for_transform'),
  309                  "database_path": LaunchConfiguration('database_path'),
  310                  "approx_sync": LaunchConfiguration('approx_sync'),
  311                  "config_path": LaunchConfiguration('cfg').perform(context),
  312                  "topic_queue_size": LaunchConfiguration('topic_queue_size'),
  313                  "sync_queue_size": LaunchConfiguration('sync_queue_size'),
  314                  "qos_image": LaunchConfiguration('qos_image'),
  315                  "qos_scan": LaunchConfiguration('qos_scan'),
  316                  "qos_odom": LaunchConfiguration('qos_odom'),
  317                  "qos_camera_info": LaunchConfiguration('qos_camera_info'),
  318                  "qos_imu": LaunchConfiguration('qos_imu'),
  319                  "qos_gps": LaunchConfiguration('qos_gps'),
  320                  "qos_env_sensor": LaunchConfiguration('qos_env_sensor'),
  321                  "qos_user_data": LaunchConfiguration('qos_user_data'),
  322                  "scan_normal_k": LaunchConfiguration('scan_normal_k'),
  323                  "landmark_linear_variance": LaunchConfiguration('tag_linear_variance'),
  324                  "landmark_angular_variance": LaunchConfiguration('tag_angular_variance'),
  325                  "Mem/IncrementalMemory": ConditionalText("true", "false", IfCondition(PythonExpression(["'", LaunchConfiguration('localization'), "' != 'true'"]))._predicate_func(context)).perform(context),
  326                  "Mem/InitWMWithAllNodes": ConditionalText("true", "false", IfCondition(PythonExpression(["'", LaunchConfiguration('localization'), "' == 'true'"]))._predicate_func(context)).perform(context)
  327              }],
  328              remappings=[
  329                  ("map", LaunchConfiguration('map_topic')),
  330                  ("rgb/image", LaunchConfiguration('rgb_topic_relay')),
  331                  ("depth/image", LaunchConfiguration('depth_topic_relay')),
  332                  ("rgb/camera_info", LaunchConfiguration('camera_info_topic')),
  333                  ("rgbd_image", LaunchConfiguration('rgbd_topic_relay')),
  334                  ("left/image_rect", LaunchConfiguration('left_image_topic_relay')),
  335                  ("right/image_rect", LaunchConfiguration('right_image_topic_relay')),
  336                  ("left/camera_info", LaunchConfiguration('left_camera_info_topic')),
  337                  ("right/camera_info", LaunchConfiguration('right_camera_info_topic')),
  338                  ("scan", LaunchConfiguration('scan_topic')),
  339                  ("scan_cloud", LaunchConfiguration('scan_cloud_topic')),
  340                  ("user_data", LaunchConfiguration('user_data_topic')),
  341                  ("user_data_async", LaunchConfiguration('user_data_async_topic')),
  342                  ("gps/fix", LaunchConfiguration('gps_topic')),
  343                  ("tag_detections", LaunchConfiguration('tag_topic')),
  344                  ("fiducial_transforms", LaunchConfiguration('fiducial_topic')),
  345                  ("env_sensor", LaunchConfiguration('env_sensor_topic')),
  346                  ("odom", LaunchConfiguration('odom_topic')),
  347                  ("imu", LaunchConfiguration('imu_topic')),
  348                  ("goal_out", LaunchConfiguration('output_goal_topic'))],
  349              arguments=[LaunchConfiguration("args"), "--ros-args", "--log-level", [LaunchConfiguration('namespace'), '.rtabmap:=', LaunchConfiguration('log_level')], "--log-level", ['rtabmap:=', LaunchConfiguration('log_level')]],
  350              prefix=LaunchConfiguration('launch_prefix'),
  351              namespace=LaunchConfiguration('namespace')),
  352  
  353          Node(
  354              package='rtabmap_viz', executable='rtabmap_viz', name="rtabmap_viz", output='screen',
  355              emulate_tty=True,
  356              parameters=[{
  357                  "subscribe_depth": LaunchConfiguration('depth'),
  358                  "subscribe_rgbd": LaunchConfiguration('subscribe_rgbd'),
  359                  "subscribe_rgb": LaunchConfiguration('subscribe_rgb'),
  360                  "subscribe_stereo": LaunchConfiguration('stereo'),
  361                  "subscribe_scan": LaunchConfiguration('subscribe_scan'),
  362                  "subscribe_scan_cloud": LaunchConfiguration('subscribe_scan_cloud'),
  363                  "subscribe_user_data": LaunchConfiguration('subscribe_user_data'),
  364                  "subscribe_odom_info": ConditionalBool(True, False, IfCondition(PythonExpression(["'", LaunchConfiguration('icp_odometry'), "' == 'true' or '", LaunchConfiguration('visual_odometry'), "' == 'true'"]))._predicate_func(context)).perform(context),
  365                  "frame_id": LaunchConfiguration('frame_id'),
  366                  "odom_frame_id": LaunchConfiguration('odom_frame_id').perform(context),
  367                  "wait_for_transform": LaunchConfiguration('wait_for_transform'),
  368                  "approx_sync": LaunchConfiguration('approx_sync'),
  369                  "topic_queue_size": LaunchConfiguration('topic_queue_size'),
  370                  "sync_queue_size": LaunchConfiguration('sync_queue_size'),
  371                  "qos_image": LaunchConfiguration('qos_image'),
  372                  "qos_scan": LaunchConfiguration('qos_scan'),
  373                  "qos_odom": LaunchConfiguration('qos_odom'),
  374                  "qos_camera_info": LaunchConfiguration('qos_camera_info'),
  375                  "qos_user_data": LaunchConfiguration('qos_user_data'),
  376                  "odometry_node_name": rtabmap_viz_odometry_node_name
  377              }],
  378              remappings=[
  379                  ("rgb/image", LaunchConfiguration('rgb_topic_relay')),
  380                  ("depth/image", LaunchConfiguration('depth_topic_relay')),
  381                  ("rgb/camera_info", LaunchConfiguration('camera_info_topic')),
  382                  ("rgbd_image", LaunchConfiguration('rgbd_topic_relay')),
  383                  ("left/image_rect", LaunchConfiguration('left_image_topic_relay')),
  384                  ("right/image_rect", LaunchConfiguration('right_image_topic_relay')),
  385                  ("left/camera_info", LaunchConfiguration('left_camera_info_topic')),
  386                  ("right/camera_info", LaunchConfiguration('right_camera_info_topic')),
  387                  ("scan", LaunchConfiguration('scan_topic')),
  388                  ("scan_cloud", LaunchConfiguration('scan_cloud_topic')),
  389                  ("odom", LaunchConfiguration('odom_topic'))],
  390              condition=IfCondition(LaunchConfiguration("rtabmap_viz")),
  391              arguments=[LaunchConfiguration("gui_cfg"), "--ros-args", "--log-level", [LaunchConfiguration('namespace'), '.rtabmap_viz:=', LaunchConfiguration('log_level')], "--log-level", ['rtabmap_viz:=', LaunchConfiguration('log_level')]],
  392              prefix=LaunchConfiguration('launch_prefix'),
  393              namespace=LaunchConfiguration('namespace')),
  394          Node(
  395              package='rviz2', executable='rviz2', name="rviz2", output='screen',
  396              condition=IfCondition(LaunchConfiguration("rviz")),
  397              arguments=[["-d"], [LaunchConfiguration("rviz_cfg")]]),
  398          Node(
  399              package='rtabmap_util', executable='point_cloud_xyzrgb', name="point_cloud_xyzrgb", output='screen',
  400              emulate_tty=True,
  401              condition=IfCondition(LaunchConfiguration("rviz")),
  402              parameters=[{
  403                  "decimation": 4,
  404                  "voxel_size": 0.0,
  405                  "approx_sync": LaunchConfiguration('approx_sync'),
  406                  "approx_sync_max_interval": LaunchConfiguration('approx_sync_max_interval'),
  407                  "qos": LaunchConfiguration('qos_image'),
  408                  "qos_camera_info": LaunchConfiguration('qos_camera_info')
  409              }],
  410              remappings=[
  411                  ('left/image', LaunchConfiguration('left_image_topic_relay')),
  412                  ('right/image', LaunchConfiguration('right_image_topic_relay')),
  413                  ('left/camera_info', LaunchConfiguration('left_camera_info_topic')),
  414                  ('right/camera_info', LaunchConfiguration('right_camera_info_topic')),
  415                  ('rgb/image', LaunchConfiguration('rgb_topic_relay')),
  416                  ('depth/image', LaunchConfiguration('depth_topic_relay')),
  417                  ('rgb/camera_info', LaunchConfiguration('camera_info_topic')),
  418                  ('rgbd_image', LaunchConfiguration('rgbd_topic_relay')),
  419                  ('cloud', 'voxel_cloud')]),
  420          ]
  421  
  422  def generate_launch_description():
  423      
  424      config_rviz = os.path.join(
  425          get_package_share_directory('rtabmap_launch'), 'launch', 'config', 'rgbd.rviz'
  426      )
  427      
  428      return LaunchDescription([
  429          
  430          # Arguments
  431          DeclareLaunchArgument('stereo', default_value='false', description='Use stereo input instead of RGB-D.'),
  432  
  433          DeclareLaunchArgument('localization', default_value='false', description='Launch in localization mode.'),
  434          DeclareLaunchArgument('rtabmap_viz',  default_value='true',  description='Launch RTAB-Map UI (optional).'),
  435          DeclareLaunchArgument('rviz',         default_value='false', description='Launch RVIZ (optional).'),
  436  
  437          DeclareLaunchArgument('use_sim_time', default_value='false', description='Use simulation (Gazebo) clock if true'),
  438  
  439          DeclareLaunchArgument('log_level',    default_value='info', description="ROS logging level (debug, info, warn, error). For RTAB-Map\'s logger level, use \"args\" argument."),
  440  
  441          # Config files
  442          DeclareLaunchArgument('cfg',      default_value='',                        description='To change RTAB-Map\'s parameters, set the path of config file (*.ini) generated by the standalone app.'),
  443          DeclareLaunchArgument('gui_cfg',  default_value='~/.ros/rtabmap_gui.ini',  description='Configuration path of rtabmap_viz.'),
  444          DeclareLaunchArgument('rviz_cfg', default_value=config_rviz,               description='Configuration path of rviz2.'),
  445  
  446          DeclareLaunchArgument('frame_id',       default_value='base_link',          description='Fixed frame id of the robot (base frame), you may set "base_link" or "base_footprint" if they are published. For camera-only config, this could be "camera_link".'),
  447          DeclareLaunchArgument('odom_frame_id',  default_value='',                   description='If set, TF is used to get odometry instead of the topic.'),
  448          DeclareLaunchArgument('map_frame_id',   default_value='map',                description='Output map frame id (TF).'),
  449          DeclareLaunchArgument('map_topic',      default_value='map',                description='Map topic name.'),
  450          DeclareLaunchArgument('publish_tf_map', default_value='true',               description='Publish TF between map and odomerty.'),
  451          DeclareLaunchArgument('namespace',      default_value='rtabmap',            description=''),
  452          DeclareLaunchArgument('database_path',  default_value='~/.ros/rtabmap.db',  description='Where is the map saved/loaded.'),
  453          DeclareLaunchArgument('topic_queue_size', default_value='10',               description='Queue size of individual topic subscribers.'),
  454          DeclareLaunchArgument('queue_size',     default_value='10',                 description='Backward compatibility, use "sync_queue_size" instead.'),
  455          DeclareLaunchArgument('qos',            default_value='0',                  description='General QoS used for sensor input data: 0=system default, 1=Reliable, 2=Best Effort.'),
  456          DeclareLaunchArgument('wait_for_transform', default_value='0.2',            description=''),
  457          DeclareLaunchArgument('rtabmap_args',   default_value='',                   description='Backward compatibility, use "args" instead.'),
  458          DeclareLaunchArgument('launch_prefix',  default_value='',                   description='For debugging purpose, it fills prefix tag of the nodes, e.g., "xterm -e gdb -ex run --args"'),
  459          DeclareLaunchArgument('output',         default_value='screen',             description='Control node output (screen or log).'),
  460          DeclareLaunchArgument('initial_pose',   default_value='',                   description='Set an initial pose (only in localization mode). Format: "x y z roll pitch yaw" or "x y z qx qy qz qw". Default: see "RGBD/StartAtOrigin" doc'),
  461          
  462          DeclareLaunchArgument('output_goal_topic', default_value='/goal_pose',      description='Output goal topic (can be connected to nav2).'),
  463          DeclareLaunchArgument('use_action_for_goal', default_value='false',         description='Connect to nav2\'s navigate_to_pose action server instead of publishing the output goal topic.'),
  464  
  465          DeclareLaunchArgument('ground_truth_frame_id',      default_value='', description='e.g., "world"'),
  466          DeclareLaunchArgument('ground_truth_base_frame_id', default_value='', description='e.g., "tracker", a fake frame matching the frame "frame_id" (but on different TF tree)'),
  467          
  468          DeclareLaunchArgument('approx_sync',  default_value='false',            description='If timestamps of the input topics should be synchronized using approximate or exact time policy.'),
  469          DeclareLaunchArgument('approx_sync_max_interval',  default_value='0.0', description='(sec) 0 means infinite interval duration (used with approx_sync=true)'),
  470  
  471          # RGB-D related topics
  472          DeclareLaunchArgument('rgb_topic',           default_value='/camera/rgb/image_rect_color',       description=''),
  473          DeclareLaunchArgument('depth_topic',         default_value='/camera/depth_registered/image_raw', description=''),
  474          DeclareLaunchArgument('camera_info_topic',   default_value='/camera/rgb/camera_info',            description=''),
  475          
  476          # Stereo related topics
  477          DeclareLaunchArgument('stereo_namespace',        default_value='/stereo_camera', description=''),
  478          DeclareLaunchArgument('left_image_topic',        default_value=[LaunchConfiguration('stereo_namespace'), '/left/image_rect_color'], description=''),
  479          DeclareLaunchArgument('right_image_topic',       default_value=[LaunchConfiguration('stereo_namespace'), '/right/image_rect'], description='Use grayscale image for efficiency'),
  480          DeclareLaunchArgument('left_camera_info_topic',  default_value=[LaunchConfiguration('stereo_namespace'), '/left/camera_info'], description=''),
  481          DeclareLaunchArgument('right_camera_info_topic', default_value=[LaunchConfiguration('stereo_namespace'), '/right/camera_info'], description=''),
  482          
  483          # Use Pre-sync RGBDImage format
  484          DeclareLaunchArgument('rgbd_sync',        default_value='false',      description='Pre-sync rgb_topic, depth_topic, camera_info_topic.'),
  485          DeclareLaunchArgument('approx_rgbd_sync', default_value='true',       description='false=exact synchronization.'),
  486          DeclareLaunchArgument('subscribe_rgbd',   default_value=LaunchConfiguration('rgbd_sync'), description='Already synchronized RGB-D related topic, e.g., with rtabmap_sync/rgbd_sync nodelet.'),
  487          DeclareLaunchArgument('rgbd_topic',       default_value='rgbd_image', description=''),
  488          DeclareLaunchArgument('depth_scale',      default_value='1.0',        description=''),
  489          
  490          # Image topic compression
  491          DeclareLaunchArgument('compressed',            default_value='false', description='If you want to subscribe to compressed image topics'),
  492          DeclareLaunchArgument('rgb_image_transport',   default_value='compressed', description='Common types: compressed, theora (see "rosrun image_transport list_transports")'),
  493          DeclareLaunchArgument('depth_image_transport', default_value='compressedDepth', description='Depth compatible types: compressedDepth (see "rosrun image_transport list_transports")'),
  494         
  495          # LiDAR
  496          DeclareLaunchArgument('subscribe_scan',       default_value='false',       description=''),
  497          DeclareLaunchArgument('scan_topic',           default_value='/scan',       description=''),
  498          DeclareLaunchArgument('subscribe_scan_cloud', default_value='false',       description=''),
  499          DeclareLaunchArgument('scan_cloud_topic',     default_value='/scan_cloud', description=''),
  500          DeclareLaunchArgument('scan_normal_k',        default_value='0',           description=''),
  501          
  502          # Odometry
  503          DeclareLaunchArgument('visual_odometry',            default_value='true',  description='Launch rtabmap visual odometry node.'),
  504          DeclareLaunchArgument('icp_odometry',               default_value='false', description='Launch rtabmap icp odometry node.'),
  505          DeclareLaunchArgument('odom_topic',                 default_value='odom',  description='Odometry topic name.'),
  506          DeclareLaunchArgument('vo_frame_id',                default_value=LaunchConfiguration('odom_topic'), description='Visual/Icp odometry frame ID for TF.'),
  507          DeclareLaunchArgument('publish_tf_odom',            default_value='true',  description=''),
  508          DeclareLaunchArgument('odom_tf_angular_variance',   default_value='0.01',    description='If TF is used to get odometry, this is the default angular variance'),
  509          DeclareLaunchArgument('odom_tf_linear_variance',    default_value='0.001',   description='If TF is used to get odometry, this is the default linear variance'),
  510          DeclareLaunchArgument('odom_args',                  default_value='',      description='More arguments for odometry (overwrite same parameters in rtabmap_args).'),
  511          DeclareLaunchArgument('odom_sensor_sync',           default_value='true', description='Correct each sensor\'s position for the motion between its stamp and the odometry\'s, using TF.'),
  512          DeclareLaunchArgument('odom_guess_frame_id',        default_value='',      description=''),
  513          DeclareLaunchArgument('odom_guess_min_translation', default_value='0.0',   description=''),
  514          DeclareLaunchArgument('odom_guess_min_rotation',    default_value='0.0',   description=''),
  515          DeclareLaunchArgument('odom_always_process_most_recent_frame', default_value='true', description='Odometry: always process latest frame to reduce delay, skipping frames in case odometry is slower than camera frame rate. In case you want to make sure to process all frames (e.g., from a rosbag/dataset) and you don\'t care about delay, set this to false.'),
  516  
  517          # imu
  518          DeclareLaunchArgument('imu_topic',        default_value='/imu/data', description='Used with VIO approaches and for SLAM graph optimization (gravity constraints).'),
  519          DeclareLaunchArgument('wait_imu_to_init', default_value='false',     description=''),
  520          DeclareLaunchArgument('always_check_imu_tf', default_value='true',     description='The odometry node will always check if TF between IMU frame and base frame has changed. If false, it is checked till a valid transform is initialized.'),
  521  
  522          # User Data
  523          DeclareLaunchArgument('subscribe_user_data',   default_value='false',            description='User data synchronized subscription.'),
  524          DeclareLaunchArgument('user_data_topic',       default_value='/user_data',       description=''),
  525          DeclareLaunchArgument('user_data_async_topic', default_value='/user_data_async', description='User data async subscription (rate should be lower than map update rate).'),
  526          
  527          #GPS
  528          DeclareLaunchArgument('gps_topic',  default_value='/gps/fix', description='GPS async subscription. This is used for SLAM graph optimization and loop closure candidates selection.'),
  529  
  530          # Tag/Landmark
  531          DeclareLaunchArgument('tag_topic',            default_value='/detections', description='AprilTag topic async subscription. This is used for SLAM graph optimization and loop closure detection. Landmark poses are also published accordingly to current optimized map. Required: Remove optional frame name parameters from apriltag\'s cfg file so that TF frame can be deducted from topic\'s family and id.'),
  532          DeclareLaunchArgument('tag_linear_variance',  default_value='0.0001',          description=''),
  533          DeclareLaunchArgument('tag_angular_variance', default_value='9999.0',            description='>=9999 means rotation is ignored in optimization, when rotation estimation of the tag is not reliable or not computed.'),
  534          DeclareLaunchArgument('fiducial_topic',       default_value='/fiducial_transforms', description='aruco_detect async subscription, use tag_linear_variance and tag_angular_variance to set covariance.'),
  535          
  536          DeclareLaunchArgument('env_sensor_topic',     default_value='/env_sensor', description='A rtabmap_msgs/EnvSensor topic.'),
  537          OpaqueFunction(function=launch_setup)
  538      ])
  539  
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | # | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | # To avoid log buffering: | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 3 | # "stdbuf -o L ros2 launch rtabmap_launch rtabmap.launch.py ..." | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 4 | # | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | import os | Python import | import os | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | from launch import LaunchDescription, Substitution, LaunchContext | Python import | from launch import LaunchDescription, Substitution, LaunchContext | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 | from launch.actions import DeclareLaunchArgument, SetEnvironmentVariable, LogInfo, OpaqueFunction | Python import | from launch.actions import DeclareLaunchArgument, SetEnvironmentVariable, LogInfo, OpaqueFunction | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 | from launch.substitutions import LaunchConfiguration, ThisLaunchFileDir, PythonExpression | Python import | from launch.substitutions import LaunchConfiguration, ThisLaunchFileDir, PythonExpression | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 | from launch.conditions import IfCondition, UnlessCondition | Python import | from launch.conditions import IfCondition, UnlessCondition | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 | from launch_ros.actions import Node | Python import | from launch_ros.actions import Node | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 | from launch_ros.actions import SetParameter | Python import | from launch_ros.actions import SetParameter | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 | from typing import Text | Python import | from typing import Text | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 | from ament_index_python.packages import get_package_share_directory | Python import | from ament_index_python.packages import get_package_share_directory | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | #Based on https://answers.ros.org/question/363763/ros2-how-best-to-conditionally-include-a-prefix-in-a-launchpy-file/ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 18 | class ConditionalText(Substitution): | Class definition | Binds ConditionalText with bases Substitution. | Class body is evaluated when the definition is reached. | ConditionalText |
| 19 | def __init__(self, text_if, text_else, condition): | Function definition | Binds __init__ with arguments self, text_if, text_else, condition . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 20 | self.text_if = text_if | Assignment / annotation | Updates self.text_if from text_if. | Evaluated in ConditionalText.__init__; state changes may affect later calls. | self.text_if |
| 21 | self.text_else = text_else | Assignment / annotation | Updates self.text_else from text_else. | Evaluated in ConditionalText.__init__; state changes may affect later calls. | self.text_else |
| 22 | self.condition = condition | Assignment / annotation | Updates self.condition from condition. | Evaluated in ConditionalText.__init__; state changes may affect later calls. | self.condition |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | def perform(self, context: 'LaunchContext') -&gt; Text: | Function definition | Binds perform with arguments self, context: 'LaunchContext' . | Defines the callable during module or class initialization; body runs on invocation. | perform |
| 25 | if self.condition == True or self.condition == 'true' or self.condition == 'True': | Conditional | Checks self.condition == True or self.condition == 'true' or self.condition == 'True'. | Only the matching branch executes in ConditionalText.perform. | Branch body |
| 26 | return self.text_if | Return | Exits with self.text_if. | Control and any result return to the caller. | Caller |
| 27 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in ConditionalText.perform; effects depend on adjacent lines. | Enclosing construct |
| 28 | return self.text_else | Return | Exits with self.text_else. | Control and any result return to the caller. | Caller |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | class ConditionalBool(Substitution): | Class definition | Binds ConditionalBool with bases Substitution. | Class body is evaluated when the definition is reached. | ConditionalBool |
| 31 | def __init__(self, text_if, text_else, condition): | Function definition | Binds __init__ with arguments self, text_if, text_else, condition . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 32 | self.text_if = text_if | Assignment / annotation | Updates self.text_if from text_if. | Evaluated in ConditionalBool.__init__; state changes may affect later calls. | self.text_if |
| 33 | self.text_else = text_else | Assignment / annotation | Updates self.text_else from text_else. | Evaluated in ConditionalBool.__init__; state changes may affect later calls. | self.text_else |
| 34 | self.condition = condition | Assignment / annotation | Updates self.condition from condition. | Evaluated in ConditionalBool.__init__; state changes may affect later calls. | self.condition |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | def perform(self, context: 'LaunchContext') -&gt; bool: | Function definition | Binds perform with arguments self, context: 'LaunchContext' . | Defines the callable during module or class initialization; body runs on invocation. | perform |
| 37 | if self.condition: | Conditional | Checks self.condition. | Only the matching branch executes in ConditionalBool.perform. | Branch body |
| 38 | return self.text_if | Return | Exits with self.text_if. | Control and any result return to the caller. | Caller |
| 39 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in ConditionalBool.perform; effects depend on adjacent lines. | Enclosing construct |
| 40 | return self.text_else | Return | Exits with self.text_else. | Control and any result return to the caller. | Caller |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | def launch_setup(context, *args, **kwargs): | Function definition | Binds launch_setup with arguments context, *args, **kwargs . | Defines the callable during module or class initialization; body runs on invocation. | launch_setup |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | rtabmap_viz_odometry_node_name = "rgbd_odometry" | Assignment / annotation | Updates rtabmap_viz_odometry_node_name from 'rgbd_odometry'. | Evaluated in launch_setup; state changes may affect later calls. | rtabmap_viz_odometry_node_name |
| 45 | use_icp_odometry = LaunchConfiguration('icp_odometry').perform(context) | Assignment / annotation | Updates use_icp_odometry from LaunchConfiguration('icp_odometry').perform(context). | Evaluated in launch_setup; state changes may affect later calls. | use_icp_odometry |
| 46 | use_icp_odometry = use_icp_odometry == 'true' or use_icp_odometry == 'True' | Assignment / annotation | Updates use_icp_odometry from use_icp_odometry == 'true' or use_icp_odometry == 'True'. | Evaluated in launch_setup; state changes may affect later calls. | use_icp_odometry |
| 47 | use_stereo_odometry = LaunchConfiguration('stereo').perform(context) | Assignment / annotation | Updates use_stereo_odometry from LaunchConfiguration('stereo').perform(context). | Evaluated in launch_setup; state changes may affect later calls. | use_stereo_odometry |
| 48 | use_stereo_odometry = use_stereo_odometry == 'true' or use_stereo_odometry == 'True' | Assignment / annotation | Updates use_stereo_odometry from use_stereo_odometry == 'true' or use_stereo_odometry == 'True'. | Evaluated in launch_setup; state changes may affect later calls. | use_stereo_odometry |
| 49 | if use_icp_odometry: | Conditional | Checks use_icp_odometry. | Only the matching branch executes in launch_setup. | Branch body |
| 50 | rtabmap_viz_odometry_node_name = "icp_odometry" | Assignment / annotation | Updates rtabmap_viz_odometry_node_name from 'icp_odometry'. | Evaluated in launch_setup; state changes may affect later calls. | rtabmap_viz_odometry_node_name |
| 51 | elif use_stereo_odometry: | Conditional | Checks use_stereo_odometry. | Only the matching branch executes in launch_setup. | Branch body |
| 52 | rtabmap_viz_odometry_node_name = "stereo_odometry" | Assignment / annotation | Updates rtabmap_viz_odometry_node_name from 'stereo_odometry'. | Evaluated in launch_setup; state changes may affect later calls. | rtabmap_viz_odometry_node_name |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | return [ | Return | Exits with [DeclareLaunchArgument('depth', default_value=ConditionalText('false', 'true', IfCondition(PythonExpression(["'", LaunchConfiguration('stereo'),…. | Control and any result return to the caller. | Caller |
| 55 | DeclareLaunchArgument('depth', default_value=ConditionalText('false', 'true', IfCondition(PythonExpression(["'", LaunchConfiguration('stereo'), "' == 'true'"]))._predicate_func(context)), description=''), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'depth', default_value=ConditionalText('false', 'true', IfCondition(PythonExpression(["'", LaunchConfiguration('stereo'), "' == 'true'"]))._predicate_func(context)), descript…. Runs in launch_setup. | DeclareLaunchArgument |
| 56 | DeclareLaunchArgument('subscribe_rgb', default_value=LaunchConfiguration('depth'), description=''), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'subscribe_rgb', default_value=LaunchConfiguration('depth'), description=''. Runs in launch_setup. | DeclareLaunchArgument |
| 57 | DeclareLaunchArgument('args',  default_value=LaunchConfiguration('rtabmap_args'), description='Can be used to pass RTAB-Map\\'s parameters or other flags like --udebug and --delete_db_on_start/-d'), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'args', default_value=LaunchConfiguration('rtabmap_args'), description="Can be used to pass RTAB-Map's parameters or other flags like --udebug and --delete_db_on_start/-d". Runs in launch_setup. | DeclareLaunchArgument |
| 58 | DeclareLaunchArgument('sync_queue_size',  default_value=LaunchConfiguration('queue_size'), description='Queue size of topic synchronizers.'), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'sync_queue_size', default_value=LaunchConfiguration('queue_size'), description='Queue size of topic synchronizers.'. Runs in launch_setup. | DeclareLaunchArgument |
| 59 | DeclareLaunchArgument('qos_image',       default_value=LaunchConfiguration('qos'), description='Specific QoS used for image input data: 0=system default, 1=Reliable, 2=Best Effort.'), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'qos_image', default_value=LaunchConfiguration('qos'), description='Specific QoS used for image input data: 0=system default, 1=Reliable, 2=Best Effort.'. Runs in launch_setup. | DeclareLaunchArgument |
| 60 | DeclareLaunchArgument('qos_camera_info', default_value=LaunchConfiguration('qos'), description='Specific QoS used for camera info input data: 0=system default, 1=Reliable, 2=Best Effort.'), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'qos_camera_info', default_value=LaunchConfiguration('qos'), description='Specific QoS used for camera info input data: 0=system default, 1=Reliable, 2=Best Effort.'. Runs in launch_setup. | DeclareLaunchArgument |
| 61 | DeclareLaunchArgument('qos_scan',        default_value=LaunchConfiguration('qos'), description='Specific QoS used for scan input data: 0=system default, 1=Reliable, 2=Best Effort.'), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'qos_scan', default_value=LaunchConfiguration('qos'), description='Specific QoS used for scan input data: 0=system default, 1=Reliable, 2=Best Effort.'. Runs in launch_setup. | DeclareLaunchArgument |
| 62 | DeclareLaunchArgument('qos_odom',        default_value=LaunchConfiguration('qos'), description='Specific QoS used for odometry input data: 0=system default, 1=Reliable, 2=Best Effort.'), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'qos_odom', default_value=LaunchConfiguration('qos'), description='Specific QoS used for odometry input data: 0=system default, 1=Reliable, 2=Best Effort.'. Runs in launch_setup. | DeclareLaunchArgument |
| 63 | DeclareLaunchArgument('qos_user_data',   default_value=LaunchConfiguration('qos'), description='Specific QoS used for user input data: 0=system default, 1=Reliable, 2=Best Effort.'), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'qos_user_data', default_value=LaunchConfiguration('qos'), description='Specific QoS used for user input data: 0=system default, 1=Reliable, 2=Best Effort.'. Runs in launch_setup. | DeclareLaunchArgument |
| 64 | DeclareLaunchArgument('qos_imu',         default_value=LaunchConfiguration('qos'), description='Specific QoS used for imu input data: 0=system default, 1=Reliable, 2=Best Effort.'), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'qos_imu', default_value=LaunchConfiguration('qos'), description='Specific QoS used for imu input data: 0=system default, 1=Reliable, 2=Best Effort.'. Runs in launch_setup. | DeclareLaunchArgument |
| 65 | DeclareLaunchArgument('qos_gps',         default_value=LaunchConfiguration('qos'), description='Specific QoS used for gps input data: 0=system default, 1=Reliable, 2=Best Effort.'), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'qos_gps', default_value=LaunchConfiguration('qos'), description='Specific QoS used for gps input data: 0=system default, 1=Reliable, 2=Best Effort.'. Runs in launch_setup. | DeclareLaunchArgument |
| 66 | DeclareLaunchArgument('qos_env_sensor',         default_value=LaunchConfiguration('qos'), description='Specific QoS used for env sensor input data: 0=system default, 1=Reliable, 2=Best Effort.'), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'qos_env_sensor', default_value=LaunchConfiguration('qos'), description='Specific QoS used for env sensor input data: 0=system default, 1=Reliable, 2=Best Effort.'. Runs in launch_setup. | DeclareLaunchArgument |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | DeclareLaunchArgument('odom_log_level',  default_value=LaunchConfiguration('log_level'), description='Specific ROS logger level for odometry node.'), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'odom_log_level', default_value=LaunchConfiguration('log_level'), description='Specific ROS logger level for odometry node.'. Runs in launch_setup. | DeclareLaunchArgument |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | #These arguments should not be modified directly, see referred topics without "_relay" suffix above | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 71 | DeclareLaunchArgument('rgb_topic_relay',      default_value=ConditionalText(''.join([LaunchConfiguration('rgb_topic').perform(context), "_relay"]), ''.join(LaunchConfiguration('rgb_topic').perform(context)), LaunchConfiguration('compressed').perform(context)), description='Should not be modified manually!'), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'rgb_topic_relay', default_value=ConditionalText(''.join([LaunchConfiguration('rgb_topic').perform(context), '_relay']), ''.join(LaunchConfiguration('rgb_topic').perform(cont…. Runs in launch_setup. | DeclareLaunchArgument |
| 72 | DeclareLaunchArgument('depth_topic_relay',      default_value=ConditionalText(''.join([LaunchConfiguration('depth_topic').perform(context), "_relay"]), ''.join(LaunchConfiguration('depth_topic').perform(context)), LaunchConfiguration('compressed').perform(context)), description='Should not be modified manually!'), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'depth_topic_relay', default_value=ConditionalText(''.join([LaunchConfiguration('depth_topic').perform(context), '_relay']), ''.join(LaunchConfiguration('depth_topic').perfor…. Runs in launch_setup. | DeclareLaunchArgument |
| 73 | DeclareLaunchArgument('left_image_topic_relay',      default_value=ConditionalText(''.join([LaunchConfiguration('left_image_topic').perform(context), "_relay"]), ''.join(LaunchConfiguration('left_image_topic').perform(context)), LaunchConfiguration('compressed').perform(context)), description='Should not be modified manually!'), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'left_image_topic_relay', default_value=ConditionalText(''.join([LaunchConfiguration('left_image_topic').perform(context), '_relay']), ''.join(LaunchConfiguration('left_image…. Runs in launch_setup. | DeclareLaunchArgument |
| 74 | DeclareLaunchArgument('right_image_topic_relay',      default_value=ConditionalText(''.join([LaunchConfiguration('right_image_topic').perform(context), "_relay"]), ''.join(LaunchConfiguration('right_image_topic').perform(context)), LaunchConfiguration('compressed').perform(context)), description='Should not be modified manually!'), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'right_image_topic_relay', default_value=ConditionalText(''.join([LaunchConfiguration('right_image_topic').perform(context), '_relay']), ''.join(LaunchConfiguration('right_im…. Runs in launch_setup. | DeclareLaunchArgument |
| 75 | DeclareLaunchArgument('rgbd_topic_relay',      default_value=ConditionalText(''.join(LaunchConfiguration('rgbd_topic').perform(context)), ''.join([LaunchConfiguration('rgbd_topic').perform(context), "_relay"]), LaunchConfiguration('rgbd_sync').perform(context)), description='Should not be modified manually!'), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'rgbd_topic_relay', default_value=ConditionalText(''.join(LaunchConfiguration('rgbd_topic').perform(context)), ''.join([LaunchConfiguration('rgbd_topic').perform(context), '_…. Runs in launch_setup. | DeclareLaunchArgument |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 | SetParameter(name='use_sim_time', value=LaunchConfiguration('use_sim_time')), | API call | Invokes SetParameter with the resolved arguments. | name='use_sim_time', value=LaunchConfiguration('use_sim_time'). Runs in launch_setup. | SetParameter |
| 78 | # 'use_sim_time' will be set on all nodes following the line above | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 | # Relays RGB-Depth | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 81 | Node( | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | package='image_transport', executable='republish', name='republish_rgb', condition=IfCondition(PythonExpression(["'", LaunchConfiguration('stereo'), "' != 'true' and ('", Lau…. Runs in launch_setup. | Node |
| 82 | package='image_transport', executable='republish', name='republish_rgb', | Statement / continuation | Contributes package='image_transport', executable='republish', name='republish_rgb', to the surrounding expression, declaration or configuration. | Interpreted in launch_setup; effects depend on adjacent lines. | Enclosing construct |
| 83 | condition=IfCondition(PythonExpression(["'", LaunchConfiguration('stereo'), "' != 'true' and ('", LaunchConfiguration('subscribe_rgbd'), "' != 'true' or '", LaunchConfiguration('rgbd_sync'),"'=='true') and '", LaunchConfiguration('compressed'), "' == 'true'"])), | Function or method call | Applies IfCondition to PythonExpression(["'", LaunchConfiguration('stereo'), "' != 'true' and ('", LaunchConfiguration('subscribe_rgbd'), "' != 'true' or '", LaunchCon…. | Runs when launch_setup reaches the expression. | IfCondition |
| 84 | remappings=[ | Statement / continuation | Contributes remappings=[ to the surrounding expression, declaration or configuration. | Interpreted in launch_setup; effects depend on adjacent lines. | Enclosing construct |
| 85 | (['in/', LaunchConfiguration('rgb_image_transport')], [LaunchConfiguration('rgb_topic'), '/', LaunchConfiguration('rgb_image_transport')]), | Function or method call | Applies LaunchConfiguration to 'rgb_image_transport'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 86 | ('out', LaunchConfiguration('rgb_topic_relay'))], | Function or method call | Applies LaunchConfiguration to 'rgb_topic_relay'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 87 | arguments=[LaunchConfiguration('rgb_image_transport'), 'raw'], | Function or method call | Applies LaunchConfiguration to 'rgb_image_transport'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 88 | namespace=LaunchConfiguration('namespace')), | Function or method call | Applies LaunchConfiguration to 'namespace'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 89 | Node( | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | package='image_transport', executable='republish', name='republish_depth', condition=IfCondition(PythonExpression(["'", LaunchConfiguration('stereo'), "' != 'true' and ('", L…. Runs in launch_setup. | Node |
| 90 | package='image_transport', executable='republish', name='republish_depth', | Statement / continuation | Contributes package='image_transport', executable='republish', name='republish_depth', to the surrounding expression, declaration or configuration. | Interpreted in launch_setup; effects depend on adjacent lines. | Enclosing construct |
| 91 | condition=IfCondition(PythonExpression(["'", LaunchConfiguration('stereo'), "' != 'true' and ('", LaunchConfiguration('subscribe_rgbd'), "' != 'true' or '", LaunchConfiguration('rgbd_sync'),"'=='true') and '", LaunchConfiguration('compressed'), "' == 'true'"])), | Function or method call | Applies IfCondition to PythonExpression(["'", LaunchConfiguration('stereo'), "' != 'true' and ('", LaunchConfiguration('subscribe_rgbd'), "' != 'true' or '", LaunchCon…. | Runs when launch_setup reaches the expression. | IfCondition |
| 92 | remappings=[ | Statement / continuation | Contributes remappings=[ to the surrounding expression, declaration or configuration. | Interpreted in launch_setup; effects depend on adjacent lines. | Enclosing construct |
| 93 | (['in/', LaunchConfiguration('depth_image_transport')], [LaunchConfiguration('depth_topic'), '/', LaunchConfiguration('depth_image_transport')]), | Function or method call | Applies LaunchConfiguration to 'depth_image_transport'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 94 | ('out', LaunchConfiguration('depth_topic_relay'))], | Function or method call | Applies LaunchConfiguration to 'depth_topic_relay'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 95 | arguments=[LaunchConfiguration('depth_image_transport'), 'raw'], | Function or method call | Applies LaunchConfiguration to 'depth_image_transport'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 96 | namespace=LaunchConfiguration('namespace')), | Function or method call | Applies LaunchConfiguration to 'namespace'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 97 | Node( | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | package='rtabmap_sync', executable='rgbd_sync', name='rgbd_sync', output='screen', emulate_tty=True, condition=IfCondition(PythonExpression(["'", LaunchConfiguration('stereo'…. Runs in launch_setup. | Node |
| 98 | package='rtabmap_sync', executable='rgbd_sync', name="rgbd_sync", output="screen", | Statement / continuation | Contributes package='rtabmap_sync', executable='rgbd_sync', name="rgbd_sync", output="screen", to the surrounding expression, declaration or configuration. | Interpreted in launch_setup; effects depend on adjacent lines. | Enclosing construct |
| 99 | emulate_tty=True, | Statement / continuation | Contributes emulate_tty=True, to the surrounding expression, declaration or configuration. | Interpreted in launch_setup; effects depend on adjacent lines. | Enclosing construct |
| 100 | condition=IfCondition(PythonExpression(["'", LaunchConfiguration('stereo'), "' != 'true' and '", LaunchConfiguration('rgbd_sync'), "' == 'true'"])), | Function or method call | Applies IfCondition to PythonExpression(["'", LaunchConfiguration('stereo'), "' != 'true' and '", LaunchConfiguration('rgbd_sync'), "' == 'true'"]). | Runs when launch_setup reaches the expression. | IfCondition |
| 101 | parameters=[{ | Statement / continuation | Contributes parameters=[{ to the surrounding expression, declaration or configuration. | Interpreted in launch_setup; effects depend on adjacent lines. | Enclosing construct |
| 102 | "approx_sync": LaunchConfiguration('approx_rgbd_sync'), | Function or method call | Applies LaunchConfiguration to 'approx_rgbd_sync'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 103 | "approx_sync_max_interval": LaunchConfiguration('approx_sync_max_interval'), | Function or method call | Applies LaunchConfiguration to 'approx_sync_max_interval'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 104 | "topic_queue_size": LaunchConfiguration('topic_queue_size'), | Function or method call | Applies LaunchConfiguration to 'topic_queue_size'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 105 | "sync_queue_size": LaunchConfiguration('sync_queue_size'), | Function or method call | Applies LaunchConfiguration to 'sync_queue_size'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 106 | "qos": LaunchConfiguration('qos_image'), | Function or method call | Applies LaunchConfiguration to 'qos_image'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 107 | "qos_camera_info": LaunchConfiguration('qos_camera_info'), | Function or method call | Applies LaunchConfiguration to 'qos_camera_info'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 108 | "depth_scale": LaunchConfiguration('depth_scale')}], | Function or method call | Applies LaunchConfiguration to 'depth_scale'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 109 | remappings=[ | Statement / continuation | Contributes remappings=[ to the surrounding expression, declaration or configuration. | Interpreted in launch_setup; effects depend on adjacent lines. | Enclosing construct |
| 110 | ("rgb/image", LaunchConfiguration('rgb_topic_relay')), | Function or method call | Applies LaunchConfiguration to 'rgb_topic_relay'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 111 | ("depth/image", LaunchConfiguration('depth_topic_relay')), | Function or method call | Applies LaunchConfiguration to 'depth_topic_relay'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 112 | ("rgb/camera_info", LaunchConfiguration('camera_info_topic')), | Function or method call | Applies LaunchConfiguration to 'camera_info_topic'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 113 | ("rgbd_image", LaunchConfiguration('rgbd_topic_relay'))], | Function or method call | Applies LaunchConfiguration to 'rgbd_topic_relay'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 114 | namespace=LaunchConfiguration('namespace')), | Function or method call | Applies LaunchConfiguration to 'namespace'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 115 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 116 | # Relays Stereo | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 117 | Node( | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | package='image_transport', executable='republish', name='republish_left', condition=IfCondition(PythonExpression(["'", LaunchConfiguration('stereo'), "' == 'true' and ('", La…. Runs in launch_setup. | Node |
| 118 | package='image_transport', executable='republish', name='republish_left', | Statement / continuation | Contributes package='image_transport', executable='republish', name='republish_left', to the surrounding expression, declaration or configuration. | Interpreted in launch_setup; effects depend on adjacent lines. | Enclosing construct |
| 119 | condition=IfCondition(PythonExpression(["'", LaunchConfiguration('stereo'), "' == 'true' and ('", LaunchConfiguration('subscribe_rgbd'), "' != 'true' or '", LaunchConfiguration('rgbd_sync'),"'=='true') and '", LaunchConfiguration('compressed'), "' == 'true'"])), | Function or method call | Applies IfCondition to PythonExpression(["'", LaunchConfiguration('stereo'), "' == 'true' and ('", LaunchConfiguration('subscribe_rgbd'), "' != 'true' or '", LaunchCon…. | Runs when launch_setup reaches the expression. | IfCondition |
| 120 | remappings=[ | Statement / continuation | Contributes remappings=[ to the surrounding expression, declaration or configuration. | Interpreted in launch_setup; effects depend on adjacent lines. | Enclosing construct |
| 121 | (['in/', LaunchConfiguration('rgb_image_transport')], [LaunchConfiguration('left_image_topic'), '/', LaunchConfiguration('rgb_image_transport')]), | Function or method call | Applies LaunchConfiguration to 'rgb_image_transport'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 122 | ('out', LaunchConfiguration('left_image_topic_relay'))], | Function or method call | Applies LaunchConfiguration to 'left_image_topic_relay'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 123 | arguments=[LaunchConfiguration('rgb_image_transport'), 'raw'], | Function or method call | Applies LaunchConfiguration to 'rgb_image_transport'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 124 | namespace=LaunchConfiguration('namespace')), | Function or method call | Applies LaunchConfiguration to 'namespace'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 125 | Node( | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | package='image_transport', executable='republish', name='republish_right', condition=IfCondition(PythonExpression(["'", LaunchConfiguration('stereo'), "' == 'true' and ('", L…. Runs in launch_setup. | Node |
| 126 | package='image_transport', executable='republish', name='republish_right', | Statement / continuation | Contributes package='image_transport', executable='republish', name='republish_right', to the surrounding expression, declaration or configuration. | Interpreted in launch_setup; effects depend on adjacent lines. | Enclosing construct |
| 127 | condition=IfCondition(PythonExpression(["'", LaunchConfiguration('stereo'), "' == 'true' and ('", LaunchConfiguration('subscribe_rgbd'), "' != 'true' or '", LaunchConfiguration('rgbd_sync'),"'=='true') and '", LaunchConfiguration('compressed'), "' == 'true'"])), | Function or method call | Applies IfCondition to PythonExpression(["'", LaunchConfiguration('stereo'), "' == 'true' and ('", LaunchConfiguration('subscribe_rgbd'), "' != 'true' or '", LaunchCon…. | Runs when launch_setup reaches the expression. | IfCondition |
| 128 | remappings=[ | Statement / continuation | Contributes remappings=[ to the surrounding expression, declaration or configuration. | Interpreted in launch_setup; effects depend on adjacent lines. | Enclosing construct |
| 129 | (['in/', LaunchConfiguration('rgb_image_transport')], [LaunchConfiguration('right_image_topic'), '/', LaunchConfiguration('rgb_image_transport')]), | Function or method call | Applies LaunchConfiguration to 'rgb_image_transport'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 130 | ('out', LaunchConfiguration('right_image_topic_relay'))], | Function or method call | Applies LaunchConfiguration to 'right_image_topic_relay'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 131 | arguments=[LaunchConfiguration('rgb_image_transport'), 'raw'], | Function or method call | Applies LaunchConfiguration to 'rgb_image_transport'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 132 | namespace=LaunchConfiguration('namespace')), | Function or method call | Applies LaunchConfiguration to 'namespace'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 133 | Node( | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | package='rtabmap_sync', executable='stereo_sync', name='stereo_sync', output='screen', emulate_tty=True, condition=IfCondition(PythonExpression(["'", LaunchConfiguration('ste…. Runs in launch_setup. | Node |
| 134 | package='rtabmap_sync', executable='stereo_sync', name="stereo_sync", output="screen", | Statement / continuation | Contributes package='rtabmap_sync', executable='stereo_sync', name="stereo_sync", output="screen", to the surrounding expression, declaration or configuration. | Interpreted in launch_setup; effects depend on adjacent lines. | Enclosing construct |
| 135 | emulate_tty=True, | Statement / continuation | Contributes emulate_tty=True, to the surrounding expression, declaration or configuration. | Interpreted in launch_setup; effects depend on adjacent lines. | Enclosing construct |
| 136 | condition=IfCondition(PythonExpression(["'", LaunchConfiguration('stereo'), "' == 'true' and '", LaunchConfiguration('rgbd_sync'), "' == 'true'"])), | Function or method call | Applies IfCondition to PythonExpression(["'", LaunchConfiguration('stereo'), "' == 'true' and '", LaunchConfiguration('rgbd_sync'), "' == 'true'"]). | Runs when launch_setup reaches the expression. | IfCondition |
| 137 | parameters=[{ | Statement / continuation | Contributes parameters=[{ to the surrounding expression, declaration or configuration. | Interpreted in launch_setup; effects depend on adjacent lines. | Enclosing construct |
| 138 | "approx_sync": LaunchConfiguration('approx_rgbd_sync'), | Function or method call | Applies LaunchConfiguration to 'approx_rgbd_sync'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 139 | "approx_sync_max_interval": LaunchConfiguration('approx_sync_max_interval'), | Function or method call | Applies LaunchConfiguration to 'approx_sync_max_interval'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 140 | "topic_queue_size": LaunchConfiguration('topic_queue_size'), | Function or method call | Applies LaunchConfiguration to 'topic_queue_size'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 141 | "sync_queue_size": LaunchConfiguration('sync_queue_size'), | Function or method call | Applies LaunchConfiguration to 'sync_queue_size'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 142 | "qos": LaunchConfiguration('qos_image'), | Function or method call | Applies LaunchConfiguration to 'qos_image'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 143 | "qos_camera_info": LaunchConfiguration('qos_camera_info')}], | Function or method call | Applies LaunchConfiguration to 'qos_camera_info'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 144 | remappings=[ | Statement / continuation | Contributes remappings=[ to the surrounding expression, declaration or configuration. | Interpreted in launch_setup; effects depend on adjacent lines. | Enclosing construct |
| 145 | ("left/image_rect", LaunchConfiguration('left_image_topic_relay')), | Function or method call | Applies LaunchConfiguration to 'left_image_topic_relay'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 146 | ("right/image_rect", LaunchConfiguration('right_image_topic_relay')), | Function or method call | Applies LaunchConfiguration to 'right_image_topic_relay'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 147 | ("left/camera_info", LaunchConfiguration('left_camera_info_topic')), | Function or method call | Applies LaunchConfiguration to 'left_camera_info_topic'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 148 | ("right/camera_info", LaunchConfiguration('right_camera_info_topic')), | Function or method call | Applies LaunchConfiguration to 'right_camera_info_topic'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 149 | ("rgbd_image", LaunchConfiguration('rgbd_topic_relay'))], | Function or method call | Applies LaunchConfiguration to 'rgbd_topic_relay'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 150 | namespace=LaunchConfiguration('namespace')), | Function or method call | Applies LaunchConfiguration to 'namespace'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 151 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 152 | # Relay rgbd_image | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 153 | Node( | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | package='rtabmap_util', executable='rgbd_relay', name='rgbd_relay', output='screen', emulate_tty=True, condition=IfCondition(PythonExpression(["'", LaunchConfiguration('rgbd_…. Runs in launch_setup. | Node |
| 154 | package='rtabmap_util', executable='rgbd_relay', name="rgbd_relay", output="screen", | Statement / continuation | Contributes package='rtabmap_util', executable='rgbd_relay', name="rgbd_relay", output="screen", to the surrounding expression, declaration or configuration. | Interpreted in launch_setup; effects depend on adjacent lines. | Enclosing construct |
| 155 | emulate_tty=True, | Statement / continuation | Contributes emulate_tty=True, to the surrounding expression, declaration or configuration. | Interpreted in launch_setup; effects depend on adjacent lines. | Enclosing construct |
| 156 | condition=IfCondition(PythonExpression(["'", LaunchConfiguration('rgbd_sync'), "' != 'true' and '", LaunchConfiguration('subscribe_rgbd'), "' == 'true' and '", LaunchConfiguration('compressed'), "' != 'true'"])), | Function or method call | Applies IfCondition to PythonExpression(["'", LaunchConfiguration('rgbd_sync'), "' != 'true' and '", LaunchConfiguration('subscribe_rgbd'), "' == 'true' and '", Launch…. | Runs when launch_setup reaches the expression. | IfCondition |
| 157 | parameters=[{ | Statement / continuation | Contributes parameters=[{ to the surrounding expression, declaration or configuration. | Interpreted in launch_setup; effects depend on adjacent lines. | Enclosing construct |
| 158 | "qos": LaunchConfiguration('qos_image')}], | Function or method call | Applies LaunchConfiguration to 'qos_image'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 159 | remappings=[ | Statement / continuation | Contributes remappings=[ to the surrounding expression, declaration or configuration. | Interpreted in launch_setup; effects depend on adjacent lines. | Enclosing construct |
| 160 | ("rgbd_image", LaunchConfiguration('rgbd_topic')), | Function or method call | Applies LaunchConfiguration to 'rgbd_topic'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 161 | ("rgbd_image_relay", LaunchConfiguration('rgbd_topic_relay'))], | Function or method call | Applies LaunchConfiguration to 'rgbd_topic_relay'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 162 | namespace=LaunchConfiguration('namespace')), | Function or method call | Applies LaunchConfiguration to 'namespace'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 163 | Node( | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | package='rtabmap_util', executable='rgbd_relay', name='rgbd_relay_uncompress', output='screen', emulate_tty=True, condition=IfCondition(PythonExpression(["'", LaunchConfigura…. Runs in launch_setup. | Node |
| 164 | package='rtabmap_util', executable='rgbd_relay', name="rgbd_relay_uncompress", output="screen", | Statement / continuation | Contributes package='rtabmap_util', executable='rgbd_relay', name="rgbd_relay_uncompress", output="screen", to the surrounding expression, declaration or configuration. | Interpreted in launch_setup; effects depend on adjacent lines. | Enclosing construct |
| 165 | emulate_tty=True, | Statement / continuation | Contributes emulate_tty=True, to the surrounding expression, declaration or configuration. | Interpreted in launch_setup; effects depend on adjacent lines. | Enclosing construct |
| 166 | condition=IfCondition(PythonExpression(["'", LaunchConfiguration('rgbd_sync'), "' != 'true' and '", LaunchConfiguration('subscribe_rgbd'), "' == 'true' and '", LaunchConfiguration('compressed'), "' == 'true'"])), | Function or method call | Applies IfCondition to PythonExpression(["'", LaunchConfiguration('rgbd_sync'), "' != 'true' and '", LaunchConfiguration('subscribe_rgbd'), "' == 'true' and '", Launch…. | Runs when launch_setup reaches the expression. | IfCondition |
| 167 | parameters=[{ | Statement / continuation | Contributes parameters=[{ to the surrounding expression, declaration or configuration. | Interpreted in launch_setup; effects depend on adjacent lines. | Enclosing construct |
| 168 | "uncompress": True, | Statement / continuation | Contributes "uncompress": True, to the surrounding expression, declaration or configuration. | Interpreted in launch_setup; effects depend on adjacent lines. | Enclosing construct |
| 169 | "qos": LaunchConfiguration('qos_image')}], | Function or method call | Applies LaunchConfiguration to 'qos_image'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 170 | remappings=[ | Statement / continuation | Contributes remappings=[ to the surrounding expression, declaration or configuration. | Interpreted in launch_setup; effects depend on adjacent lines. | Enclosing construct |
| 171 | ("rgbd_image", [LaunchConfiguration('rgbd_topic'), "/compressed"]), | Function or method call | Applies LaunchConfiguration to 'rgbd_topic'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 172 | ("rgbd_image_relay", LaunchConfiguration('rgbd_topic_relay'))], | Function or method call | Applies LaunchConfiguration to 'rgbd_topic_relay'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 173 | namespace=LaunchConfiguration('namespace')), | Function or method call | Applies LaunchConfiguration to 'namespace'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 174 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 175 | # RGB-D odometry | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 176 | Node( | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | package='rtabmap_odom', executable='rgbd_odometry', name='rgbd_odometry', output='screen', emulate_tty=True, condition=IfCondition(PythonExpression(["'", LaunchConfiguration(…. Runs in launch_setup. | Node |
| 177 | package='rtabmap_odom', executable='rgbd_odometry', name="rgbd_odometry", output="screen", | Statement / continuation | Contributes package='rtabmap_odom', executable='rgbd_odometry', name="rgbd_odometry", output="screen", to the surrounding expression, declaration or configuration. | Interpreted in launch_setup; effects depend on adjacent lines. | Enclosing construct |
| 178 | emulate_tty=True, | Statement / continuation | Contributes emulate_tty=True, to the surrounding expression, declaration or configuration. | Interpreted in launch_setup; effects depend on adjacent lines. | Enclosing construct |
| 179 | condition=IfCondition(PythonExpression(["'", LaunchConfiguration('icp_odometry'), "' != 'true' and '", LaunchConfiguration('visual_odometry'), "' == 'true' and '", LaunchConfiguration('stereo'), "' != 'true'"])), | Function or method call | Applies IfCondition to PythonExpression(["'", LaunchConfiguration('icp_odometry'), "' != 'true' and '", LaunchConfiguration('visual_odometry'), "' == 'true' and '", La…. | Runs when launch_setup reaches the expression. | IfCondition |
| 180 | parameters=[{ | Statement / continuation | Contributes parameters=[{ to the surrounding expression, declaration or configuration. | Interpreted in launch_setup; effects depend on adjacent lines. | Enclosing construct |
| 181 | "frame_id": LaunchConfiguration('frame_id'), | Function or method call | Applies LaunchConfiguration to 'frame_id'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 182 | "odom_frame_id": LaunchConfiguration('vo_frame_id'), | Function or method call | Applies LaunchConfiguration to 'vo_frame_id'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 183 | "publish_tf": LaunchConfiguration('publish_tf_odom'), | Function or method call | Applies LaunchConfiguration to 'publish_tf_odom'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 184 | "ground_truth_frame_id": LaunchConfiguration('ground_truth_frame_id').perform(context), | Function or method call | Applies LaunchConfiguration('ground_truth_frame_id').perform to context. | Runs when launch_setup reaches the expression. | LaunchConfiguration('ground_truth_frame_id').perform |
| 185 | "ground_truth_base_frame_id": LaunchConfiguration('ground_truth_base_frame_id').perform(context), | Function or method call | Applies LaunchConfiguration('ground_truth_base_frame_id').perform to context. | Runs when launch_setup reaches the expression. | LaunchConfiguration('ground_truth_base_frame_id').perform |
| 186 | "wait_for_transform": LaunchConfiguration('wait_for_transform'), | Function or method call | Applies LaunchConfiguration to 'wait_for_transform'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 187 | "wait_imu_to_init": LaunchConfiguration('wait_imu_to_init'), | Function or method call | Applies LaunchConfiguration to 'wait_imu_to_init'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 188 | "always_check_imu_tf": LaunchConfiguration('always_check_imu_tf'), | Function or method call | Applies LaunchConfiguration to 'always_check_imu_tf'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 189 | "approx_sync": LaunchConfiguration('approx_sync'), | Function or method call | Applies LaunchConfiguration to 'approx_sync'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 190 | "approx_sync_max_interval": LaunchConfiguration('approx_sync_max_interval'), | Function or method call | Applies LaunchConfiguration to 'approx_sync_max_interval'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 191 | "config_path": LaunchConfiguration('cfg').perform(context), | Function or method call | Applies LaunchConfiguration('cfg').perform to context. | Runs when launch_setup reaches the expression. | LaunchConfiguration('cfg').perform |
| 192 | "topic_queue_size": LaunchConfiguration('topic_queue_size'), | Function or method call | Applies LaunchConfiguration to 'topic_queue_size'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 193 | "sync_queue_size": LaunchConfiguration('sync_queue_size'), | Function or method call | Applies LaunchConfiguration to 'sync_queue_size'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 194 | "qos": LaunchConfiguration('qos_image'), | Function or method call | Applies LaunchConfiguration to 'qos_image'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 195 | "qos_camera_info": LaunchConfiguration('qos_camera_info'), | Function or method call | Applies LaunchConfiguration to 'qos_camera_info'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 196 | "qos_imu": LaunchConfiguration('qos_imu'), | Function or method call | Applies LaunchConfiguration to 'qos_imu'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 197 | "subscribe_rgbd": LaunchConfiguration('subscribe_rgbd'), | Function or method call | Applies LaunchConfiguration to 'subscribe_rgbd'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 198 | "guess_frame_id": LaunchConfiguration('odom_guess_frame_id').perform(context), | Function or method call | Applies LaunchConfiguration('odom_guess_frame_id').perform to context. | Runs when launch_setup reaches the expression. | LaunchConfiguration('odom_guess_frame_id').perform |
| 199 | "guess_min_translation": LaunchConfiguration('odom_guess_min_translation'), | Function or method call | Applies LaunchConfiguration to 'odom_guess_min_translation'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 200 | "guess_min_rotation": LaunchConfiguration('odom_guess_min_rotation'), | Function or method call | Applies LaunchConfiguration to 'odom_guess_min_rotation'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 201 | "always_process_most_recent_frame": LaunchConfiguration('odom_always_process_most_recent_frame')}], | Function or method call | Applies LaunchConfiguration to 'odom_always_process_most_recent_frame'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 202 | remappings=[ | Statement / continuation | Contributes remappings=[ to the surrounding expression, declaration or configuration. | Interpreted in launch_setup; effects depend on adjacent lines. | Enclosing construct |
| 203 | ("rgb/image", LaunchConfiguration('rgb_topic_relay')), | Function or method call | Applies LaunchConfiguration to 'rgb_topic_relay'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 204 | ("depth/image", LaunchConfiguration('depth_topic_relay')), | Function or method call | Applies LaunchConfiguration to 'depth_topic_relay'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 205 | ("rgb/camera_info", LaunchConfiguration('camera_info_topic')), | Function or method call | Applies LaunchConfiguration to 'camera_info_topic'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 206 | ("rgbd_image", LaunchConfiguration('rgbd_topic_relay')), | Function or method call | Applies LaunchConfiguration to 'rgbd_topic_relay'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 207 | ("odom", LaunchConfiguration('odom_topic')), | Function or method call | Applies LaunchConfiguration to 'odom_topic'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 208 | ("imu", LaunchConfiguration('imu_topic'))], | Function or method call | Applies LaunchConfiguration to 'imu_topic'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 209 | arguments=[LaunchConfiguration("args"), LaunchConfiguration("odom_args"), "--ros-args", "--log-level", [LaunchConfiguration('namespace'), '.rgbd_odometry:=', LaunchConfiguration('odom_log_level')], "--log-level", ['rgbd_odometry:=', LaunchConfiguration('odom_log_level')]], | Function or method call | Applies LaunchConfiguration to 'args'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 210 | prefix=LaunchConfiguration('launch_prefix'), | Function or method call | Applies LaunchConfiguration to 'launch_prefix'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 211 | namespace=LaunchConfiguration('namespace')), | Function or method call | Applies LaunchConfiguration to 'namespace'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 212 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 213 | # Stereo odometry | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 214 | Node( | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | package='rtabmap_odom', executable='stereo_odometry', name='stereo_odometry', output='screen', emulate_tty=True, condition=IfCondition(PythonExpression(["'", LaunchConfigurat…. Runs in launch_setup. | Node |
| 215 | package='rtabmap_odom', executable='stereo_odometry', name="stereo_odometry", output="screen", | Statement / continuation | Contributes package='rtabmap_odom', executable='stereo_odometry', name="stereo_odometry", output="screen", to the surrounding expression, declaration or configuration. | Interpreted in launch_setup; effects depend on adjacent lines. | Enclosing construct |
| 216 | emulate_tty=True, | Statement / continuation | Contributes emulate_tty=True, to the surrounding expression, declaration or configuration. | Interpreted in launch_setup; effects depend on adjacent lines. | Enclosing construct |
| 217 | condition=IfCondition(PythonExpression(["'", LaunchConfiguration('icp_odometry'), "' != 'true' and '", LaunchConfiguration('visual_odometry'), "' == 'true' and '", LaunchConfiguration('stereo'), "' == 'true'"])), | Function or method call | Applies IfCondition to PythonExpression(["'", LaunchConfiguration('icp_odometry'), "' != 'true' and '", LaunchConfiguration('visual_odometry'), "' == 'true' and '", La…. | Runs when launch_setup reaches the expression. | IfCondition |
| 218 | parameters=[{ | Statement / continuation | Contributes parameters=[{ to the surrounding expression, declaration or configuration. | Interpreted in launch_setup; effects depend on adjacent lines. | Enclosing construct |
| 219 | "frame_id": LaunchConfiguration('frame_id'), | Function or method call | Applies LaunchConfiguration to 'frame_id'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 220 | "odom_frame_id": LaunchConfiguration('vo_frame_id'), | Function or method call | Applies LaunchConfiguration to 'vo_frame_id'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 221 | "publish_tf": LaunchConfiguration('publish_tf_odom'), | Function or method call | Applies LaunchConfiguration to 'publish_tf_odom'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 222 | "ground_truth_frame_id": LaunchConfiguration('ground_truth_frame_id').perform(context), | Function or method call | Applies LaunchConfiguration('ground_truth_frame_id').perform to context. | Runs when launch_setup reaches the expression. | LaunchConfiguration('ground_truth_frame_id').perform |
| 223 | "ground_truth_base_frame_id": LaunchConfiguration('ground_truth_base_frame_id').perform(context), | Function or method call | Applies LaunchConfiguration('ground_truth_base_frame_id').perform to context. | Runs when launch_setup reaches the expression. | LaunchConfiguration('ground_truth_base_frame_id').perform |
| 224 | "wait_for_transform": LaunchConfiguration('wait_for_transform'), | Function or method call | Applies LaunchConfiguration to 'wait_for_transform'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 225 | "wait_imu_to_init": LaunchConfiguration('wait_imu_to_init'), | Function or method call | Applies LaunchConfiguration to 'wait_imu_to_init'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 226 | "always_check_imu_tf": LaunchConfiguration('always_check_imu_tf'), | Function or method call | Applies LaunchConfiguration to 'always_check_imu_tf'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 227 | "approx_sync": LaunchConfiguration('approx_sync'), | Function or method call | Applies LaunchConfiguration to 'approx_sync'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 228 | "approx_sync_max_interval": LaunchConfiguration('approx_sync_max_interval'), | Function or method call | Applies LaunchConfiguration to 'approx_sync_max_interval'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 229 | "config_path": LaunchConfiguration('cfg').perform(context), | Function or method call | Applies LaunchConfiguration('cfg').perform to context. | Runs when launch_setup reaches the expression. | LaunchConfiguration('cfg').perform |
| 230 | "topic_queue_size": LaunchConfiguration('topic_queue_size'), | Function or method call | Applies LaunchConfiguration to 'topic_queue_size'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 231 | "sync_queue_size": LaunchConfiguration('sync_queue_size'), | Function or method call | Applies LaunchConfiguration to 'sync_queue_size'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 232 | "qos": LaunchConfiguration('qos_image'), | Function or method call | Applies LaunchConfiguration to 'qos_image'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 233 | "qos_camera_info": LaunchConfiguration('qos_camera_info'), | Function or method call | Applies LaunchConfiguration to 'qos_camera_info'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 234 | "qos_imu": LaunchConfiguration('qos_imu'), | Function or method call | Applies LaunchConfiguration to 'qos_imu'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 235 | "subscribe_rgbd": LaunchConfiguration('subscribe_rgbd'), | Function or method call | Applies LaunchConfiguration to 'subscribe_rgbd'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 236 | "guess_frame_id": LaunchConfiguration('odom_guess_frame_id').perform(context), | Function or method call | Applies LaunchConfiguration('odom_guess_frame_id').perform to context. | Runs when launch_setup reaches the expression. | LaunchConfiguration('odom_guess_frame_id').perform |
| 237 | "guess_min_translation": LaunchConfiguration('odom_guess_min_translation'), | Function or method call | Applies LaunchConfiguration to 'odom_guess_min_translation'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 238 | "guess_min_rotation": LaunchConfiguration('odom_guess_min_rotation'), | Function or method call | Applies LaunchConfiguration to 'odom_guess_min_rotation'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 239 | "always_process_most_recent_frame": LaunchConfiguration('odom_always_process_most_recent_frame')}], | Function or method call | Applies LaunchConfiguration to 'odom_always_process_most_recent_frame'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 240 | remappings=[ | Statement / continuation | Contributes remappings=[ to the surrounding expression, declaration or configuration. | Interpreted in launch_setup; effects depend on adjacent lines. | Enclosing construct |
| 241 | ("left/image_rect", LaunchConfiguration('left_image_topic_relay')), | Function or method call | Applies LaunchConfiguration to 'left_image_topic_relay'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 242 | ("right/image_rect", LaunchConfiguration('right_image_topic_relay')), | Function or method call | Applies LaunchConfiguration to 'right_image_topic_relay'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 243 | ("left/camera_info", LaunchConfiguration('left_camera_info_topic')), | Function or method call | Applies LaunchConfiguration to 'left_camera_info_topic'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 244 | ("right/camera_info", LaunchConfiguration('right_camera_info_topic')), | Function or method call | Applies LaunchConfiguration to 'right_camera_info_topic'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 245 | ("rgbd_image", LaunchConfiguration('rgbd_topic_relay')), | Function or method call | Applies LaunchConfiguration to 'rgbd_topic_relay'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 246 | ("odom", LaunchConfiguration('odom_topic')), | Function or method call | Applies LaunchConfiguration to 'odom_topic'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 247 | ("imu", LaunchConfiguration('imu_topic'))], | Function or method call | Applies LaunchConfiguration to 'imu_topic'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 248 | arguments=[LaunchConfiguration("args"), LaunchConfiguration("odom_args"), "--ros-args", "--log-level", [LaunchConfiguration('namespace'), '.stereo_odometry:=', LaunchConfiguration('odom_log_level')], "--log-level", ['stereo_odometry:=', LaunchConfiguration('odom_log_level')]], | Function or method call | Applies LaunchConfiguration to 'args'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 249 | prefix=LaunchConfiguration('launch_prefix'), | Function or method call | Applies LaunchConfiguration to 'launch_prefix'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 250 | namespace=LaunchConfiguration('namespace')), | Function or method call | Applies LaunchConfiguration to 'namespace'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 251 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 252 | # ICP odometry | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 253 | Node( | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | package='rtabmap_odom', executable='icp_odometry', name='icp_odometry', output='screen', emulate_tty=True, condition=IfCondition(LaunchConfiguration('icp_odometry')), paramet…. Runs in launch_setup. | Node |
| 254 | package='rtabmap_odom', executable='icp_odometry', name="icp_odometry", output="screen", | Statement / continuation | Contributes package='rtabmap_odom', executable='icp_odometry', name="icp_odometry", output="screen", to the surrounding expression, declaration or configuration. | Interpreted in launch_setup; effects depend on adjacent lines. | Enclosing construct |
| 255 | emulate_tty=True, | Statement / continuation | Contributes emulate_tty=True, to the surrounding expression, declaration or configuration. | Interpreted in launch_setup; effects depend on adjacent lines. | Enclosing construct |
| 256 | condition=IfCondition(LaunchConfiguration('icp_odometry')), | Function or method call | Applies IfCondition to LaunchConfiguration('icp_odometry'). | Runs when launch_setup reaches the expression. | IfCondition |
| 257 | parameters=[{ | Statement / continuation | Contributes parameters=[{ to the surrounding expression, declaration or configuration. | Interpreted in launch_setup; effects depend on adjacent lines. | Enclosing construct |
| 258 | "frame_id": LaunchConfiguration('frame_id'), | Function or method call | Applies LaunchConfiguration to 'frame_id'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 259 | "odom_frame_id": LaunchConfiguration('vo_frame_id'), | Function or method call | Applies LaunchConfiguration to 'vo_frame_id'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 260 | "publish_tf": LaunchConfiguration('publish_tf_odom'), | Function or method call | Applies LaunchConfiguration to 'publish_tf_odom'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 261 | "ground_truth_frame_id": LaunchConfiguration('ground_truth_frame_id').perform(context), | Function or method call | Applies LaunchConfiguration('ground_truth_frame_id').perform to context. | Runs when launch_setup reaches the expression. | LaunchConfiguration('ground_truth_frame_id').perform |
| 262 | "ground_truth_base_frame_id": LaunchConfiguration('ground_truth_base_frame_id').perform(context), | Function or method call | Applies LaunchConfiguration('ground_truth_base_frame_id').perform to context. | Runs when launch_setup reaches the expression. | LaunchConfiguration('ground_truth_base_frame_id').perform |
| 263 | "wait_for_transform": LaunchConfiguration('wait_for_transform'), | Function or method call | Applies LaunchConfiguration to 'wait_for_transform'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 264 | "wait_imu_to_init": LaunchConfiguration('wait_imu_to_init'), | Function or method call | Applies LaunchConfiguration to 'wait_imu_to_init'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 265 | "always_check_imu_tf": LaunchConfiguration('always_check_imu_tf'), | Function or method call | Applies LaunchConfiguration to 'always_check_imu_tf'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 266 | "approx_sync": LaunchConfiguration('approx_sync'), | Function or method call | Applies LaunchConfiguration to 'approx_sync'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 267 | "config_path": LaunchConfiguration('cfg').perform(context), | Function or method call | Applies LaunchConfiguration('cfg').perform to context. | Runs when launch_setup reaches the expression. | LaunchConfiguration('cfg').perform |
| 268 | "topic_queue_size": LaunchConfiguration('topic_queue_size'), | Function or method call | Applies LaunchConfiguration to 'topic_queue_size'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 269 | "sync_queue_size": LaunchConfiguration('sync_queue_size'), | Function or method call | Applies LaunchConfiguration to 'sync_queue_size'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 270 | "qos": LaunchConfiguration('qos_image'), | Function or method call | Applies LaunchConfiguration to 'qos_image'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 271 | "qos_imu": LaunchConfiguration('qos_imu'), | Function or method call | Applies LaunchConfiguration to 'qos_imu'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 272 | "guess_frame_id": LaunchConfiguration('odom_guess_frame_id').perform(context), | Function or method call | Applies LaunchConfiguration('odom_guess_frame_id').perform to context. | Runs when launch_setup reaches the expression. | LaunchConfiguration('odom_guess_frame_id').perform |
| 273 | "guess_min_translation": LaunchConfiguration('odom_guess_min_translation'), | Function or method call | Applies LaunchConfiguration to 'odom_guess_min_translation'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 274 | "guess_min_rotation": LaunchConfiguration('odom_guess_min_rotation'), | Function or method call | Applies LaunchConfiguration to 'odom_guess_min_rotation'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 275 | "always_process_most_recent_frame": LaunchConfiguration('odom_always_process_most_recent_frame')}], | Function or method call | Applies LaunchConfiguration to 'odom_always_process_most_recent_frame'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 276 | remappings=[ | Statement / continuation | Contributes remappings=[ to the surrounding expression, declaration or configuration. | Interpreted in launch_setup; effects depend on adjacent lines. | Enclosing construct |
| 277 | ("scan", LaunchConfiguration('scan_topic')), | Function or method call | Applies LaunchConfiguration to 'scan_topic'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 278 | ("scan_cloud", LaunchConfiguration('scan_cloud_topic')), | Function or method call | Applies LaunchConfiguration to 'scan_cloud_topic'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 279 | ("odom", LaunchConfiguration('odom_topic')), | Function or method call | Applies LaunchConfiguration to 'odom_topic'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 280 | ("imu", LaunchConfiguration('imu_topic'))], | Function or method call | Applies LaunchConfiguration to 'imu_topic'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 281 | arguments=[LaunchConfiguration("args"), LaunchConfiguration("odom_args"), "--ros-args", "--log-level", [LaunchConfiguration('namespace'), '.icp_odometry:=', LaunchConfiguration('odom_log_level')], "--log-level", ['icp_odometry:=', LaunchConfiguration('odom_log_level')]], | Function or method call | Applies LaunchConfiguration to 'args'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 282 | prefix=LaunchConfiguration('launch_prefix'), | Function or method call | Applies LaunchConfiguration to 'launch_prefix'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 283 | namespace=LaunchConfiguration('namespace')), | Function or method call | Applies LaunchConfiguration to 'namespace'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 284 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 285 | Node( | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | package='rtabmap_slam', executable='rtabmap', name='rtabmap', output='screen', emulate_tty=True, parameters=[{'subscribe_depth': LaunchConfiguration('depth'), 'subscribe_rgbd…. Runs in launch_setup. | Node |
| 286 | package='rtabmap_slam', executable='rtabmap', name="rtabmap", output="screen", | Statement / continuation | Contributes package='rtabmap_slam', executable='rtabmap', name="rtabmap", output="screen", to the surrounding expression, declaration or configuration. | Interpreted in launch_setup; effects depend on adjacent lines. | Enclosing construct |
| 287 | emulate_tty=True, | Statement / continuation | Contributes emulate_tty=True, to the surrounding expression, declaration or configuration. | Interpreted in launch_setup; effects depend on adjacent lines. | Enclosing construct |
| 288 | parameters=[{ | Statement / continuation | Contributes parameters=[{ to the surrounding expression, declaration or configuration. | Interpreted in launch_setup; effects depend on adjacent lines. | Enclosing construct |
| 289 | "subscribe_depth": LaunchConfiguration('depth'), | Function or method call | Applies LaunchConfiguration to 'depth'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 290 | "subscribe_rgbd": LaunchConfiguration('subscribe_rgbd'), | Function or method call | Applies LaunchConfiguration to 'subscribe_rgbd'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 291 | "subscribe_rgb": LaunchConfiguration('subscribe_rgb'), | Function or method call | Applies LaunchConfiguration to 'subscribe_rgb'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 292 | "subscribe_stereo": LaunchConfiguration('stereo'), | Function or method call | Applies LaunchConfiguration to 'stereo'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 293 | "subscribe_scan": LaunchConfiguration('subscribe_scan'), | Function or method call | Applies LaunchConfiguration to 'subscribe_scan'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 294 | "subscribe_scan_cloud": LaunchConfiguration('subscribe_scan_cloud'), | Function or method call | Applies LaunchConfiguration to 'subscribe_scan_cloud'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 295 | "subscribe_user_data": LaunchConfiguration('subscribe_user_data'), | Function or method call | Applies LaunchConfiguration to 'subscribe_user_data'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 296 | "subscribe_odom_info": ConditionalBool(True, False, IfCondition(PythonExpression(["'", LaunchConfiguration('icp_odometry'), "' == 'true' or '", LaunchConfiguration('visual_odometry'), "' == 'true'"]))._predicate_func(context)).perform(context), | Function or method call | Applies ConditionalBool(True, False, IfCondition(PythonExpression(["'", LaunchConfiguration('icp_odometry'), "' == 'true' or '", LaunchConfiguration('visual_odometry'), "' == 'true'"]))._predicate_func(context)).perform to context. | Runs when launch_setup reaches the expression. | ConditionalBool(True, False, IfCondition(PythonExpression(["'", LaunchConfiguration('icp_odometry'), "' == 'true' or '", LaunchConfiguration('visual_odometry'), "' == 'true'"]))._predicate_func(context)).perform |
| 297 | "frame_id": LaunchConfiguration('frame_id'), | Function or method call | Applies LaunchConfiguration to 'frame_id'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 298 | "map_frame_id": LaunchConfiguration('map_frame_id'), | Function or method call | Applies LaunchConfiguration to 'map_frame_id'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 299 | "odom_frame_id": LaunchConfiguration('odom_frame_id').perform(context), | Function or method call | Applies LaunchConfiguration('odom_frame_id').perform to context. | Runs when launch_setup reaches the expression. | LaunchConfiguration('odom_frame_id').perform |
| 300 | "publish_tf": LaunchConfiguration('publish_tf_map'), | Function or method call | Applies LaunchConfiguration to 'publish_tf_map'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 301 | "initial_pose": LaunchConfiguration('initial_pose'), | Function or method call | Applies LaunchConfiguration to 'initial_pose'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 302 | "use_action_for_goal": LaunchConfiguration('use_action_for_goal'), | Function or method call | Applies LaunchConfiguration to 'use_action_for_goal'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 303 | "ground_truth_frame_id": LaunchConfiguration('ground_truth_frame_id').perform(context), | Function or method call | Applies LaunchConfiguration('ground_truth_frame_id').perform to context. | Runs when launch_setup reaches the expression. | LaunchConfiguration('ground_truth_frame_id').perform |
| 304 | "ground_truth_base_frame_id": LaunchConfiguration('ground_truth_base_frame_id').perform(context), | Function or method call | Applies LaunchConfiguration('ground_truth_base_frame_id').perform to context. | Runs when launch_setup reaches the expression. | LaunchConfiguration('ground_truth_base_frame_id').perform |
| 305 | "odom_tf_angular_variance": LaunchConfiguration('odom_tf_angular_variance'), | Function or method call | Applies LaunchConfiguration to 'odom_tf_angular_variance'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 306 | "odom_tf_linear_variance": LaunchConfiguration('odom_tf_linear_variance'), | Function or method call | Applies LaunchConfiguration to 'odom_tf_linear_variance'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 307 | "odom_sensor_sync": LaunchConfiguration('odom_sensor_sync'), | Function or method call | Applies LaunchConfiguration to 'odom_sensor_sync'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 308 | "wait_for_transform": LaunchConfiguration('wait_for_transform'), | Function or method call | Applies LaunchConfiguration to 'wait_for_transform'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 309 | "database_path": LaunchConfiguration('database_path'), | Function or method call | Applies LaunchConfiguration to 'database_path'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 310 | "approx_sync": LaunchConfiguration('approx_sync'), | Function or method call | Applies LaunchConfiguration to 'approx_sync'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 311 | "config_path": LaunchConfiguration('cfg').perform(context), | Function or method call | Applies LaunchConfiguration('cfg').perform to context. | Runs when launch_setup reaches the expression. | LaunchConfiguration('cfg').perform |
| 312 | "topic_queue_size": LaunchConfiguration('topic_queue_size'), | Function or method call | Applies LaunchConfiguration to 'topic_queue_size'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 313 | "sync_queue_size": LaunchConfiguration('sync_queue_size'), | Function or method call | Applies LaunchConfiguration to 'sync_queue_size'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 314 | "qos_image": LaunchConfiguration('qos_image'), | Function or method call | Applies LaunchConfiguration to 'qos_image'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 315 | "qos_scan": LaunchConfiguration('qos_scan'), | Function or method call | Applies LaunchConfiguration to 'qos_scan'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 316 | "qos_odom": LaunchConfiguration('qos_odom'), | Function or method call | Applies LaunchConfiguration to 'qos_odom'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 317 | "qos_camera_info": LaunchConfiguration('qos_camera_info'), | Function or method call | Applies LaunchConfiguration to 'qos_camera_info'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 318 | "qos_imu": LaunchConfiguration('qos_imu'), | Function or method call | Applies LaunchConfiguration to 'qos_imu'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 319 | "qos_gps": LaunchConfiguration('qos_gps'), | Function or method call | Applies LaunchConfiguration to 'qos_gps'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 320 | "qos_env_sensor": LaunchConfiguration('qos_env_sensor'), | Function or method call | Applies LaunchConfiguration to 'qos_env_sensor'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 321 | "qos_user_data": LaunchConfiguration('qos_user_data'), | Function or method call | Applies LaunchConfiguration to 'qos_user_data'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 322 | "scan_normal_k": LaunchConfiguration('scan_normal_k'), | Function or method call | Applies LaunchConfiguration to 'scan_normal_k'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 323 | "landmark_linear_variance": LaunchConfiguration('tag_linear_variance'), | Function or method call | Applies LaunchConfiguration to 'tag_linear_variance'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 324 | "landmark_angular_variance": LaunchConfiguration('tag_angular_variance'), | Function or method call | Applies LaunchConfiguration to 'tag_angular_variance'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 325 | "Mem/IncrementalMemory": ConditionalText("true", "false", IfCondition(PythonExpression(["'", LaunchConfiguration('localization'), "' != 'true'"]))._predicate_func(context)).perform(context), | Function or method call | Applies ConditionalText('true', 'false', IfCondition(PythonExpression(["'", LaunchConfiguration('localization'), "' != 'true'"]))._predicate_func(context)).perform to context. | Runs when launch_setup reaches the expression. | ConditionalText('true', 'false', IfCondition(PythonExpression(["'", LaunchConfiguration('localization'), "' != 'true'"]))._predicate_func(context)).perform |
| 326 | "Mem/InitWMWithAllNodes": ConditionalText("true", "false", IfCondition(PythonExpression(["'", LaunchConfiguration('localization'), "' == 'true'"]))._predicate_func(context)).perform(context) | Function or method call | Applies ConditionalText('true', 'false', IfCondition(PythonExpression(["'", LaunchConfiguration('localization'), "' == 'true'"]))._predicate_func(context)).perform to context. | Runs when launch_setup reaches the expression. | ConditionalText('true', 'false', IfCondition(PythonExpression(["'", LaunchConfiguration('localization'), "' == 'true'"]))._predicate_func(context)).perform |
| 327 | }], | Statement / continuation | Contributes }], to the surrounding expression, declaration or configuration. | Interpreted in launch_setup; effects depend on adjacent lines. | Enclosing construct |
| 328 | remappings=[ | Statement / continuation | Contributes remappings=[ to the surrounding expression, declaration or configuration. | Interpreted in launch_setup; effects depend on adjacent lines. | Enclosing construct |
| 329 | ("map", LaunchConfiguration('map_topic')), | Function or method call | Applies LaunchConfiguration to 'map_topic'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 330 | ("rgb/image", LaunchConfiguration('rgb_topic_relay')), | Function or method call | Applies LaunchConfiguration to 'rgb_topic_relay'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 331 | ("depth/image", LaunchConfiguration('depth_topic_relay')), | Function or method call | Applies LaunchConfiguration to 'depth_topic_relay'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 332 | ("rgb/camera_info", LaunchConfiguration('camera_info_topic')), | Function or method call | Applies LaunchConfiguration to 'camera_info_topic'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 333 | ("rgbd_image", LaunchConfiguration('rgbd_topic_relay')), | Function or method call | Applies LaunchConfiguration to 'rgbd_topic_relay'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 334 | ("left/image_rect", LaunchConfiguration('left_image_topic_relay')), | Function or method call | Applies LaunchConfiguration to 'left_image_topic_relay'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 335 | ("right/image_rect", LaunchConfiguration('right_image_topic_relay')), | Function or method call | Applies LaunchConfiguration to 'right_image_topic_relay'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 336 | ("left/camera_info", LaunchConfiguration('left_camera_info_topic')), | Function or method call | Applies LaunchConfiguration to 'left_camera_info_topic'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 337 | ("right/camera_info", LaunchConfiguration('right_camera_info_topic')), | Function or method call | Applies LaunchConfiguration to 'right_camera_info_topic'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 338 | ("scan", LaunchConfiguration('scan_topic')), | Function or method call | Applies LaunchConfiguration to 'scan_topic'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 339 | ("scan_cloud", LaunchConfiguration('scan_cloud_topic')), | Function or method call | Applies LaunchConfiguration to 'scan_cloud_topic'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 340 | ("user_data", LaunchConfiguration('user_data_topic')), | Function or method call | Applies LaunchConfiguration to 'user_data_topic'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 341 | ("user_data_async", LaunchConfiguration('user_data_async_topic')), | Function or method call | Applies LaunchConfiguration to 'user_data_async_topic'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 342 | ("gps/fix", LaunchConfiguration('gps_topic')), | Function or method call | Applies LaunchConfiguration to 'gps_topic'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 343 | ("tag_detections", LaunchConfiguration('tag_topic')), | Function or method call | Applies LaunchConfiguration to 'tag_topic'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 344 | ("fiducial_transforms", LaunchConfiguration('fiducial_topic')), | Function or method call | Applies LaunchConfiguration to 'fiducial_topic'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 345 | ("env_sensor", LaunchConfiguration('env_sensor_topic')), | Function or method call | Applies LaunchConfiguration to 'env_sensor_topic'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 346 | ("odom", LaunchConfiguration('odom_topic')), | Function or method call | Applies LaunchConfiguration to 'odom_topic'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 347 | ("imu", LaunchConfiguration('imu_topic')), | Function or method call | Applies LaunchConfiguration to 'imu_topic'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 348 | ("goal_out", LaunchConfiguration('output_goal_topic'))], | Function or method call | Applies LaunchConfiguration to 'output_goal_topic'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 349 | arguments=[LaunchConfiguration("args"), "--ros-args", "--log-level", [LaunchConfiguration('namespace'), '.rtabmap:=', LaunchConfiguration('log_level')], "--log-level", ['rtabmap:=', LaunchConfiguration('log_level')]], | Function or method call | Applies LaunchConfiguration to 'args'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 350 | prefix=LaunchConfiguration('launch_prefix'), | Function or method call | Applies LaunchConfiguration to 'launch_prefix'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 351 | namespace=LaunchConfiguration('namespace')), | Function or method call | Applies LaunchConfiguration to 'namespace'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 352 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 353 | Node( | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | package='rtabmap_viz', executable='rtabmap_viz', name='rtabmap_viz', output='screen', emulate_tty=True, parameters=[{'subscribe_depth': LaunchConfiguration('depth'), 'subscri…. Runs in launch_setup. | Node |
| 354 | package='rtabmap_viz', executable='rtabmap_viz', name="rtabmap_viz", output='screen', | Statement / continuation | Contributes package='rtabmap_viz', executable='rtabmap_viz', name="rtabmap_viz", output='screen', to the surrounding expression, declaration or configuration. | Interpreted in launch_setup; effects depend on adjacent lines. | Enclosing construct |
| 355 | emulate_tty=True, | Statement / continuation | Contributes emulate_tty=True, to the surrounding expression, declaration or configuration. | Interpreted in launch_setup; effects depend on adjacent lines. | Enclosing construct |
| 356 | parameters=[{ | Statement / continuation | Contributes parameters=[{ to the surrounding expression, declaration or configuration. | Interpreted in launch_setup; effects depend on adjacent lines. | Enclosing construct |
| 357 | "subscribe_depth": LaunchConfiguration('depth'), | Function or method call | Applies LaunchConfiguration to 'depth'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 358 | "subscribe_rgbd": LaunchConfiguration('subscribe_rgbd'), | Function or method call | Applies LaunchConfiguration to 'subscribe_rgbd'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 359 | "subscribe_rgb": LaunchConfiguration('subscribe_rgb'), | Function or method call | Applies LaunchConfiguration to 'subscribe_rgb'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 360 | "subscribe_stereo": LaunchConfiguration('stereo'), | Function or method call | Applies LaunchConfiguration to 'stereo'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 361 | "subscribe_scan": LaunchConfiguration('subscribe_scan'), | Function or method call | Applies LaunchConfiguration to 'subscribe_scan'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 362 | "subscribe_scan_cloud": LaunchConfiguration('subscribe_scan_cloud'), | Function or method call | Applies LaunchConfiguration to 'subscribe_scan_cloud'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 363 | "subscribe_user_data": LaunchConfiguration('subscribe_user_data'), | Function or method call | Applies LaunchConfiguration to 'subscribe_user_data'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 364 | "subscribe_odom_info": ConditionalBool(True, False, IfCondition(PythonExpression(["'", LaunchConfiguration('icp_odometry'), "' == 'true' or '", LaunchConfiguration('visual_odometry'), "' == 'true'"]))._predicate_func(context)).perform(context), | Function or method call | Applies ConditionalBool(True, False, IfCondition(PythonExpression(["'", LaunchConfiguration('icp_odometry'), "' == 'true' or '", LaunchConfiguration('visual_odometry'), "' == 'true'"]))._predicate_func(context)).perform to context. | Runs when launch_setup reaches the expression. | ConditionalBool(True, False, IfCondition(PythonExpression(["'", LaunchConfiguration('icp_odometry'), "' == 'true' or '", LaunchConfiguration('visual_odometry'), "' == 'true'"]))._predicate_func(context)).perform |
| 365 | "frame_id": LaunchConfiguration('frame_id'), | Function or method call | Applies LaunchConfiguration to 'frame_id'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 366 | "odom_frame_id": LaunchConfiguration('odom_frame_id').perform(context), | Function or method call | Applies LaunchConfiguration('odom_frame_id').perform to context. | Runs when launch_setup reaches the expression. | LaunchConfiguration('odom_frame_id').perform |
| 367 | "wait_for_transform": LaunchConfiguration('wait_for_transform'), | Function or method call | Applies LaunchConfiguration to 'wait_for_transform'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 368 | "approx_sync": LaunchConfiguration('approx_sync'), | Function or method call | Applies LaunchConfiguration to 'approx_sync'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 369 | "topic_queue_size": LaunchConfiguration('topic_queue_size'), | Function or method call | Applies LaunchConfiguration to 'topic_queue_size'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 370 | "sync_queue_size": LaunchConfiguration('sync_queue_size'), | Function or method call | Applies LaunchConfiguration to 'sync_queue_size'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 371 | "qos_image": LaunchConfiguration('qos_image'), | Function or method call | Applies LaunchConfiguration to 'qos_image'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 372 | "qos_scan": LaunchConfiguration('qos_scan'), | Function or method call | Applies LaunchConfiguration to 'qos_scan'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 373 | "qos_odom": LaunchConfiguration('qos_odom'), | Function or method call | Applies LaunchConfiguration to 'qos_odom'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 374 | "qos_camera_info": LaunchConfiguration('qos_camera_info'), | Function or method call | Applies LaunchConfiguration to 'qos_camera_info'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 375 | "qos_user_data": LaunchConfiguration('qos_user_data'), | Function or method call | Applies LaunchConfiguration to 'qos_user_data'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 376 | "odometry_node_name": rtabmap_viz_odometry_node_name | Statement / continuation | Contributes "odometry_node_name": rtabmap_viz_odometry_node_name to the surrounding expression, declaration or configuration. | Interpreted in launch_setup; effects depend on adjacent lines. | Enclosing construct |
| 377 | }], | Statement / continuation | Contributes }], to the surrounding expression, declaration or configuration. | Interpreted in launch_setup; effects depend on adjacent lines. | Enclosing construct |
| 378 | remappings=[ | Statement / continuation | Contributes remappings=[ to the surrounding expression, declaration or configuration. | Interpreted in launch_setup; effects depend on adjacent lines. | Enclosing construct |
| 379 | ("rgb/image", LaunchConfiguration('rgb_topic_relay')), | Function or method call | Applies LaunchConfiguration to 'rgb_topic_relay'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 380 | ("depth/image", LaunchConfiguration('depth_topic_relay')), | Function or method call | Applies LaunchConfiguration to 'depth_topic_relay'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 381 | ("rgb/camera_info", LaunchConfiguration('camera_info_topic')), | Function or method call | Applies LaunchConfiguration to 'camera_info_topic'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 382 | ("rgbd_image", LaunchConfiguration('rgbd_topic_relay')), | Function or method call | Applies LaunchConfiguration to 'rgbd_topic_relay'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 383 | ("left/image_rect", LaunchConfiguration('left_image_topic_relay')), | Function or method call | Applies LaunchConfiguration to 'left_image_topic_relay'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 384 | ("right/image_rect", LaunchConfiguration('right_image_topic_relay')), | Function or method call | Applies LaunchConfiguration to 'right_image_topic_relay'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 385 | ("left/camera_info", LaunchConfiguration('left_camera_info_topic')), | Function or method call | Applies LaunchConfiguration to 'left_camera_info_topic'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 386 | ("right/camera_info", LaunchConfiguration('right_camera_info_topic')), | Function or method call | Applies LaunchConfiguration to 'right_camera_info_topic'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 387 | ("scan", LaunchConfiguration('scan_topic')), | Function or method call | Applies LaunchConfiguration to 'scan_topic'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 388 | ("scan_cloud", LaunchConfiguration('scan_cloud_topic')), | Function or method call | Applies LaunchConfiguration to 'scan_cloud_topic'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 389 | ("odom", LaunchConfiguration('odom_topic'))], | Function or method call | Applies LaunchConfiguration to 'odom_topic'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 390 | condition=IfCondition(LaunchConfiguration("rtabmap_viz")), | Function or method call | Applies IfCondition to LaunchConfiguration('rtabmap_viz'). | Runs when launch_setup reaches the expression. | IfCondition |
| 391 | arguments=[LaunchConfiguration("gui_cfg"), "--ros-args", "--log-level", [LaunchConfiguration('namespace'), '.rtabmap_viz:=', LaunchConfiguration('log_level')], "--log-level", ['rtabmap_viz:=', LaunchConfiguration('log_level')]], | Function or method call | Applies LaunchConfiguration to 'gui_cfg'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 392 | prefix=LaunchConfiguration('launch_prefix'), | Function or method call | Applies LaunchConfiguration to 'launch_prefix'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 393 | namespace=LaunchConfiguration('namespace')), | Function or method call | Applies LaunchConfiguration to 'namespace'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 394 | Node( | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | package='rviz2', executable='rviz2', name='rviz2', output='screen', condition=IfCondition(LaunchConfiguration('rviz')), arguments=[['-d'], [LaunchConfiguration('rviz_cfg')]]. Runs in launch_setup. | Node |
| 395 | package='rviz2', executable='rviz2', name="rviz2", output='screen', | Statement / continuation | Contributes package='rviz2', executable='rviz2', name="rviz2", output='screen', to the surrounding expression, declaration or configuration. | Interpreted in launch_setup; effects depend on adjacent lines. | Enclosing construct |
| 396 | condition=IfCondition(LaunchConfiguration("rviz")), | Function or method call | Applies IfCondition to LaunchConfiguration('rviz'). | Runs when launch_setup reaches the expression. | IfCondition |
| 397 | arguments=[["-d"], [LaunchConfiguration("rviz_cfg")]]), | Function or method call | Applies LaunchConfiguration to 'rviz_cfg'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 398 | Node( | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | package='rtabmap_util', executable='point_cloud_xyzrgb', name='point_cloud_xyzrgb', output='screen', emulate_tty=True, condition=IfCondition(LaunchConfiguration('rviz')), par…. Runs in launch_setup. | Node |
| 399 | package='rtabmap_util', executable='point_cloud_xyzrgb', name="point_cloud_xyzrgb", output='screen', | Statement / continuation | Contributes package='rtabmap_util', executable='point_cloud_xyzrgb', name="point_cloud_xyzrgb", output='screen', to the surrounding expression, declaration or configuration. | Interpreted in launch_setup; effects depend on adjacent lines. | Enclosing construct |
| 400 | emulate_tty=True, | Statement / continuation | Contributes emulate_tty=True, to the surrounding expression, declaration or configuration. | Interpreted in launch_setup; effects depend on adjacent lines. | Enclosing construct |
| 401 | condition=IfCondition(LaunchConfiguration("rviz")), | Function or method call | Applies IfCondition to LaunchConfiguration('rviz'). | Runs when launch_setup reaches the expression. | IfCondition |
| 402 | parameters=[{ | Statement / continuation | Contributes parameters=[{ to the surrounding expression, declaration or configuration. | Interpreted in launch_setup; effects depend on adjacent lines. | Enclosing construct |
| 403 | "decimation": 4, | Statement / continuation | Contributes "decimation": 4, to the surrounding expression, declaration or configuration. | Interpreted in launch_setup; effects depend on adjacent lines. | Enclosing construct |
| 404 | "voxel_size": 0.0, | Statement / continuation | Contributes "voxel_size": 0.0, to the surrounding expression, declaration or configuration. | Interpreted in launch_setup; effects depend on adjacent lines. | Enclosing construct |
| 405 | "approx_sync": LaunchConfiguration('approx_sync'), | Function or method call | Applies LaunchConfiguration to 'approx_sync'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 406 | "approx_sync_max_interval": LaunchConfiguration('approx_sync_max_interval'), | Function or method call | Applies LaunchConfiguration to 'approx_sync_max_interval'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 407 | "qos": LaunchConfiguration('qos_image'), | Function or method call | Applies LaunchConfiguration to 'qos_image'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 408 | "qos_camera_info": LaunchConfiguration('qos_camera_info') | Function or method call | Applies LaunchConfiguration to 'qos_camera_info'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 409 | }], | Statement / continuation | Contributes }], to the surrounding expression, declaration or configuration. | Interpreted in launch_setup; effects depend on adjacent lines. | Enclosing construct |
| 410 | remappings=[ | Statement / continuation | Contributes remappings=[ to the surrounding expression, declaration or configuration. | Interpreted in launch_setup; effects depend on adjacent lines. | Enclosing construct |
| 411 | ('left/image', LaunchConfiguration('left_image_topic_relay')), | Function or method call | Applies LaunchConfiguration to 'left_image_topic_relay'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 412 | ('right/image', LaunchConfiguration('right_image_topic_relay')), | Function or method call | Applies LaunchConfiguration to 'right_image_topic_relay'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 413 | ('left/camera_info', LaunchConfiguration('left_camera_info_topic')), | Function or method call | Applies LaunchConfiguration to 'left_camera_info_topic'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 414 | ('right/camera_info', LaunchConfiguration('right_camera_info_topic')), | Function or method call | Applies LaunchConfiguration to 'right_camera_info_topic'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 415 | ('rgb/image', LaunchConfiguration('rgb_topic_relay')), | Function or method call | Applies LaunchConfiguration to 'rgb_topic_relay'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 416 | ('depth/image', LaunchConfiguration('depth_topic_relay')), | Function or method call | Applies LaunchConfiguration to 'depth_topic_relay'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 417 | ('rgb/camera_info', LaunchConfiguration('camera_info_topic')), | Function or method call | Applies LaunchConfiguration to 'camera_info_topic'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 418 | ('rgbd_image', LaunchConfiguration('rgbd_topic_relay')), | Function or method call | Applies LaunchConfiguration to 'rgbd_topic_relay'. | Runs when launch_setup reaches the expression. | LaunchConfiguration |
| 419 | ('cloud', 'voxel_cloud')]), | Statement / continuation | Contributes ('cloud', 'voxel_cloud')]), to the surrounding expression, declaration or configuration. | Interpreted in launch_setup; effects depend on adjacent lines. | Enclosing construct |
| 420 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 421 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 422 | def generate_launch_description(): | Function definition | Binds generate_launch_description with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | generate_launch_description |
| 423 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 424 | config_rviz = os.path.join( | Assignment / annotation | Updates config_rviz from os.path.join(get_package_share_directory('rtabmap_launch'), 'launch', 'config', 'rgbd.rviz'). | Evaluated in generate_launch_description; state changes may affect later calls. | config_rviz |
| 425 | get_package_share_directory('rtabmap_launch'), 'launch', 'config', 'rgbd.rviz' | Function or method call | Applies get_package_share_directory to 'rtabmap_launch'. | Runs when generate_launch_description reaches the expression. | get_package_share_directory |
| 426 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 427 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 428 | return LaunchDescription([ | Return | Exits with LaunchDescription([DeclareLaunchArgument('stereo', default_value='false', description='Use stereo input instead of RGB-D.'), DeclareLaunchArgume…. | Control and any result return to the caller. | Caller |
| 429 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 430 | # Arguments | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 431 | DeclareLaunchArgument('stereo', default_value='false', description='Use stereo input instead of RGB-D.'), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'stereo', default_value='false', description='Use stereo input instead of RGB-D.'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 432 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 433 | DeclareLaunchArgument('localization', default_value='false', description='Launch in localization mode.'), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'localization', default_value='false', description='Launch in localization mode.'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 434 | DeclareLaunchArgument('rtabmap_viz',  default_value='true',  description='Launch RTAB-Map UI (optional).'), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'rtabmap_viz', default_value='true', description='Launch RTAB-Map UI (optional).'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 435 | DeclareLaunchArgument('rviz',         default_value='false', description='Launch RVIZ (optional).'), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'rviz', default_value='false', description='Launch RVIZ (optional).'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 436 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 437 | DeclareLaunchArgument('use_sim_time', default_value='false', description='Use simulation (Gazebo) clock if true'), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'use_sim_time', default_value='false', description='Use simulation (Gazebo) clock if true'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 438 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 439 | DeclareLaunchArgument('log_level',    default_value='info', description="ROS logging level (debug, info, warn, error). For RTAB-Map\\'s logger level, use \\"args\\" argument."), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'log_level', default_value='info', description='ROS logging level (debug, info, warn, error). For RTAB-Map\\'s logger level, use "args" argument.'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 440 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 441 | # Config files | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 442 | DeclareLaunchArgument('cfg',      default_value='',                        description='To change RTAB-Map\\'s parameters, set the path of config file (*.ini) generated by the standalone app.'), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'cfg', default_value='', description="To change RTAB-Map's parameters, set the path of config file (*.ini) generated by the standalone app.". Runs in generate_launch_description. | DeclareLaunchArgument |
| 443 | DeclareLaunchArgument('gui_cfg',  default_value='~/.ros/rtabmap_gui.ini',  description='Configuration path of rtabmap_viz.'), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'gui_cfg', default_value='~/.ros/rtabmap_gui.ini', description='Configuration path of rtabmap_viz.'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 444 | DeclareLaunchArgument('rviz_cfg', default_value=config_rviz,               description='Configuration path of rviz2.'), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'rviz_cfg', default_value=config_rviz, description='Configuration path of rviz2.'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 445 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 446 | DeclareLaunchArgument('frame_id',       default_value='base_link',          description='Fixed frame id of the robot (base frame), you may set "base_link" or "base_footprint" if they are published. For camera-only config, this could be "camera_link".'), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'frame_id', default_value='base_link', description='Fixed frame id of the robot (base frame), you may set "base_link" or "base_footprint" if they are published. For camera-on…. Runs in generate_launch_description. | DeclareLaunchArgument |
| 447 | DeclareLaunchArgument('odom_frame_id',  default_value='',                   description='If set, TF is used to get odometry instead of the topic.'), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'odom_frame_id', default_value='', description='If set, TF is used to get odometry instead of the topic.'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 448 | DeclareLaunchArgument('map_frame_id',   default_value='map',                description='Output map frame id (TF).'), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'map_frame_id', default_value='map', description='Output map frame id (TF).'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 449 | DeclareLaunchArgument('map_topic',      default_value='map',                description='Map topic name.'), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'map_topic', default_value='map', description='Map topic name.'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 450 | DeclareLaunchArgument('publish_tf_map', default_value='true',               description='Publish TF between map and odomerty.'), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'publish_tf_map', default_value='true', description='Publish TF between map and odomerty.'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 451 | DeclareLaunchArgument('namespace',      default_value='rtabmap',            description=''), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'namespace', default_value='rtabmap', description=''. Runs in generate_launch_description. | DeclareLaunchArgument |
| 452 | DeclareLaunchArgument('database_path',  default_value='~/.ros/rtabmap.db',  description='Where is the map saved/loaded.'), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'database_path', default_value='~/.ros/rtabmap.db', description='Where is the map saved/loaded.'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 453 | DeclareLaunchArgument('topic_queue_size', default_value='10',               description='Queue size of individual topic subscribers.'), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'topic_queue_size', default_value='10', description='Queue size of individual topic subscribers.'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 454 | DeclareLaunchArgument('queue_size',     default_value='10',                 description='Backward compatibility, use "sync_queue_size" instead.'), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'queue_size', default_value='10', description='Backward compatibility, use "sync_queue_size" instead.'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 455 | DeclareLaunchArgument('qos',            default_value='0',                  description='General QoS used for sensor input data: 0=system default, 1=Reliable, 2=Best Effort.'), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'qos', default_value='0', description='General QoS used for sensor input data: 0=system default, 1=Reliable, 2=Best Effort.'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 456 | DeclareLaunchArgument('wait_for_transform', default_value='0.2',            description=''), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'wait_for_transform', default_value='0.2', description=''. Runs in generate_launch_description. | DeclareLaunchArgument |
| 457 | DeclareLaunchArgument('rtabmap_args',   default_value='',                   description='Backward compatibility, use "args" instead.'), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'rtabmap_args', default_value='', description='Backward compatibility, use "args" instead.'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 458 | DeclareLaunchArgument('launch_prefix',  default_value='',                   description='For debugging purpose, it fills prefix tag of the nodes, e.g., "xterm -e gdb -ex run --args"'), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'launch_prefix', default_value='', description='For debugging purpose, it fills prefix tag of the nodes, e.g., "xterm -e gdb -ex run --args"'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 459 | DeclareLaunchArgument('output',         default_value='screen',             description='Control node output (screen or log).'), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'output', default_value='screen', description='Control node output (screen or log).'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 460 | DeclareLaunchArgument('initial_pose',   default_value='',                   description='Set an initial pose (only in localization mode). Format: "x y z roll pitch yaw" or "x y z qx qy qz qw". Default: see "RGBD/StartAtOrigin" doc'), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'initial_pose', default_value='', description='Set an initial pose (only in localization mode). Format: "x y z roll pitch yaw" or "x y z qx qy qz qw". Default: see "RGBD/Star…. Runs in generate_launch_description. | DeclareLaunchArgument |
| 461 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 462 | DeclareLaunchArgument('output_goal_topic', default_value='/goal_pose',      description='Output goal topic (can be connected to nav2).'), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'output_goal_topic', default_value='/goal_pose', description='Output goal topic (can be connected to nav2).'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 463 | DeclareLaunchArgument('use_action_for_goal', default_value='false',         description='Connect to nav2\\'s navigate_to_pose action server instead of publishing the output goal topic.'), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'use_action_for_goal', default_value='false', description="Connect to nav2's navigate_to_pose action server instead of publishing the output goal topic.". Runs in generate_launch_description. | DeclareLaunchArgument |
| 464 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 465 | DeclareLaunchArgument('ground_truth_frame_id',      default_value='', description='e.g., "world"'), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'ground_truth_frame_id', default_value='', description='e.g., "world"'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 466 | DeclareLaunchArgument('ground_truth_base_frame_id', default_value='', description='e.g., "tracker", a fake frame matching the frame "frame_id" (but on different TF tree)'), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'ground_truth_base_frame_id', default_value='', description='e.g., "tracker", a fake frame matching the frame "frame_id" (but on different TF tree)'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 467 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 468 | DeclareLaunchArgument('approx_sync',  default_value='false',            description='If timestamps of the input topics should be synchronized using approximate or exact time policy.'), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'approx_sync', default_value='false', description='If timestamps of the input topics should be synchronized using approximate or exact time policy.'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 469 | DeclareLaunchArgument('approx_sync_max_interval',  default_value='0.0', description='(sec) 0 means infinite interval duration (used with approx_sync=true)'), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'approx_sync_max_interval', default_value='0.0', description='(sec) 0 means infinite interval duration (used with approx_sync=true)'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 470 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 471 | # RGB-D related topics | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 472 | DeclareLaunchArgument('rgb_topic',           default_value='/camera/rgb/image_rect_color',       description=''), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'rgb_topic', default_value='/camera/rgb/image_rect_color', description=''. Runs in generate_launch_description. | DeclareLaunchArgument |
| 473 | DeclareLaunchArgument('depth_topic',         default_value='/camera/depth_registered/image_raw', description=''), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'depth_topic', default_value='/camera/depth_registered/image_raw', description=''. Runs in generate_launch_description. | DeclareLaunchArgument |
| 474 | DeclareLaunchArgument('camera_info_topic',   default_value='/camera/rgb/camera_info',            description=''), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'camera_info_topic', default_value='/camera/rgb/camera_info', description=''. Runs in generate_launch_description. | DeclareLaunchArgument |
| 475 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 476 | # Stereo related topics | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 477 | DeclareLaunchArgument('stereo_namespace',        default_value='/stereo_camera', description=''), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'stereo_namespace', default_value='/stereo_camera', description=''. Runs in generate_launch_description. | DeclareLaunchArgument |
| 478 | DeclareLaunchArgument('left_image_topic',        default_value=[LaunchConfiguration('stereo_namespace'), '/left/image_rect_color'], description=''), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'left_image_topic', default_value=[LaunchConfiguration('stereo_namespace'), '/left/image_rect_color'], description=''. Runs in generate_launch_description. | DeclareLaunchArgument |
| 479 | DeclareLaunchArgument('right_image_topic',       default_value=[LaunchConfiguration('stereo_namespace'), '/right/image_rect'], description='Use grayscale image for efficiency'), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'right_image_topic', default_value=[LaunchConfiguration('stereo_namespace'), '/right/image_rect'], description='Use grayscale image for efficiency'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 480 | DeclareLaunchArgument('left_camera_info_topic',  default_value=[LaunchConfiguration('stereo_namespace'), '/left/camera_info'], description=''), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'left_camera_info_topic', default_value=[LaunchConfiguration('stereo_namespace'), '/left/camera_info'], description=''. Runs in generate_launch_description. | DeclareLaunchArgument |
| 481 | DeclareLaunchArgument('right_camera_info_topic', default_value=[LaunchConfiguration('stereo_namespace'), '/right/camera_info'], description=''), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'right_camera_info_topic', default_value=[LaunchConfiguration('stereo_namespace'), '/right/camera_info'], description=''. Runs in generate_launch_description. | DeclareLaunchArgument |
| 482 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 483 | # Use Pre-sync RGBDImage format | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 484 | DeclareLaunchArgument('rgbd_sync',        default_value='false',      description='Pre-sync rgb_topic, depth_topic, camera_info_topic.'), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'rgbd_sync', default_value='false', description='Pre-sync rgb_topic, depth_topic, camera_info_topic.'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 485 | DeclareLaunchArgument('approx_rgbd_sync', default_value='true',       description='false=exact synchronization.'), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'approx_rgbd_sync', default_value='true', description='false=exact synchronization.'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 486 | DeclareLaunchArgument('subscribe_rgbd',   default_value=LaunchConfiguration('rgbd_sync'), description='Already synchronized RGB-D related topic, e.g., with rtabmap_sync/rgbd_sync nodelet.'), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'subscribe_rgbd', default_value=LaunchConfiguration('rgbd_sync'), description='Already synchronized RGB-D related topic, e.g., with rtabmap_sync/rgbd_sync nodelet.'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 487 | DeclareLaunchArgument('rgbd_topic',       default_value='rgbd_image', description=''), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'rgbd_topic', default_value='rgbd_image', description=''. Runs in generate_launch_description. | DeclareLaunchArgument |
| 488 | DeclareLaunchArgument('depth_scale',      default_value='1.0',        description=''), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'depth_scale', default_value='1.0', description=''. Runs in generate_launch_description. | DeclareLaunchArgument |
| 489 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 490 | # Image topic compression | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 491 | DeclareLaunchArgument('compressed',            default_value='false', description='If you want to subscribe to compressed image topics'), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'compressed', default_value='false', description='If you want to subscribe to compressed image topics'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 492 | DeclareLaunchArgument('rgb_image_transport',   default_value='compressed', description='Common types: compressed, theora (see "rosrun image_transport list_transports")'), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'rgb_image_transport', default_value='compressed', description='Common types: compressed, theora (see "rosrun image_transport list_transports")'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 493 | DeclareLaunchArgument('depth_image_transport', default_value='compressedDepth', description='Depth compatible types: compressedDepth (see "rosrun image_transport list_transports")'), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'depth_image_transport', default_value='compressedDepth', description='Depth compatible types: compressedDepth (see "rosrun image_transport list_transports")'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 494 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 495 | # LiDAR | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 496 | DeclareLaunchArgument('subscribe_scan',       default_value='false',       description=''), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'subscribe_scan', default_value='false', description=''. Runs in generate_launch_description. | DeclareLaunchArgument |
| 497 | DeclareLaunchArgument('scan_topic',           default_value='/scan',       description=''), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'scan_topic', default_value='/scan', description=''. Runs in generate_launch_description. | DeclareLaunchArgument |
| 498 | DeclareLaunchArgument('subscribe_scan_cloud', default_value='false',       description=''), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'subscribe_scan_cloud', default_value='false', description=''. Runs in generate_launch_description. | DeclareLaunchArgument |
| 499 | DeclareLaunchArgument('scan_cloud_topic',     default_value='/scan_cloud', description=''), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'scan_cloud_topic', default_value='/scan_cloud', description=''. Runs in generate_launch_description. | DeclareLaunchArgument |
| 500 | DeclareLaunchArgument('scan_normal_k',        default_value='0',           description=''), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'scan_normal_k', default_value='0', description=''. Runs in generate_launch_description. | DeclareLaunchArgument |
| 501 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 502 | # Odometry | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 503 | DeclareLaunchArgument('visual_odometry',            default_value='true',  description='Launch rtabmap visual odometry node.'), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'visual_odometry', default_value='true', description='Launch rtabmap visual odometry node.'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 504 | DeclareLaunchArgument('icp_odometry',               default_value='false', description='Launch rtabmap icp odometry node.'), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'icp_odometry', default_value='false', description='Launch rtabmap icp odometry node.'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 505 | DeclareLaunchArgument('odom_topic',                 default_value='odom',  description='Odometry topic name.'), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'odom_topic', default_value='odom', description='Odometry topic name.'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 506 | DeclareLaunchArgument('vo_frame_id',                default_value=LaunchConfiguration('odom_topic'), description='Visual/Icp odometry frame ID for TF.'), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'vo_frame_id', default_value=LaunchConfiguration('odom_topic'), description='Visual/Icp odometry frame ID for TF.'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 507 | DeclareLaunchArgument('publish_tf_odom',            default_value='true',  description=''), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'publish_tf_odom', default_value='true', description=''. Runs in generate_launch_description. | DeclareLaunchArgument |
| 508 | DeclareLaunchArgument('odom_tf_angular_variance',   default_value='0.01',    description='If TF is used to get odometry, this is the default angular variance'), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'odom_tf_angular_variance', default_value='0.01', description='If TF is used to get odometry, this is the default angular variance'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 509 | DeclareLaunchArgument('odom_tf_linear_variance',    default_value='0.001',   description='If TF is used to get odometry, this is the default linear variance'), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'odom_tf_linear_variance', default_value='0.001', description='If TF is used to get odometry, this is the default linear variance'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 510 | DeclareLaunchArgument('odom_args',                  default_value='',      description='More arguments for odometry (overwrite same parameters in rtabmap_args).'), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'odom_args', default_value='', description='More arguments for odometry (overwrite same parameters in rtabmap_args).'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 511 | DeclareLaunchArgument('odom_sensor_sync',           default_value='true', description='Correct each sensor\\'s position for the motion between its stamp and the odometry\\'s, using TF.'), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'odom_sensor_sync', default_value='true', description="Correct each sensor's position for the motion between its stamp and the odometry's, using TF.". Runs in generate_launch_description. | DeclareLaunchArgument |
| 512 | DeclareLaunchArgument('odom_guess_frame_id',        default_value='',      description=''), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'odom_guess_frame_id', default_value='', description=''. Runs in generate_launch_description. | DeclareLaunchArgument |
| 513 | DeclareLaunchArgument('odom_guess_min_translation', default_value='0.0',   description=''), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'odom_guess_min_translation', default_value='0.0', description=''. Runs in generate_launch_description. | DeclareLaunchArgument |
| 514 | DeclareLaunchArgument('odom_guess_min_rotation',    default_value='0.0',   description=''), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'odom_guess_min_rotation', default_value='0.0', description=''. Runs in generate_launch_description. | DeclareLaunchArgument |
| 515 | DeclareLaunchArgument('odom_always_process_most_recent_frame', default_value='true', description='Odometry: always process latest frame to reduce delay, skipping frames in case odometry is slower than camera frame rate. In case you want to make sure to process all frames (e.g., from a rosbag/dataset) and you don\\'t care about delay, set this to false.'), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'odom_always_process_most_recent_frame', default_value='true', description="Odometry: always process latest frame to reduce delay, skipping frames in case odometry is slower …. Runs in generate_launch_description. | DeclareLaunchArgument |
| 516 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 517 | # imu | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 518 | DeclareLaunchArgument('imu_topic',        default_value='/imu/data', description='Used with VIO approaches and for SLAM graph optimization (gravity constraints).'), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'imu_topic', default_value='/imu/data', description='Used with VIO approaches and for SLAM graph optimization (gravity constraints).'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 519 | DeclareLaunchArgument('wait_imu_to_init', default_value='false',     description=''), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'wait_imu_to_init', default_value='false', description=''. Runs in generate_launch_description. | DeclareLaunchArgument |
| 520 | DeclareLaunchArgument('always_check_imu_tf', default_value='true',     description='The odometry node will always check if TF between IMU frame and base frame has changed. If false, it is checked till a valid transform is initialized.'), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'always_check_imu_tf', default_value='true', description='The odometry node will always check if TF between IMU frame and base frame has changed. If false, it is checked till…. Runs in generate_launch_description. | DeclareLaunchArgument |
| 521 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 522 | # User Data | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 523 | DeclareLaunchArgument('subscribe_user_data',   default_value='false',            description='User data synchronized subscription.'), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'subscribe_user_data', default_value='false', description='User data synchronized subscription.'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 524 | DeclareLaunchArgument('user_data_topic',       default_value='/user_data',       description=''), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'user_data_topic', default_value='/user_data', description=''. Runs in generate_launch_description. | DeclareLaunchArgument |
| 525 | DeclareLaunchArgument('user_data_async_topic', default_value='/user_data_async', description='User data async subscription (rate should be lower than map update rate).'), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'user_data_async_topic', default_value='/user_data_async', description='User data async subscription (rate should be lower than map update rate).'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 526 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 527 | #GPS | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 528 | DeclareLaunchArgument('gps_topic',  default_value='/gps/fix', description='GPS async subscription. This is used for SLAM graph optimization and loop closure candidates selection.'), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'gps_topic', default_value='/gps/fix', description='GPS async subscription. This is used for SLAM graph optimization and loop closure candidates selection.'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 529 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 530 | # Tag/Landmark | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 531 | DeclareLaunchArgument('tag_topic',            default_value='/detections', description='AprilTag topic async subscription. This is used for SLAM graph optimization and loop closure detection. Landmark poses are also published accordingly to current optimized map. Required: Remove optional frame name parameters from apriltag\\'s cfg file so that TF frame can be deducted from topic\\'s family and id.'), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'tag_topic', default_value='/detections', description="AprilTag topic async subscription. This is used for SLAM graph optimization and loop closure detection. Landmark poses …. Runs in generate_launch_description. | DeclareLaunchArgument |
| 532 | DeclareLaunchArgument('tag_linear_variance',  default_value='0.0001',          description=''), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'tag_linear_variance', default_value='0.0001', description=''. Runs in generate_launch_description. | DeclareLaunchArgument |
| 533 | DeclareLaunchArgument('tag_angular_variance', default_value='9999.0',            description='&gt;=9999 means rotation is ignored in optimization, when rotation estimation of the tag is not reliable or not computed.'), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'tag_angular_variance', default_value='9999.0', description='&gt;=9999 means rotation is ignored in optimization, when rotation estimation of the tag is not reliable or not comp…. Runs in generate_launch_description. | DeclareLaunchArgument |
| 534 | DeclareLaunchArgument('fiducial_topic',       default_value='/fiducial_transforms', description='aruco_detect async subscription, use tag_linear_variance and tag_angular_variance to set covariance.'), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'fiducial_topic', default_value='/fiducial_transforms', description='aruco_detect async subscription, use tag_linear_variance and tag_angular_variance to set covariance.'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 535 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 536 | DeclareLaunchArgument('env_sensor_topic',     default_value='/env_sensor', description='A rtabmap_msgs/EnvSensor topic.'), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'env_sensor_topic', default_value='/env_sensor', description='A rtabmap_msgs/EnvSensor topic.'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 537 | OpaqueFunction(function=launch_setup) | Function or method call | Applies OpaqueFunction to the configured arguments. | Runs when generate_launch_description reaches the expression. | OpaqueFunction |
| 538 | ]) | Statement / continuation | Contributes ]) to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 539 |  | Blank line | Separates sections for readability. | No runtime effect. | — |

