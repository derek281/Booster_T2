# run_t2_walk.py

**Current workspace source**

Path: Booster_T2/tools/run_t2_walk.py

[Open source](../../../Booster_T2/tools/run_t2_walk.py)

## Original lines

```python
   1  #!/usr/bin/env python3
   2  """Run Booster Robotics' T2 walking policy under MuJoCo physics."""
   3  
   4  import argparse
   5  from contextlib import ExitStack, contextmanager, nullcontext
   6  import math
   7  import threading
   8  import time
   9  
  10  from booster_deploy.controllers.mujoco_controller import MujocoController
  11  from geometry_msgs.msg import Twist
  12  import mujoco
  13  import mujoco.viewer
  14  from nav_msgs.msg import Odometry
  15  import numpy as np
  16  import rclpy
  17  from rclpy.node import Node
  18  from tasks.locomotion.robots.t2 import T2WalkTaskCfg
  19  import torch
  20  
  21  
  22  DEMO = (
  23      ("Stand", 3, (0.0, 0.0, 0.0)),
  24      ("Walk forward", 5, (0.50, 0.0, 0.0)),
  25      ("Stop", 3, (0.0, 0.0, 0.0)),
  26      ("Turn left", 4, (0.0, 0.0, 0.55)),
  27      ("Stand", 3, (0.0, 0.0, 0.0)),
  28  )
  29  COMMAND_TOPIC = "/booster_t2/mujoco/cmd_vel"
  30  ODOMETRY_TOPIC = "/booster_t2/mujoco/odom"
  31  WATCHDOG_SECONDS = 0.5
  32  COMMAND_LIMITS = (0.50, 0.25, 0.65)
  33  STOP_COMMAND = (0.0, 0.0, 0.0)
  34  
  35  
  36  class WalkController(MujocoController):
  37      """Keep the upstream inference and actuator loop, with commands from this demo."""
  38  
  39      def update_vel_command(self):
  40          """Commands are already set before stepping the upstream controller."""
  41  
  42      def verify_model_order(self):
  43          model = self.mj_model
  44          order = list(self.robot.cfg.joint_names)
  45          joints = [model.joint(i).name for i in range(1, model.njnt)]
  46          motors = [model.joint(int(i)).name for i in model.actuator_trnid[:, 0]]
  47          if joints != order or motors != order:
  48              raise RuntimeError("The MuJoCo model's joint and motor order must match the T2 policy.")
  49          if not math.isclose(self.cfg.policy_dt, model.opt.timestep * self.decimation):
  50              raise RuntimeError("The MuJoCo timestep and decimation must match the T2 policy period.")
  51  
  52      def step(self, command, *, head_yaw=None):
  53          self.vel_command.lin_vel_x, self.vel_command.lin_vel_y, self.vel_command.ang_vel_yaw = command
  54          self.update_state()
  55          targets = self.policy_step()
  56          if head_yaw is not None:
  57              targets[self.mj_model.joint("aa_head_yaw_joint").id - 1] = head_yaw
  58          if self.is_running:
  59              self.ctrl_step(targets)
  60          if not self.is_running or self.mj_data.qpos[2] < 0.45:
  61              raise RuntimeError("The simulated T2 fell. Restart the demo to reset its pose.")
  62  
  63  
  64  class WalkIO(Node):
  65      def __init__(self):
  66          super().__init__("booster_t2_mujoco_walk")
  67          self.command = STOP_COMMAND
  68          self.received_at = -math.inf
  69          self.create_subscription(Twist, COMMAND_TOPIC, self.receive_command, 1)
  70          self.odometry = self.create_publisher(Odometry, ODOMETRY_TOPIC, 10)
  71  
  72      def receive_command(self, msg):
  73          requested = msg.linear.x, msg.linear.y, msg.angular.z
  74          if all(math.isfinite(value) for value in requested):
  75              self.command = tuple(
  76                  max(-limit, min(limit, value))
  77                  for value, limit in zip(requested, COMMAND_LIMITS, strict=True)
  78              )
  79              self.received_at = time.monotonic()
  80  
  81      def current_command(self):
  82          if time.monotonic() - self.received_at > WATCHDOG_SECONDS:
  83              return STOP_COMMAND
  84          return self.command
  85  
  86      def publish_pose(self, data):
  87          msg = Odometry()
  88          msg.header.stamp = self.get_clock().now().to_msg()
  89          msg.header.frame_id = "t2_mujoco_odom"
  90          msg.child_frame_id = "t2_mujoco_base_link"
  91          position, orientation = msg.pose.pose.position, msg.pose.pose.orientation
  92          position.x, position.y, position.z = map(float, data.qpos[:3])
  93          orientation.w, orientation.x, orientation.y, orientation.z = map(float, data.qpos[3:7])
  94          # MuJoCo's free-joint translation velocity is in the world frame.
  95          trunk_rotation = data.body("trunk").xmat.reshape(3, 3)
  96          linear = trunk_rotation.T @ data.qvel[:3]
  97          msg.twist.twist.linear.x, msg.twist.twist.linear.y, msg.twist.twist.linear.z = map(float, linear)
  98          msg.twist.twist.angular.x, msg.twist.twist.angular.y, msg.twist.twist.angular.z = map(float, data.qvel[3:6])
  99          self.odometry.publish(msg)
 100  
 101  
 102  def phase_result(label, start, end):
 103      def yaw(pose):
 104          w, x, y, z = pose[3:7]
 105          return math.atan2(2 * (w * z + x * y), 1 - 2 * (y*y + z*z))
 106  
 107      distance = np.linalg.norm(end[:2] - start[:2])
 108      rotation = math.degrees(math.remainder(yaw(end) - yaw(start), math.tau))
 109      print(f"{label} finished. Travel {distance:.2f} m, yaw change {rotation:.1f}°.", flush=True)
 110  
 111  
 112  @contextmanager
 113  def walking_viewer(model, data):
 114      before = set(threading.enumerate())
 115      viewer = mujoco.viewer.launch_passive(model, data, show_left_ui=False, show_right_ui=False)
 116      # MuJoCo's passive handle requests closure asynchronously on Linux.
 117      # Let the render thread finish before Python runs GLFW's exit handler.
 118      threads = [
 119          thread for thread in threading.enumerate()
 120          if thread not in before and thread.name.endswith("(_launch_internal)")
 121      ]
 122      try:
 123          yield viewer
 124      finally:
 125          viewer.close()
 126          for thread in threads:
 127              thread.join()
 128  
 129  
 130  def run(args):
 131      torch.set_num_threads(1)
 132      controller = WalkController(T2WalkTaskCfg())
 133      controller.verify_model_order()
 134      model, data = controller.mj_model, controller.mj_data
 135      controller.update_state()
 136      controller.start()
 137  
 138      with ExitStack() as stack:
 139          stack.callback(controller.stop)
 140          ros = None
 141          if args.ros:
 142              stack.enter_context(rclpy.init(args=[]))
 143              ros = WalkIO()
 144              stack.callback(ros.destroy_node)
 145              print(f"Send simulated velocity commands on {COMMAND_TOPIC}.", flush=True)
 146  
 147          viewer = None
 148          if not args.headless:
 149              viewer = stack.enter_context(walking_viewer(model, data))
 150              with viewer.lock():
 151                  viewer.cam.distance = 3.5
 152                  viewer.cam.elevation = -20
 153                  viewer.cam.azimuth = 120
 154  
 155          next_step = time.monotonic()
 156          phase_start = data.qpos[:7].copy()
 157          phase_index, phase_steps = 0, 0
 158          period = controller.cfg.policy_dt
 159          while ros is None or rclpy.ok():
 160              if viewer is not None and not viewer.is_running():
 161                  return
 162              if ros is not None:
 163                  rclpy.spin_once(ros, timeout_sec=0)
 164                  command = ros.current_command()
 165              elif phase_index == len(DEMO):
 166                  if viewer is None:
 167                      return
 168                  command = STOP_COMMAND
 169              else:
 170                  label, seconds, command = DEMO[phase_index]
 171  
 172              with viewer.lock() if viewer is not None else nullcontext():
 173                  controller.step(command)
 174                  if viewer is not None:
 175                      viewer.cam.lookat[:] = data.qpos[:3]
 176              if ros is not None:
 177                  ros.publish_pose(data)
 178              elif phase_index < len(DEMO):
 179                  phase_steps += 1
 180                  if phase_steps >= round(seconds / period):
 181                      phase_result(label, phase_start, data.qpos)
 182                      phase_start = data.qpos[:7].copy()
 183                      phase_steps = 0
 184                      phase_index += 1
 185                      if phase_index == len(DEMO) and viewer is not None:
 186                          print("Demo complete. Close the MuJoCo window to exit.", flush=True)
 187              if viewer is not None:
 188                  viewer.sync()
 189              if viewer is not None or ros is not None:
 190                  next_step = max(next_step + period, time.monotonic())
 191                  time.sleep(max(0.0, next_step - time.monotonic()))
 192  
 193  
 194  def main():
 195      parser = argparse.ArgumentParser(description=__doc__)
 196      parser.add_argument("--headless", action="store_true", help="Run without the MuJoCo window.")
 197      parser.add_argument("--ros", action="store_true", help="Accept ROS velocity commands and publish simulated odometry.")
 198      try:
 199          run(parser.parse_args())
 200      except (KeyboardInterrupt, rclpy.executors.ExternalShutdownException):
 201          pass
 202  
 203  
 204  if __name__ == "__main__":
 205      main()
```

## Line annotations

| Line | Source code | Syntax | Functional explanation | Mathematical principle | Called function | Related scope |
| ---: | --- | --- | --- | --- | --- | --- |
| 1 | #!/usr/bin/env python3 | Directive/comment | #!/usr/bin/env python3 | — | Compiler, interpreter or reader | Module / file scope |
| 2 | """Run Booster Robotics' T2 walking policy under MuJoCo physics.""" | Statement or continuation | Contributes """Run Booster Robotics' T2 walking policy under MuJoCo physics.""" to the enclosing expression or block | — | Adjacent lines | Module / file scope |
| 3 |  | Blank line | Separates adjoining blocks | — | — | Module / file scope |
| 4 | import argparse | Import | Loads the module and binds names via import argparse | — | Module dependency | Module / file scope |
| 5 | from contextlib import ExitStack, contextmanager, nullcontext | Import | Loads the module and binds names via from contextlib import ExitStack, contextmanager, nullcontext | — | Module dependency | Module / file scope |
| 6 | import math | Import | Loads the module and binds names via import math | — | Module dependency | Module / file scope |
| 7 | import threading | Import | Loads the module and binds names via import threading | — | Module dependency | Module / file scope |
| 8 | import time | Import | Loads the module and binds names via import time | — | Module dependency | Module / file scope |
| 9 |  | Blank line | Separates adjoining blocks | — | — | Module / file scope |
| 10 | from booster_deploy.controllers.mujoco_controller import MujocoController | Import | Loads the module and binds names via from booster_deploy.controllers.mujoco_controller import MujocoController | — | Module dependency | Module / file scope |
| 11 | from geometry_msgs.msg import Twist | Import | Loads the module and binds names via from geometry_msgs.msg import Twist | — | Module dependency | Module / file scope |
| 12 | import mujoco | Import | Loads the module and binds names via import mujoco | — | Module dependency | Module / file scope |
| 13 | import mujoco.viewer | Import | Loads the module and binds names via import mujoco.viewer | — | Module dependency | Module / file scope |
| 14 | from nav_msgs.msg import Odometry | Import | Loads the module and binds names via from nav_msgs.msg import Odometry | — | Module dependency | Module / file scope |
| 15 | import numpy as np | Import | Loads the module and binds names via import numpy as np | — | Module dependency | Module / file scope |
| 16 | import rclpy | Import | Loads the module and binds names via import rclpy | — | Module dependency | Module / file scope |
| 17 | from rclpy.node import Node | Import | Loads the module and binds names via from rclpy.node import Node | — | Module dependency | Module / file scope |
| 18 | from tasks.locomotion.robots.t2 import T2WalkTaskCfg | Import | Loads the module and binds names via from tasks.locomotion.robots.t2 import T2WalkTaskCfg | — | Module dependency | Module / file scope |
| 19 | import torch | Import | Loads the module and binds names via import torch | — | Module dependency | Module / file scope |
| 20 |  | Blank line | Separates adjoining blocks | — | — | Module / file scope |
| 21 |  | Blank line | Separates adjoining blocks | — | — | Module / file scope |
| 22 | DEMO = ( | Assignment | Updates DEMO using (('Stand', 3, (0.0, 0.0, 0.0)), ('Walk forward', 5, (0.5, 0.0, 0.0)), ('Stop', 3, (0.0, 0.0, 0.0)), ('Turn left', 4, (0.0, 0.0, 0.55)), ('Stand', 3, (0.0, 0.0, 0.0))) | — | Enclosing state | Module / file scope |
| 23 |     ("Stand", 3, (0.0, 0.0, 0.0)), | Statement or continuation | Contributes ("Stand", 3, (0.0, 0.0, 0.0)), to the enclosing expression or block | — | Adjacent lines | Module / file scope |
| 24 |     ("Walk forward", 5, (0.50, 0.0, 0.0)), | Statement or continuation | Contributes ("Walk forward", 5, (0.50, 0.0, 0.0)), to the enclosing expression or block | — | Adjacent lines | Module / file scope |
| 25 |     ("Stop", 3, (0.0, 0.0, 0.0)), | Statement or continuation | Contributes ("Stop", 3, (0.0, 0.0, 0.0)), to the enclosing expression or block | — | Adjacent lines | Module / file scope |
| 26 |     ("Turn left", 4, (0.0, 0.0, 0.55)), | Statement or continuation | Contributes ("Turn left", 4, (0.0, 0.0, 0.55)), to the enclosing expression or block | — | Adjacent lines | Module / file scope |
| 27 |     ("Stand", 3, (0.0, 0.0, 0.0)), | Statement or continuation | Contributes ("Stand", 3, (0.0, 0.0, 0.0)), to the enclosing expression or block | — | Adjacent lines | Module / file scope |
| 28 | ) | Statement or continuation | Contributes ) to the enclosing expression or block | — | Adjacent lines | Module / file scope |
| 29 | COMMAND_TOPIC = "/booster_t2/mujoco/cmd_vel" | Assignment | Updates COMMAND_TOPIC using '/booster_t2/mujoco/cmd_vel' | — | Enclosing state | Module / file scope |
| 30 | ODOMETRY_TOPIC = "/booster_t2/mujoco/odom" | Assignment | Updates ODOMETRY_TOPIC using '/booster_t2/mujoco/odom' | — | Enclosing state | Module / file scope |
| 31 | WATCHDOG_SECONDS = 0.5 | Assignment | Updates WATCHDOG_SECONDS using 0.5 | — | Enclosing state | Module / file scope |
| 32 | COMMAND_LIMITS = (0.50, 0.25, 0.65) | Assignment | Updates COMMAND_LIMITS using (0.5, 0.25, 0.65) | — | Enclosing state | Module / file scope |
| 33 | STOP_COMMAND = (0.0, 0.0, 0.0) | Assignment | Updates STOP_COMMAND using (0.0, 0.0, 0.0) | — | Enclosing state | Module / file scope |
| 34 |  | Blank line | Separates adjoining blocks | — | — | Module / file scope |
| 35 |  | Blank line | Separates adjoining blocks | — | — | Module / file scope |
| 36 | class WalkController(MujocoController): | Class declaration | Defines WalkController and its scoped state/handlers | — | MujocoController | WalkController |
| 37 |     """Keep the upstream inference and actuator loop, with commands from this demo.""" | Statement or continuation | Contributes """Keep the upstream inference and actuator loop, with commands from this demo.""" to the enclosing expression or block | — | Adjacent lines | WalkController |
| 38 |  | Blank line | Separates adjoining blocks | — | — | WalkController |
| 39 |     def update_vel_command(self): | Function declaration | Defines update_vel_command(self); body runs on invocation | — | Caller or registered executor callback | WalkController.update_vel_command |
| 40 |         """Commands are already set before stepping the upstream controller.""" | Statement or continuation | Contributes """Commands are already set before stepping the upstream controller.""" to the enclosing expression or block | — | Adjacent lines | WalkController.update_vel_command |
| 41 |  | Blank line | Separates adjoining blocks | — | — | WalkController |
| 42 |     def verify_model_order(self): | Function declaration | Defines verify_model_order(self); body runs on invocation | — | Caller or registered executor callback | WalkController.verify_model_order |
| 43 |         model = self.mj_model | Assignment | Updates model using self.mj_model | — | Enclosing state | WalkController.verify_model_order |
| 44 |         order = list(self.robot.cfg.joint_names) | Assignment | Updates order using list(self.robot.cfg.joint_names) | — | list | WalkController.verify_model_order |
| 45 |         joints = [model.joint(i).name for i in range(1, model.njnt)] | Assignment | Updates joints using [model.joint(i).name for i in range(1, model.njnt)] | — | model.joint, range | WalkController.verify_model_order |
| 46 |         motors = [model.joint(int(i)).name for i in model.actuator_trnid[:, 0]] | Assignment | Updates motors using [model.joint(int(i)).name for i in model.actuator_trnid[:, 0]] | — | model.joint, int | WalkController.verify_model_order |
| 47 |         if joints != order or motors != order: | Condition or loop | Evaluates joints != order or motors != order before executing the block | Predicate / bound test | Guarded body | WalkController.verify_model_order |
| 48 |             raise RuntimeError("The MuJoCo model's joint and motor order must match the T2 policy.") | Statement or continuation | Contributes raise RuntimeError("The MuJoCo model's joint and motor order must match the T2 policy.") to the enclosing expression or block | — | Adjacent lines | WalkController.verify_model_order |
| 49 |         if not math.isclose(self.cfg.policy_dt, model.opt.timestep * self.decimation): | Condition or loop | Evaluates not math.isclose(self.cfg.policy_dt, model.opt.timestep * self.decimation) before executing the block | Predicate / bound test | Guarded body | WalkController.verify_model_order |
| 50 |             raise RuntimeError("The MuJoCo timestep and decimation must match the T2 policy period.") | Statement or continuation | Contributes raise RuntimeError("The MuJoCo timestep and decimation must match the T2 policy period.") to the enclosing expression or block | — | Adjacent lines | WalkController.verify_model_order |
| 51 |  | Blank line | Separates adjoining blocks | — | — | WalkController |
| 52 |     def step(self, command, *, head_yaw=None): | Function declaration | Defines step(self, command, *, head_yaw=None); body runs on invocation | — | Caller or registered executor callback | WalkController.step |
| 53 |         self.vel_command.lin_vel_x, self.vel_command.lin_vel_y, self.vel_command.ang_vel_yaw = command | Assignment | Updates (self.vel_command.lin_vel_x, self.vel_command.lin_vel_y, self.vel_command.ang_vel_yaw) using command | — | Enclosing state | WalkController.step |
| 54 |         self.update_state() | API call | Invokes self.update_state with the configured arguments | — | self.update_state | WalkController.step |
| 55 |         targets = self.policy_step() | Assignment | Updates targets using self.policy_step() | — | self.policy_step | WalkController.step |
| 56 |         if head_yaw is not None: | Condition or loop | Evaluates head_yaw is not None before executing the block | Predicate / bound test | Guarded body | WalkController.step |
| 57 |             targets[self.mj_model.joint("aa_head_yaw_joint").id - 1] = head_yaw | Assignment | Updates targets[self.mj_model.joint('aa_head_yaw_joint').id - 1] using head_yaw | — | self.mj_model.joint | WalkController.step |
| 58 |         if self.is_running: | Condition or loop | Evaluates self.is_running before executing the block | Predicate / bound test | Guarded body | WalkController.step |
| 59 |             self.ctrl_step(targets) | API call | Invokes self.ctrl_step with targets | — | self.ctrl_step | WalkController.step |
| 60 |         if not self.is_running or self.mj_data.qpos[2] &lt; 0.45: | Condition or loop | Evaluates not self.is_running or self.mj_data.qpos[2] &lt; 0.45 before executing the block | Predicate / bound test | Guarded body | WalkController.step |
| 61 |             raise RuntimeError("The simulated T2 fell. Restart the demo to reset its pose.") | Statement or continuation | Contributes raise RuntimeError("The simulated T2 fell. Restart the demo to reset its pose.") to the enclosing expression or block | — | Adjacent lines | WalkController.step |
| 62 |  | Blank line | Separates adjoining blocks | — | — | Module / file scope |
| 63 |  | Blank line | Separates adjoining blocks | — | — | Module / file scope |
| 64 | class WalkIO(Node): | Class declaration | Defines WalkIO and its scoped state/handlers | — | Node | WalkIO |
| 65 |     def __init__(self): | Function declaration | Defines __init__(self); body runs on invocation | — | Caller or registered executor callback | WalkIO.__init__ |
| 66 |         super().__init__("booster_t2_mujoco_walk") | API call | Invokes super().__init__ with 'booster_t2_mujoco_walk' | — | super().__init__ | WalkIO.__init__ |
| 67 |         self.command = STOP_COMMAND | Assignment | Updates self.command using STOP_COMMAND | — | Enclosing state | WalkIO.__init__ |
| 68 |         self.received_at = -math.inf | Assignment | Updates self.received_at using -math.inf | — | Enclosing state | WalkIO.__init__ |
| 69 |         self.create_subscription(Twist, COMMAND_TOPIC, self.receive_command, 1) | API call | Registers a typed reader and its callback | — | self.create_subscription | WalkIO.__init__ |
| 70 |         self.odometry = self.create_publisher(Odometry, ODOMETRY_TOPIC, 10) | Assignment | Updates self.odometry using self.create_publisher(Odometry, ODOMETRY_TOPIC, 10) | — | self.create_publisher | WalkIO.__init__ |
| 71 |  | Blank line | Separates adjoining blocks | — | — | WalkIO |
| 72 |     def receive_command(self, msg): | Function declaration | Defines receive_command(self, msg); body runs on invocation | — | Caller or registered executor callback | WalkIO.receive_command |
| 73 |         requested = msg.linear.x, msg.linear.y, msg.angular.z | Assignment | Updates requested using (msg.linear.x, msg.linear.y, msg.angular.z) | — | Enclosing state | WalkIO.receive_command |
| 74 |         if all(math.isfinite(value) for value in requested): | Condition or loop | Evaluates all((math.isfinite(value) for value in requested)) before executing the block | Predicate / bound test | Guarded body | WalkIO.receive_command |
| 75 |             self.command = tuple( | Assignment | Updates self.command using tuple((max(-limit, min(limit, value)) for value, limit in zip(requested, COMMAND_LIMITS, strict=True))) | — | tuple, max, min, zip | WalkIO.receive_command |
| 76 |                 max(-limit, min(limit, value)) | API call | Invokes max with -limit, min(limit, value) | — | max | WalkIO.receive_command |
| 77 |                 for value, limit in zip(requested, COMMAND_LIMITS, strict=True) | API call | Invokes zip with requested, COMMAND_LIMITS | — | zip | WalkIO.receive_command |
| 78 |             ) | Statement or continuation | Contributes ) to the enclosing expression or block | — | Adjacent lines | WalkIO.receive_command |
| 79 |             self.received_at = time.monotonic() | Assignment | Updates self.received_at using time.monotonic() | Record source or arrival time according to the named clock | time.monotonic | WalkIO.receive_command |
| 80 |  | Blank line | Separates adjoining blocks | — | — | WalkIO |
| 81 |     def current_command(self): | Function declaration | Defines current_command(self); body runs on invocation | — | Caller or registered executor callback | WalkIO.current_command |
| 82 |         if time.monotonic() - self.received_at &gt; WATCHDOG_SECONDS: | Condition or loop | Evaluates time.monotonic() - self.received_at &gt; WATCHDOG_SECONDS before executing the block | Predicate / bound test | Guarded body | WalkIO.current_command |
| 83 |             return STOP_COMMAND | Return | Exits with STOP_COMMAND | — | Calling function or service transport | WalkIO.current_command |
| 84 |         return self.command | Return | Exits with self.command | — | Calling function or service transport | WalkIO.current_command |
| 85 |  | Blank line | Separates adjoining blocks | — | — | WalkIO |
| 86 |     def publish_pose(self, data): | Function declaration | Defines publish_pose(self, data); body runs on invocation | — | Caller or registered executor callback | WalkIO.publish_pose |
| 87 |         msg = Odometry() | Assignment | Updates msg using Odometry() | — | Odometry | WalkIO.publish_pose |
| 88 |         msg.header.stamp = self.get_clock().now().to_msg() | Assignment | Updates msg.header.stamp using self.get_clock().now().to_msg() | Record source or arrival time according to the named clock | self.get_clock().now().to_msg, self.get_clock().now, self.get_clock | WalkIO.publish_pose |
| 89 |         msg.header.frame_id = "t2_mujoco_odom" | Assignment | Updates msg.header.frame_id using 't2_mujoco_odom' | — | Enclosing state | WalkIO.publish_pose |
| 90 |         msg.child_frame_id = "t2_mujoco_base_link" | Assignment | Updates msg.child_frame_id using 't2_mujoco_base_link' | — | Enclosing state | WalkIO.publish_pose |
| 91 |         position, orientation = msg.pose.pose.position, msg.pose.pose.orientation | Assignment | Updates (position, orientation) using (msg.pose.pose.position, msg.pose.pose.orientation) | — | Enclosing state | WalkIO.publish_pose |
| 92 |         position.x, position.y, position.z = map(float, data.qpos[:3]) | Assignment | Updates (position.x, position.y, position.z) using map(float, data.qpos[:3]) | — | map | WalkIO.publish_pose |
| 93 |         orientation.w, orientation.x, orientation.y, orientation.z = map(float, data.qpos[3:7]) | Assignment | Updates (orientation.w, orientation.x, orientation.y, orientation.z) using map(float, data.qpos[3:7]) | — | map | WalkIO.publish_pose |
| 94 |         # MuJoCo's free-joint translation velocity is in the world frame. | Directive/comment | # MuJoCo's free-joint translation velocity is in the world frame. | — | Compiler, interpreter or reader | WalkIO.publish_pose |
| 95 |         trunk_rotation = data.body("trunk").xmat.reshape(3, 3) | Assignment | Updates trunk_rotation using data.body('trunk').xmat.reshape(3, 3) | — | data.body('trunk').xmat.reshape, data.body | WalkIO.publish_pose |
| 96 |         linear = trunk_rotation.T @ data.qvel[:3] | Assignment | Updates linear using trunk_rotation.T @ data.qvel[:3] | — | Enclosing state | WalkIO.publish_pose |
| 97 |         msg.twist.twist.linear.x, msg.twist.twist.linear.y, msg.twist.twist.linear.z = map(float, linear) | Assignment | Updates (msg.twist.twist.linear.x, msg.twist.twist.linear.y, msg.twist.twist.linear.z) using map(float, linear) | — | map | WalkIO.publish_pose |
| 98 |         msg.twist.twist.angular.x, msg.twist.twist.angular.y, msg.twist.twist.angular.z = map(float, data.qvel[3:6]) | Assignment | Updates (msg.twist.twist.angular.x, msg.twist.twist.angular.y, msg.twist.twist.angular.z) using map(float, data.qvel[3:6]) | — | map | WalkIO.publish_pose |
| 99 |         self.odometry.publish(msg) | API call | Submits the populated message to the configured writer | — | self.odometry.publish | WalkIO.publish_pose |
| 100 |  | Blank line | Separates adjoining blocks | — | — | Module / file scope |
| 101 |  | Blank line | Separates adjoining blocks | — | — | Module / file scope |
| 102 | def phase_result(label, start, end): | Function declaration | Defines phase_result(label, start, end); body runs on invocation | — | Caller or registered executor callback | phase_result |
| 103 |     def yaw(pose): | Function declaration | Defines yaw(pose); body runs on invocation | — | Caller or registered executor callback | phase_result.yaw |
| 104 |         w, x, y, z = pose[3:7] | Assignment | Updates (w, x, y, z) using pose[3:7] | — | Enclosing state | phase_result.yaw |
| 105 |         return math.atan2(2 * (w * z + x * y), 1 - 2 * (y*y + z*z)) | Return | Exits with math.atan2(2 * (w * z + x * y), 1 - 2 * (y * y + z * z)) | — | Calling function or service transport | phase_result.yaw |
| 106 |  | Blank line | Separates adjoining blocks | — | — | phase_result |
| 107 |     distance = np.linalg.norm(end[:2] - start[:2]) | Assignment | Updates distance using np.linalg.norm(end[:2] - start[:2]) | — | np.linalg.norm | phase_result |
| 108 |     rotation = math.degrees(math.remainder(yaw(end) - yaw(start), math.tau)) | Assignment | Updates rotation using math.degrees(math.remainder(yaw(end) - yaw(start), math.tau)) | — | math.degrees, math.remainder, yaw, yaw | phase_result |
| 109 |     print(f"{label} finished. Travel {distance:.2f} m, yaw change {rotation:.1f}°.", flush=True) | API call | Invokes print with f'{label} finished. Travel {distance:.2f} m, yaw change {rotation:.1f}°.' | — | print | phase_result |
| 110 |  | Blank line | Separates adjoining blocks | — | — | Module / file scope |
| 111 |  | Blank line | Separates adjoining blocks | — | — | Module / file scope |
| 112 | @contextmanager | Statement or continuation | Contributes @contextmanager to the enclosing expression or block | — | Adjacent lines | Module / file scope |
| 113 | def walking_viewer(model, data): | Function declaration | Defines walking_viewer(model, data); body runs on invocation | — | Caller or registered executor callback | walking_viewer |
| 114 |     before = set(threading.enumerate()) | Assignment | Updates before using set(threading.enumerate()) | — | set, threading.enumerate | walking_viewer |
| 115 |     viewer = mujoco.viewer.launch_passive(model, data, show_left_ui=False, show_right_ui=False) | Assignment | Updates viewer using mujoco.viewer.launch_passive(model, data, show_left_ui=False, show_right_ui=False) | — | mujoco.viewer.launch_passive | walking_viewer |
| 116 |     # MuJoCo's passive handle requests closure asynchronously on Linux. | Directive/comment | # MuJoCo's passive handle requests closure asynchronously on Linux. | — | Compiler, interpreter or reader | walking_viewer |
| 117 |     # Let the render thread finish before Python runs GLFW's exit handler. | Directive/comment | # Let the render thread finish before Python runs GLFW's exit handler. | — | Compiler, interpreter or reader | walking_viewer |
| 118 |     threads = [ | Assignment | Updates threads using [thread for thread in threading.enumerate() if thread not in before and thread.name.endswith('(_launch_internal)')] | — | threading.enumerate, thread.name.endswith | walking_viewer |
| 119 |         thread for thread in threading.enumerate() | API call | Invokes threading.enumerate with the configured arguments | — | threading.enumerate | walking_viewer |
| 120 |         if thread not in before and thread.name.endswith("(_launch_internal)") | API call | Invokes thread.name.endswith with '(_launch_internal)' | — | thread.name.endswith | walking_viewer |
| 121 |     ] | Statement or continuation | Contributes ] to the enclosing expression or block | — | Adjacent lines | walking_viewer |
| 122 |     try: | Statement or continuation | Contributes try: to the enclosing expression or block | — | Adjacent lines | walking_viewer |
| 123 |         yield viewer | Statement or continuation | Contributes yield viewer to the enclosing expression or block | — | Adjacent lines | walking_viewer |
| 124 |     finally: | Statement or continuation | Contributes finally: to the enclosing expression or block | — | Adjacent lines | walking_viewer |
| 125 |         viewer.close() | API call | Invokes viewer.close with the configured arguments | — | viewer.close | walking_viewer |
| 126 |         for thread in threads: | Iteration | Binds thread from threads | Ordered iteration | Loop body | walking_viewer |
| 127 |             thread.join() | API call | Invokes thread.join with the configured arguments | — | thread.join | walking_viewer |
| 128 |  | Blank line | Separates adjoining blocks | — | — | Module / file scope |
| 129 |  | Blank line | Separates adjoining blocks | — | — | Module / file scope |
| 130 | def run(args): | Function declaration | Defines run(args); body runs on invocation | — | Caller or registered executor callback | run |
| 131 |     torch.set_num_threads(1) | API call | Invokes torch.set_num_threads with 1 | — | torch.set_num_threads | run |
| 132 |     controller = WalkController(T2WalkTaskCfg()) | Assignment | Updates controller using WalkController(T2WalkTaskCfg()) | — | WalkController, T2WalkTaskCfg | run |
| 133 |     controller.verify_model_order() | API call | Invokes controller.verify_model_order with the configured arguments | — | controller.verify_model_order | run |
| 134 |     model, data = controller.mj_model, controller.mj_data | Assignment | Updates (model, data) using (controller.mj_model, controller.mj_data) | — | Enclosing state | run |
| 135 |     controller.update_state() | API call | Invokes controller.update_state with the configured arguments | — | controller.update_state | run |
| 136 |     controller.start() | API call | Invokes controller.start with the configured arguments | — | controller.start | run |
| 137 |  | Blank line | Separates adjoining blocks | — | — | run |
| 138 |     with ExitStack() as stack: | Statement or continuation | Contributes with ExitStack() as stack: to the enclosing expression or block | — | Adjacent lines | run |
| 139 |         stack.callback(controller.stop) | API call | Invokes stack.callback with controller.stop | — | stack.callback | run |
| 140 |         ros = None | Assignment | Updates ros using None | — | Enclosing state | run |
| 141 |         if args.ros: | Condition or loop | Evaluates args.ros before executing the block | Predicate / bound test | Guarded body | run |
| 142 |             stack.enter_context(rclpy.init(args=[])) | API call | Invokes stack.enter_context with rclpy.init(args=[]) | — | stack.enter_context | run |
| 143 |             ros = WalkIO() | Assignment | Updates ros using WalkIO() | — | WalkIO | run |
| 144 |             stack.callback(ros.destroy_node) | API call | Invokes stack.callback with ros.destroy_node | — | stack.callback | run |
| 145 |             print(f"Send simulated velocity commands on {COMMAND_TOPIC}.", flush=True) | API call | Invokes print with f'Send simulated velocity commands on {COMMAND_TOPIC}.' | — | print | run |
| 146 |  | Blank line | Separates adjoining blocks | — | — | run |
| 147 |         viewer = None | Assignment | Updates viewer using None | — | Enclosing state | run |
| 148 |         if not args.headless: | Condition or loop | Evaluates not args.headless before executing the block | Predicate / bound test | Guarded body | run |
| 149 |             viewer = stack.enter_context(walking_viewer(model, data)) | Assignment | Updates viewer using stack.enter_context(walking_viewer(model, data)) | — | stack.enter_context, walking_viewer | run |
| 150 |             with viewer.lock(): | Statement or continuation | Contributes with viewer.lock(): to the enclosing expression or block | — | Adjacent lines | run |
| 151 |                 viewer.cam.distance = 3.5 | Assignment | Updates viewer.cam.distance using 3.5 | — | Enclosing state | run |
| 152 |                 viewer.cam.elevation = -20 | Assignment | Updates viewer.cam.elevation using -20 | — | Enclosing state | run |
| 153 |                 viewer.cam.azimuth = 120 | Assignment | Updates viewer.cam.azimuth using 120 | — | Enclosing state | run |
| 154 |  | Blank line | Separates adjoining blocks | — | — | run |
| 155 |         next_step = time.monotonic() | Assignment | Updates next_step using time.monotonic() | Record source or arrival time according to the named clock | time.monotonic | run |
| 156 |         phase_start = data.qpos[:7].copy() | Assignment | Updates phase_start using data.qpos[:7].copy() | — | data.qpos[:7].copy | run |
| 157 |         phase_index, phase_steps = 0, 0 | Assignment | Updates (phase_index, phase_steps) using (0, 0) | — | Enclosing state | run |
| 158 |         period = controller.cfg.policy_dt | Assignment | Updates period using controller.cfg.policy_dt | — | Enclosing state | run |
| 159 |         while ros is None or rclpy.ok(): | Condition or loop | Evaluates ros is None or rclpy.ok() before executing the block | Predicate / bound test | Guarded body | run |
| 160 |             if viewer is not None and not viewer.is_running(): | Condition or loop | Evaluates viewer is not None and (not viewer.is_running()) before executing the block | Predicate / bound test | Guarded body | run |
| 161 |                 return | Return | Exits with None | — | Calling function or service transport | run |
| 162 |             if ros is not None: | Condition or loop | Evaluates ros is not None before executing the block | Predicate / bound test | Guarded body | run |
| 163 |                 rclpy.spin_once(ros, timeout_sec=0) | API call | Invokes rclpy.spin_once with ros | — | rclpy.spin_once | run |
| 164 |                 command = ros.current_command() | Assignment | Updates command using ros.current_command() | — | ros.current_command | run |
| 165 |             elif phase_index == len(DEMO): | Condition or loop | Evaluates phase_index == len(DEMO) before executing the block | Predicate / bound test | Guarded body | run |
| 166 |                 if viewer is None: | Condition or loop | Evaluates viewer is None before executing the block | Predicate / bound test | Guarded body | run |
| 167 |                     return | Return | Exits with None | — | Calling function or service transport | run |
| 168 |                 command = STOP_COMMAND | Assignment | Updates command using STOP_COMMAND | — | Enclosing state | run |
| 169 |             else: | Statement or continuation | Contributes else: to the enclosing expression or block | — | Adjacent lines | run |
| 170 |                 label, seconds, command = DEMO[phase_index] | Assignment | Updates (label, seconds, command) using DEMO[phase_index] | — | Enclosing state | run |
| 171 |  | Blank line | Separates adjoining blocks | — | — | run |
| 172 |             with viewer.lock() if viewer is not None else nullcontext(): | Statement or continuation | Contributes with viewer.lock() if viewer is not None else nullcontext(): to the enclosing expression or block | — | Adjacent lines | run |
| 173 |                 controller.step(command) | API call | Invokes controller.step with command | — | controller.step | run |
| 174 |                 if viewer is not None: | Condition or loop | Evaluates viewer is not None before executing the block | Predicate / bound test | Guarded body | run |
| 175 |                     viewer.cam.lookat[:] = data.qpos[:3] | Assignment | Updates viewer.cam.lookat[:] using data.qpos[:3] | — | Enclosing state | run |
| 176 |             if ros is not None: | Condition or loop | Evaluates ros is not None before executing the block | Predicate / bound test | Guarded body | run |
| 177 |                 ros.publish_pose(data) | API call | Invokes ros.publish_pose with data | — | ros.publish_pose | run |
| 178 |             elif phase_index &lt; len(DEMO): | Condition or loop | Evaluates phase_index &lt; len(DEMO) before executing the block | Predicate / bound test | Guarded body | run |
| 179 |                 phase_steps += 1 | Assignment | Updates phase_steps using 1 | — | Enclosing state | run |
| 180 |                 if phase_steps &gt;= round(seconds / period): | Condition or loop | Evaluates phase_steps &gt;= round(seconds / period) before executing the block | Predicate / bound test | Guarded body | run |
| 181 |                     phase_result(label, phase_start, data.qpos) | API call | Invokes phase_result with label, phase_start, data.qpos | — | phase_result | run |
| 182 |                     phase_start = data.qpos[:7].copy() | Assignment | Updates phase_start using data.qpos[:7].copy() | — | data.qpos[:7].copy | run |
| 183 |                     phase_steps = 0 | Assignment | Updates phase_steps using 0 | — | Enclosing state | run |
| 184 |                     phase_index += 1 | Assignment | Updates phase_index using 1 | — | Enclosing state | run |
| 185 |                     if phase_index == len(DEMO) and viewer is not None: | Condition or loop | Evaluates phase_index == len(DEMO) and viewer is not None before executing the block | Predicate / bound test | Guarded body | run |
| 186 |                         print("Demo complete. Close the MuJoCo window to exit.", flush=True) | API call | Invokes print with 'Demo complete. Close the MuJoCo window to exit.' | — | print | run |
| 187 |             if viewer is not None: | Condition or loop | Evaluates viewer is not None before executing the block | Predicate / bound test | Guarded body | run |
| 188 |                 viewer.sync() | API call | Invokes viewer.sync with the configured arguments | — | viewer.sync | run |
| 189 |             if viewer is not None or ros is not None: | Condition or loop | Evaluates viewer is not None or ros is not None before executing the block | Predicate / bound test | Guarded body | run |
| 190 |                 next_step = max(next_step + period, time.monotonic()) | Assignment | Updates next_step using max(next_step + period, time.monotonic()) | Record source or arrival time according to the named clock | max, time.monotonic | run |
| 191 |                 time.sleep(max(0.0, next_step - time.monotonic())) | API call | Invokes time.sleep with max(0.0, next_step - time.monotonic()) | — | time.sleep | run |
| 192 |  | Blank line | Separates adjoining blocks | — | — | Module / file scope |
| 193 |  | Blank line | Separates adjoining blocks | — | — | Module / file scope |
| 194 | def main(): | Function declaration | Defines main(); body runs on invocation | — | Caller or registered executor callback | main |
| 195 |     parser = argparse.ArgumentParser(description=__doc__) | Assignment | Updates parser using argparse.ArgumentParser(description=__doc__) | — | argparse.ArgumentParser | main |
| 196 |     parser.add_argument("--headless", action="store_true", help="Run without the MuJoCo window.") | API call | Invokes parser.add_argument with '--headless' | — | parser.add_argument | main |
| 197 |     parser.add_argument("--ros", action="store_true", help="Accept ROS velocity commands and publish simulated odometry.") | API call | Invokes parser.add_argument with '--ros' | — | parser.add_argument | main |
| 198 |     try: | Statement or continuation | Contributes try: to the enclosing expression or block | — | Adjacent lines | main |
| 199 |         run(parser.parse_args()) | API call | Invokes run with parser.parse_args() | — | run | main |
| 200 |     except (KeyboardInterrupt, rclpy.executors.ExternalShutdownException): | Statement or continuation | Contributes except (KeyboardInterrupt, rclpy.executors.ExternalShutdownException): to the enclosing expression or block | — | Adjacent lines | main |
| 201 |         pass | Statement or continuation | Contributes pass to the enclosing expression or block | — | Adjacent lines | main |
| 202 |  | Blank line | Separates adjoining blocks | — | — | Module / file scope |
| 203 |  | Blank line | Separates adjoining blocks | — | — | Module / file scope |
| 204 | if __name__ == "__main__": | Condition or loop | Evaluates __name__ == '__main__' before executing the block | Predicate / bound test | Guarded body | Module / file scope |
| 205 |     main() | API call | Invokes main with the configured arguments | — | main | Module / file scope |

## Definitions

| Definition | Line | Parameters or bases | Statically visible calls |
| --- | ---: | --- | --- |
| WalkController | 36 | MujocoController | list, self.update_state, self.policy_step, RuntimeError, math.isclose, self.ctrl_step, model.joint, range, int, self.mj_model.joint |
| update_vel_command | 39 | self |  |
| verify_model_order | 42 | self | list, RuntimeError, math.isclose, model.joint, range, int |
| step | 52 | self, command, *, head_yaw=None | self.update_state, self.policy_step, self.ctrl_step, RuntimeError, self.mj_model.joint |
| WalkIO | 64 | Node | super().__init__, self.create_subscription, self.create_publisher, all, Odometry, self.get_clock().now().to_msg, map, data.body('trunk').xmat.reshape, self.odometry.publish, tuple, time.mono |
| __init__ | 65 | self | super().__init__, self.create_subscription, self.create_publisher, super |
| receive_command | 72 | self, msg | all, tuple, time.monotonic, math.isfinite, max, min, zip |
| current_command | 81 | self | time.monotonic |
| publish_pose | 86 | self, data | Odometry, self.get_clock().now().to_msg, map, data.body('trunk').xmat.reshape, self.odometry.publish, self.get_clock().now, data.body, self.get_clock |
| phase_result | 102 | label, start, end | np.linalg.norm, math.degrees, print, math.atan2, math.remainder, yaw |
| yaw | 103 | pose | math.atan2 |
| walking_viewer | 113 | model, data | set, mujoco.viewer.launch_passive, threading.enumerate, viewer.close, thread.join, thread.name.endswith |
| run | 130 | args | torch.set_num_threads, WalkController, controller.verify_model_order, controller.update_state, controller.start, T2WalkTaskCfg, ExitStack, stack.callback, time.monotonic, data.qpos[:7].copy, |
| main | 194 |  | argparse.ArgumentParser, parser.add_argument, run, parser.parse_args |
