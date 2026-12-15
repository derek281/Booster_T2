# Source atlas · Part 2

[Complete project analysis](../../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md) · [Section 10 index](../10_source_atlas.md) · [Previous part](part_001.md) · [Next part](part_003.md)

<a id="f-9aa517a900a300"></a>

#### 10.51 Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/fake_camera_node.py

- Package and format booster_t2_perception · python · mode depends on caller. 167 lines.
- Role fake camera node — ROS 2 node, interface, configuration or launch support.
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by [Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/extended_camera_node.py](part_001.md#f-3a0d821d99c92f).
- Definitions FakeCameraNode L13, main L147, __init__ L15, publisher_parameters L43, generate_image L48, publish_image L127.

**Original source with line numbers**

```python
    1  import math
    2  
    3  import rclpy
    4  import cv2
    5  import numpy as np
    6  
    7  from rclpy.node import Node
    8  from rclpy.qos import qos_profile_sensor_data
    9  from sensor_msgs.msg import Image
   10  from cv_bridge import CvBridge
   11  
   12  
   13  class FakeCameraNode(Node):
   14  
   15      def __init__(self, *, qos=qos_profile_sensor_data):
   16          super().__init__("fake_camera_node")
   17  
   18          self.fps, self.topic, self.frame_id = self.publisher_parameters()
   19          if not math.isfinite(self.fps) or self.fps <= 0:
   20              raise ValueError("fps must be greater than zero")
   21  
   22          self.width = 640
   23          self.height = 480
   24          self.frame_count = 0
   25  
   26          self.bridge = CvBridge()
   27  
   28          self.publisher = self.create_publisher(
   29              Image,
   30              self.topic,
   31              qos
   32          )
   33  
   34          self.timer = self.create_timer(
   35              1.0 / self.fps,
   36              self.publish_image
   37          )
   38  
   39          self.get_logger().info(
   40              f"Fake camera started: {self.topic}"
   41          )
   42  
   43      def publisher_parameters(self):
   44          fps = self.declare_parameter("fps", 10.0).value
   45          topic = self.declare_parameter("image_topic", "/camera/image_raw").value
   46          return fps, topic, "camera_optical_frame"
   47  
   48      def generate_image(self):
   49  
   50          image = np.full(
   51              (self.height, self.width, 3),
   52              230,
   53              dtype=np.uint8
   54          )
   55  
   56          cv2.rectangle(
   57              image, (0, 0), (640, 48),
   58              (73, 54, 36), -1
   59          )
   60  
   61          cv2.rectangle(
   62              image, (30, 80), (610, 290),
   63              (255, 255, 255), -1
   64          )
   65  
   66          texts = [
   67              ("BOOSTER T2 - VIRTUAL CAMERA", 20, 32),
   68              ("INDUSTRIAL EQUIPMENT", 50, 120),
   69              ("MODEL: T2-001", 50, 165),
   70              ("VOLTAGE: 48V", 50, 205),
   71              ("SERIAL: 20260001", 50, 245),
   72          ]
   73  
   74          for text, x, y in texts:
   75  
   76              color = (255, 255, 255) if y == 32 else (0, 0, 0)
   77  
   78              cv2.putText(
   79                  image,
   80                  text,
   81                  (x, y),
   82                  cv2.FONT_HERSHEY_SIMPLEX,
   83                  0.8,
   84                  color,
   85                  2,
   86                  cv2.LINE_AA
   87              )
   88  
   89          cv2.rectangle(
   90              image, (50, 320), (150, 405),
   91              (255, 0, 0), -1
   92          )
   93  
   94          cv2.circle(
   95              image, (320, 363), 45,
   96              (0, 180, 0), -1
   97          )
   98  
   99          cv2.rectangle(
  100              image, (490, 320), (590, 405),
  101              (0, 0, 255), -1
  102          )
  103  
  104          cv2.rectangle(
  105              image, (0, 440), (640, 480),
  106              (73, 54, 36), -1
  107          )
  108  
  109          status = (
  110              f"FRAME: {self.frame_count:06d} | "
  111              f"640x480 | {self.fps:g} FPS"
  112          )
  113  
  114          cv2.putText(
  115              image,
  116              status,
  117              (20, 466),
  118              cv2.FONT_HERSHEY_SIMPLEX,
  119              0.6,
  120              (255, 255, 255),
  121              1,
  122              cv2.LINE_AA
  123          )
  124  
  125          return image
  126  
  127      def publish_image(self):
  128  
  129          image = self.generate_image()
  130  
  131          message = self.bridge.cv2_to_imgmsg(
  132              image,
  133              encoding="bgr8"
  134          )
  135  
  136          message.header.stamp = (
  137              self.get_clock().now().to_msg()
  138          )
  139  
  140          message.header.frame_id = self.frame_id
  141  
  142          self.publisher.publish(message)
  143  
  144          self.frame_count += 1
  145  
  146  
  147  def main(args=None):
  148  
  149      rclpy.init(args=args)
  150  
  151      node = FakeCameraNode()
  152  
  153      try:
  154          rclpy.spin(node)
  155  
  156      except KeyboardInterrupt:
  157          pass
  158  
  159      finally:
  160          node.destroy_node()
  161  
  162          if rclpy.ok():
  163              rclpy.shutdown()
  164  
  165  
  166  if __name__ == "__main__":
  167      main()
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | import math | Python import | import math | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | import rclpy | Python import | import rclpy | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 | import cv2 | Python import | import cv2 | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 | import numpy as np | Python import | import numpy as np | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | from rclpy.node import Node | Python import | from rclpy.node import Node | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 | from rclpy.qos import qos_profile_sensor_data | Python import | from rclpy.qos import qos_profile_sensor_data | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 | from sensor_msgs.msg import Image | Python import | from sensor_msgs.msg import Image | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 | from cv_bridge import CvBridge | Python import | from cv_bridge import CvBridge | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | class FakeCameraNode(Node): | Class definition | Binds FakeCameraNode with bases Node. | Class body is evaluated when the definition is reached. | FakeCameraNode |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | def __init__(self, *, qos=qos_profile_sensor_data): | Function definition | Binds __init__ with arguments self, *, qos=qos_profile_sensor_data . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 16 | super().__init__("fake_camera_node") | Function or method call | Applies super().__init__ to 'fake_camera_node'. | Runs when FakeCameraNode.__init__ reaches the expression. | super().__init__ |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | self.fps, self.topic, self.frame_id = self.publisher_parameters() | Assignment / annotation | Updates (self.fps, self.topic, self.frame_id) from self.publisher_parameters(). | Evaluated in FakeCameraNode.__init__; state changes may affect later calls. | (self.fps, self.topic, self.frame_id) |
| 19 | if not math.isfinite(self.fps) or self.fps &lt;= 0: | Conditional | Checks not math.isfinite(self.fps) or self.fps &lt;= 0. | Only the matching branch executes in FakeCameraNode.__init__. | Branch body |
| 20 | raise ValueError("fps must be greater than zero") | Exception | Raises ValueError('fps must be greater than zero'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | self.width = 640 | Assignment / annotation | Updates self.width from 640. | Evaluated in FakeCameraNode.__init__; state changes may affect later calls. | self.width |
| 23 | self.height = 480 | Assignment / annotation | Updates self.height from 480. | Evaluated in FakeCameraNode.__init__; state changes may affect later calls. | self.height |
| 24 | self.frame_count = 0 | Assignment / annotation | Updates self.frame_count from 0. | Evaluated in FakeCameraNode.__init__; state changes may affect later calls. | self.frame_count |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | self.bridge = CvBridge() | Assignment / annotation | Updates self.bridge from CvBridge(). | Evaluated in FakeCameraNode.__init__; state changes may affect later calls. | self.bridge |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | self.publisher = self.create_publisher( | Publisher registration | Registers a writer with the selected message type, topic and QoS. Messages are sent by a separate publish call. | Image, self.topic, qos. Runs in FakeCameraNode.__init__. | self.create_publisher |
| 29 | Image, | Statement / continuation | Contributes Image, to the surrounding expression, declaration or configuration. | Interpreted in FakeCameraNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 30 | self.topic, | Statement / continuation | Contributes self.topic, to the surrounding expression, declaration or configuration. | Interpreted in FakeCameraNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 31 | qos | Statement / continuation | Contributes qos to the surrounding expression, declaration or configuration. | Interpreted in FakeCameraNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 32 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | self.timer = self.create_timer( | Timer registration | Registers repeated execution on the selected clock; the callback runs during executor spinning. | 1.0 / self.fps, self.publish_image. Runs in FakeCameraNode.__init__. | self.create_timer |
| 35 | 1.0 / self.fps, | Statement / continuation | Contributes 1.0 / self.fps, to the surrounding expression, declaration or configuration. | Interpreted in FakeCameraNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 36 | self.publish_image | Statement / continuation | Contributes self.publish_image to the surrounding expression, declaration or configuration. | Interpreted in FakeCameraNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 37 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to f'Fake camera started: {self.topic}'. | Runs when FakeCameraNode.__init__ reaches the expression. | self.get_logger().info |
| 40 | f"Fake camera started: {self.topic}" | Statement / continuation | Contributes f"Fake camera started: {self.topic}" to the surrounding expression, declaration or configuration. | Interpreted in FakeCameraNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 41 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | def publisher_parameters(self): | Function definition | Binds publisher_parameters with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | publisher_parameters |
| 44 | fps = self.declare_parameter("fps", 10.0).value | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'fps', 10.0. Runs in FakeCameraNode.publisher_parameters. | self.declare_parameter |
| 45 | topic = self.declare_parameter("image_topic", "/camera/image_raw").value | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'image_topic', '/camera/image_raw'. Runs in FakeCameraNode.publisher_parameters. | self.declare_parameter |
| 46 | return fps, topic, "camera_optical_frame" | Return | Exits with (fps, topic, 'camera_optical_frame'). | Control and any result return to the caller. | Caller |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | def generate_image(self): | Function definition | Binds generate_image with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | generate_image |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | image = np.full( | Assignment / annotation | Updates image from np.full((self.height, self.width, 3), 230, dtype=np.uint8). | Evaluated in FakeCameraNode.generate_image; state changes may affect later calls. | image |
| 51 | (self.height, self.width, 3), | Statement / continuation | Contributes (self.height, self.width, 3), to the surrounding expression, declaration or configuration. | Interpreted in FakeCameraNode.generate_image; effects depend on adjacent lines. | Enclosing construct |
| 52 | 230, | Statement / continuation | Contributes 230, to the surrounding expression, declaration or configuration. | Interpreted in FakeCameraNode.generate_image; effects depend on adjacent lines. | Enclosing construct |
| 53 | dtype=np.uint8 | Statement / continuation | Contributes dtype=np.uint8 to the surrounding expression, declaration or configuration. | Interpreted in FakeCameraNode.generate_image; effects depend on adjacent lines. | Enclosing construct |
| 54 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 | cv2.rectangle( | Function or method call | Applies cv2.rectangle to image, (0, 0), (640, 48), (73, 54, 36), -1. | Runs when FakeCameraNode.generate_image reaches the expression. | cv2.rectangle |
| 57 | image, (0, 0), (640, 48), | Statement / continuation | Contributes image, (0, 0), (640, 48), to the surrounding expression, declaration or configuration. | Interpreted in FakeCameraNode.generate_image; effects depend on adjacent lines. | Enclosing construct |
| 58 | (73, 54, 36), -1 | Statement / continuation | Contributes (73, 54, 36), -1 to the surrounding expression, declaration or configuration. | Interpreted in FakeCameraNode.generate_image; effects depend on adjacent lines. | Enclosing construct |
| 59 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | cv2.rectangle( | Function or method call | Applies cv2.rectangle to image, (30, 80), (610, 290), (255, 255, 255), -1. | Runs when FakeCameraNode.generate_image reaches the expression. | cv2.rectangle |
| 62 | image, (30, 80), (610, 290), | Statement / continuation | Contributes image, (30, 80), (610, 290), to the surrounding expression, declaration or configuration. | Interpreted in FakeCameraNode.generate_image; effects depend on adjacent lines. | Enclosing construct |
| 63 | (255, 255, 255), -1 | Statement / continuation | Contributes (255, 255, 255), -1 to the surrounding expression, declaration or configuration. | Interpreted in FakeCameraNode.generate_image; effects depend on adjacent lines. | Enclosing construct |
| 64 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | texts = [ | Assignment / annotation | Updates texts from [('BOOSTER T2 - VIRTUAL CAMERA', 20, 32), ('INDUSTRIAL EQUIPMENT', 50, 120), ('MODEL: T2-001', 50, 165), ('VOLTAGE: 48V', 50, 205), ('SERIAL: 20260001', 50, 24…. | Evaluated in FakeCameraNode.generate_image; state changes may affect later calls. | texts |
| 67 | ("BOOSTER T2 - VIRTUAL CAMERA", 20, 32), | Statement / continuation | Contributes ("BOOSTER T2 - VIRTUAL CAMERA", 20, 32), to the surrounding expression, declaration or configuration. | Interpreted in FakeCameraNode.generate_image; effects depend on adjacent lines. | Enclosing construct |
| 68 | ("INDUSTRIAL EQUIPMENT", 50, 120), | Statement / continuation | Contributes ("INDUSTRIAL EQUIPMENT", 50, 120), to the surrounding expression, declaration or configuration. | Interpreted in FakeCameraNode.generate_image; effects depend on adjacent lines. | Enclosing construct |
| 69 | ("MODEL: T2-001", 50, 165), | Statement / continuation | Contributes ("MODEL: T2-001", 50, 165), to the surrounding expression, declaration or configuration. | Interpreted in FakeCameraNode.generate_image; effects depend on adjacent lines. | Enclosing construct |
| 70 | ("VOLTAGE: 48V", 50, 205), | Statement / continuation | Contributes ("VOLTAGE: 48V", 50, 205), to the surrounding expression, declaration or configuration. | Interpreted in FakeCameraNode.generate_image; effects depend on adjacent lines. | Enclosing construct |
| 71 | ("SERIAL: 20260001", 50, 245), | Statement / continuation | Contributes ("SERIAL: 20260001", 50, 245), to the surrounding expression, declaration or configuration. | Interpreted in FakeCameraNode.generate_image; effects depend on adjacent lines. | Enclosing construct |
| 72 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 | for text, x, y in texts: | Iteration | Binds (text, x, y) for members of texts. | Repeats the enclosed operations in FakeCameraNode.generate_image. | Loop body |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 | color = (255, 255, 255) if y == 32 else (0, 0, 0) | Assignment / annotation | Updates color from (255, 255, 255) if y == 32 else (0, 0, 0). | Evaluated in FakeCameraNode.generate_image; state changes may affect later calls. | color |
| 77 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 78 | cv2.putText( | Function or method call | Applies cv2.putText to image, text, (x, y), cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2, cv2.LINE_AA. | Runs when FakeCameraNode.generate_image reaches the expression. | cv2.putText |
| 79 | image, | Statement / continuation | Contributes image, to the surrounding expression, declaration or configuration. | Interpreted in FakeCameraNode.generate_image; effects depend on adjacent lines. | Enclosing construct |
| 80 | text, | Statement / continuation | Contributes text, to the surrounding expression, declaration or configuration. | Interpreted in FakeCameraNode.generate_image; effects depend on adjacent lines. | Enclosing construct |
| 81 | (x, y), | Statement / continuation | Contributes (x, y), to the surrounding expression, declaration or configuration. | Interpreted in FakeCameraNode.generate_image; effects depend on adjacent lines. | Enclosing construct |
| 82 | cv2.FONT_HERSHEY_SIMPLEX, | Statement / continuation | Contributes cv2.FONT_HERSHEY_SIMPLEX, to the surrounding expression, declaration or configuration. | Interpreted in FakeCameraNode.generate_image; effects depend on adjacent lines. | Enclosing construct |
| 83 | 0.8, | Statement / continuation | Contributes 0.8, to the surrounding expression, declaration or configuration. | Interpreted in FakeCameraNode.generate_image; effects depend on adjacent lines. | Enclosing construct |
| 84 | color, | Statement / continuation | Contributes color, to the surrounding expression, declaration or configuration. | Interpreted in FakeCameraNode.generate_image; effects depend on adjacent lines. | Enclosing construct |
| 85 | 2, | Statement / continuation | Contributes 2, to the surrounding expression, declaration or configuration. | Interpreted in FakeCameraNode.generate_image; effects depend on adjacent lines. | Enclosing construct |
| 86 | cv2.LINE_AA | Statement / continuation | Contributes cv2.LINE_AA to the surrounding expression, declaration or configuration. | Interpreted in FakeCameraNode.generate_image; effects depend on adjacent lines. | Enclosing construct |
| 87 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 | cv2.rectangle( | Function or method call | Applies cv2.rectangle to image, (50, 320), (150, 405), (255, 0, 0), -1. | Runs when FakeCameraNode.generate_image reaches the expression. | cv2.rectangle |
| 90 | image, (50, 320), (150, 405), | Statement / continuation | Contributes image, (50, 320), (150, 405), to the surrounding expression, declaration or configuration. | Interpreted in FakeCameraNode.generate_image; effects depend on adjacent lines. | Enclosing construct |
| 91 | (255, 0, 0), -1 | Statement / continuation | Contributes (255, 0, 0), -1 to the surrounding expression, declaration or configuration. | Interpreted in FakeCameraNode.generate_image; effects depend on adjacent lines. | Enclosing construct |
| 92 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 93 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 94 | cv2.circle( | Function or method call | Applies cv2.circle to image, (320, 363), 45, (0, 180, 0), -1. | Runs when FakeCameraNode.generate_image reaches the expression. | cv2.circle |
| 95 | image, (320, 363), 45, | Statement / continuation | Contributes image, (320, 363), 45, to the surrounding expression, declaration or configuration. | Interpreted in FakeCameraNode.generate_image; effects depend on adjacent lines. | Enclosing construct |
| 96 | (0, 180, 0), -1 | Statement / continuation | Contributes (0, 180, 0), -1 to the surrounding expression, declaration or configuration. | Interpreted in FakeCameraNode.generate_image; effects depend on adjacent lines. | Enclosing construct |
| 97 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 98 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 99 | cv2.rectangle( | Function or method call | Applies cv2.rectangle to image, (490, 320), (590, 405), (0, 0, 255), -1. | Runs when FakeCameraNode.generate_image reaches the expression. | cv2.rectangle |
| 100 | image, (490, 320), (590, 405), | Statement / continuation | Contributes image, (490, 320), (590, 405), to the surrounding expression, declaration or configuration. | Interpreted in FakeCameraNode.generate_image; effects depend on adjacent lines. | Enclosing construct |
| 101 | (0, 0, 255), -1 | Statement / continuation | Contributes (0, 0, 255), -1 to the surrounding expression, declaration or configuration. | Interpreted in FakeCameraNode.generate_image; effects depend on adjacent lines. | Enclosing construct |
| 102 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 | cv2.rectangle( | Function or method call | Applies cv2.rectangle to image, (0, 440), (640, 480), (73, 54, 36), -1. | Runs when FakeCameraNode.generate_image reaches the expression. | cv2.rectangle |
| 105 | image, (0, 440), (640, 480), | Statement / continuation | Contributes image, (0, 440), (640, 480), to the surrounding expression, declaration or configuration. | Interpreted in FakeCameraNode.generate_image; effects depend on adjacent lines. | Enclosing construct |
| 106 | (73, 54, 36), -1 | Statement / continuation | Contributes (73, 54, 36), -1 to the surrounding expression, declaration or configuration. | Interpreted in FakeCameraNode.generate_image; effects depend on adjacent lines. | Enclosing construct |
| 107 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 108 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 109 | status = ( | Assignment / annotation | Updates status from f'FRAME: {self.frame_count:06d} \| 640x480 \| {self.fps:g} FPS'. | Evaluated in FakeCameraNode.generate_image; state changes may affect later calls. | status |
| 110 | f"FRAME: {self.frame_count:06d} \| " | Statement / continuation | Contributes f"FRAME: {self.frame_count:06d} \| " to the surrounding expression, declaration or configuration. | Interpreted in FakeCameraNode.generate_image; effects depend on adjacent lines. | Enclosing construct |
| 111 | f"640x480 \| {self.fps:g} FPS" | Statement / continuation | Contributes f"640x480 \| {self.fps:g} FPS" to the surrounding expression, declaration or configuration. | Interpreted in FakeCameraNode.generate_image; effects depend on adjacent lines. | Enclosing construct |
| 112 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 113 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 114 | cv2.putText( | Function or method call | Applies cv2.putText to image, status, (20, 466), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1, cv2.LINE_AA. | Runs when FakeCameraNode.generate_image reaches the expression. | cv2.putText |
| 115 | image, | Statement / continuation | Contributes image, to the surrounding expression, declaration or configuration. | Interpreted in FakeCameraNode.generate_image; effects depend on adjacent lines. | Enclosing construct |
| 116 | status, | Statement / continuation | Contributes status, to the surrounding expression, declaration or configuration. | Interpreted in FakeCameraNode.generate_image; effects depend on adjacent lines. | Enclosing construct |
| 117 | (20, 466), | Statement / continuation | Contributes (20, 466), to the surrounding expression, declaration or configuration. | Interpreted in FakeCameraNode.generate_image; effects depend on adjacent lines. | Enclosing construct |
| 118 | cv2.FONT_HERSHEY_SIMPLEX, | Statement / continuation | Contributes cv2.FONT_HERSHEY_SIMPLEX, to the surrounding expression, declaration or configuration. | Interpreted in FakeCameraNode.generate_image; effects depend on adjacent lines. | Enclosing construct |
| 119 | 0.6, | Statement / continuation | Contributes 0.6, to the surrounding expression, declaration or configuration. | Interpreted in FakeCameraNode.generate_image; effects depend on adjacent lines. | Enclosing construct |
| 120 | (255, 255, 255), | Statement / continuation | Contributes (255, 255, 255), to the surrounding expression, declaration or configuration. | Interpreted in FakeCameraNode.generate_image; effects depend on adjacent lines. | Enclosing construct |
| 121 | 1, | Statement / continuation | Contributes 1, to the surrounding expression, declaration or configuration. | Interpreted in FakeCameraNode.generate_image; effects depend on adjacent lines. | Enclosing construct |
| 122 | cv2.LINE_AA | Statement / continuation | Contributes cv2.LINE_AA to the surrounding expression, declaration or configuration. | Interpreted in FakeCameraNode.generate_image; effects depend on adjacent lines. | Enclosing construct |
| 123 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 124 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 125 | return image | Return | Exits with image. | Control and any result return to the caller. | Caller |
| 126 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 127 | def publish_image(self): | Function definition | Binds publish_image with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | publish_image |
| 128 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 129 | image = self.generate_image() | Assignment / annotation | Updates image from self.generate_image(). | Evaluated in FakeCameraNode.publish_image; state changes may affect later calls. | image |
| 130 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 131 | message = self.bridge.cv2_to_imgmsg( | Assignment / annotation | Updates message from self.bridge.cv2_to_imgmsg(image, encoding='bgr8'). | Evaluated in FakeCameraNode.publish_image; state changes may affect later calls. | message |
| 132 | image, | Statement / continuation | Contributes image, to the surrounding expression, declaration or configuration. | Interpreted in FakeCameraNode.publish_image; effects depend on adjacent lines. | Enclosing construct |
| 133 | encoding="bgr8" | Statement / continuation | Contributes encoding="bgr8" to the surrounding expression, declaration or configuration. | Interpreted in FakeCameraNode.publish_image; effects depend on adjacent lines. | Enclosing construct |
| 134 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 135 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 136 | message.header.stamp = ( | Assignment / annotation | Updates message.header.stamp from self.get_clock().now().to_msg(). | Evaluated in FakeCameraNode.publish_image; state changes may affect later calls. | message.header.stamp |
| 137 | self.get_clock().now().to_msg() | Function or method call | Applies self.get_clock().now().to_msg to the configured arguments. | Runs when FakeCameraNode.publish_image reaches the expression. | self.get_clock().now().to_msg |
| 138 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 139 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 140 | message.header.frame_id = self.frame_id | Assignment / annotation | Updates message.header.frame_id from self.frame_id. | Evaluated in FakeCameraNode.publish_image; state changes may affect later calls. | message.header.frame_id |
| 141 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 142 | self.publisher.publish(message) | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | message. Runs in FakeCameraNode.publish_image. | self.publisher.publish |
| 143 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 144 | self.frame_count += 1 | Assignment / annotation | Updates self.frame_count from 1. | Evaluated in FakeCameraNode.publish_image; state changes may affect later calls. | self.frame_count |
| 145 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 146 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 147 | def main(args=None): | Function definition | Binds main with arguments args=None . | Defines the callable during module or class initialization; body runs on invocation. | main |
| 148 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 149 | rclpy.init(args=args) | Function or method call | Applies rclpy.init to the configured arguments. | Runs when main reaches the expression. | rclpy.init |
| 150 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 151 | node = FakeCameraNode() | Assignment / annotation | Updates node from FakeCameraNode(). | Evaluated in main; state changes may affect later calls. | node |
| 152 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 153 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 154 | rclpy.spin(node) | API call | Invokes rclpy.spin with the resolved arguments. | node. Runs in main. | rclpy.spin |
| 155 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 156 | except KeyboardInterrupt: | Statement / continuation | Contributes except KeyboardInterrupt: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 157 | pass | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 158 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 159 | finally: | Statement / continuation | Contributes finally: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 160 | node.destroy_node() | Function or method call | Applies node.destroy_node to the configured arguments. | Runs when main reaches the expression. | node.destroy_node |
| 161 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 162 | if rclpy.ok(): | Conditional | Checks rclpy.ok(). | Only the matching branch executes in main. | Branch body |
| 163 | rclpy.shutdown() | Function or method call | Applies rclpy.shutdown to the configured arguments. | Runs when main reaches the expression. | rclpy.shutdown |
| 164 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 165 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 166 | if __name__ == "__main__": | Conditional | Checks __name__ == '__main__'. | Only the matching branch executes in module / file scope. | Branch body |
| 167 | main() | Function or method call | Applies main to the configured arguments. | Runs when module / file scope reaches the expression. | main |

<a id="f-d0b71b2894d48c"></a>

#### 10.52 Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/fastener_geometry.py

- Package and format booster_t2_perception · python · mode depends on caller. 87 lines.
- Role Measure and separate visible fastener instances in an RGB-D frame..
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by [Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/fastener_perception_node.py](#f-d48b9ca1a1d619).
- Definitions measure L7, separate L45.

**Original source with line numbers**

```python
    1  """Measure and separate visible fastener instances in an RGB-D frame."""
    2  
    3  import cv2
    4  import numpy as np
    5  
    6  
    7  def measure(mask, depth, intrinsics, depth_tolerance_m):
    8      """Project visible mask dimensions into millimeters and select a surface point."""
    9      rows, columns = np.nonzero(mask)
   10      depths = depth[rows, columns]
   11      valid = np.isfinite(depths) & (depths > 0.0)
   12      if np.count_nonzero(valid) < max(12, len(depths) * 0.60):
   13          return None, None
   14  
   15      distance = float(np.median(depths[valid]))
   16      valid &= np.abs(depths - distance) <= depth_tolerance_m
   17      if np.count_nonzero(valid) < max(12, len(depths) * 0.60):
   18          return None, None
   19  
   20      fx, fy, cx, cy = intrinsics
   21      points = np.column_stack((
   22          (columns - cx) * distance / fx,
   23          (rows - cy) * distance / fy,
   24      )).astype(np.float32)
   25      _, sides, _ = cv2.minAreaRect(points)
   26      width, length = sorted(sides)
   27      if width <= 0.0:
   28          return None, None
   29  
   30      surface = np.zeros_like(mask, dtype=np.uint8)
   31      surface[rows[valid], columns[valid]] = 1
   32      clearance = cv2.distanceTransform(surface, cv2.DIST_L2, cv2.DIST_MASK_PRECISE)
   33      _, radius, _, (u, v) = cv2.minMaxLoc(clearance)
   34      size = {'visible_length_mm': length * 1000.0, 'visible_width_mm': width * 1000.0}
   35      target = None
   36      if radius >= 2.0:
   37          z = float(depth[v, u])
   38          target = {
   39              'pixel_uv': [u, v],
   40              'xyz_m': [(u - cx) * z / fx, (v - cy) * z / fy, z],
   41          }
   42      return size, target
   43  
   44  
   45  def separate(instances, depth, intrinsics, margin_px, depth_tolerance_m):
   46      """Return per-instance geometry, an ID image, and the closest clear candidate."""
   47      labels = np.zeros(depth.shape, dtype=np.uint16)
   48      counts = np.zeros(depth.shape, dtype=np.uint16)
   49      for _, _, mask in instances:
   50          counts += mask
   51      kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * margin_px + 1,) * 2)
   52      results = []
   53      for instance_id, (kind, score, mask) in enumerate(instances, start=1):
   54          labels[mask & (counts == 1)] = instance_id
   55          size, target = measure(mask, depth, intrinsics, depth_tolerance_m)
   56          rows, columns = np.nonzero(mask)
   57          height, width = depth.shape
   58          near_border = (
   59              columns.min() <= margin_px or rows.min() <= margin_px
   60              or columns.max() >= width - 1 - margin_px
   61              or rows.max() >= height - 1 - margin_px
   62          )
   63          nearby = cv2.dilate(mask.astype(np.uint8), kernel).astype(bool)
   64          near_other = np.any(nearby & (counts > mask))
   65          if near_border:
   66              blocked_by = 'image_boundary'
   67          elif near_other:
   68              blocked_by = 'adjacent_or_overlapping_instance'
   69          elif target is None:
   70              blocked_by = 'insufficient_surface_depth'
   71          else:
   72              blocked_by = None
   73          results.append({
   74              'id': instance_id,
   75              'class': kind,
   76              'confidence': score,
   77              'bbox_xyxy': [
   78                  int(columns.min()), int(rows.min()), int(columns.max()) + 1, int(rows.max()) + 1,
   79              ],
   80              'size': size,
   81              'surface_point': target,
   82              'blocked_by': blocked_by,
   83          })
   84  
   85      clear = [part for part in results if part['blocked_by'] is None]
   86      candidate = min(clear, key=lambda part: part['surface_point']['xyz_m'][2], default=None)
   87      return results, labels, candidate['id'] if candidate else None
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Measure and separate visible fastener instances in an RGB-D frame.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | import cv2 | Python import | import cv2 | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 | import numpy as np | Python import | import numpy as np | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | def measure(mask, depth, intrinsics, depth_tolerance_m): | Function definition | Binds measure with arguments mask, depth, intrinsics, depth_tolerance_m . | Defines the callable during module or class initialization; body runs on invocation. | measure |
| 8 | """Project visible mask dimensions into millimeters and select a surface point.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 9 | rows, columns = np.nonzero(mask) | Assignment / annotation | Updates (rows, columns) from np.nonzero(mask). | Evaluated in measure; state changes may affect later calls. | (rows, columns) |
| 10 | depths = depth[rows, columns] | Assignment / annotation | Updates depths from depth[rows, columns]. | Evaluated in measure; state changes may affect later calls. | depths |
| 11 | valid = np.isfinite(depths) & (depths &gt; 0.0) | Assignment / annotation | Updates valid from np.isfinite(depths) & (depths &gt; 0.0). | Evaluated in measure; state changes may affect later calls. | valid |
| 12 | if np.count_nonzero(valid) &lt; max(12, len(depths) * 0.60): | Conditional | Checks np.count_nonzero(valid) &lt; max(12, len(depths) * 0.6). | Only the matching branch executes in measure. | Branch body |
| 13 | return None, None | Return | Exits with (None, None). | Control and any result return to the caller. | Caller |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | distance = float(np.median(depths[valid])) | Assignment / annotation | Updates distance from float(np.median(depths[valid])). | Evaluated in measure; state changes may affect later calls. | distance |
| 16 | valid &= np.abs(depths - distance) &lt;= depth_tolerance_m | Assignment / annotation | Updates valid from np.abs(depths - distance) &lt;= depth_tolerance_m. | Evaluated in measure; state changes may affect later calls. | valid |
| 17 | if np.count_nonzero(valid) &lt; max(12, len(depths) * 0.60): | Conditional | Checks np.count_nonzero(valid) &lt; max(12, len(depths) * 0.6). | Only the matching branch executes in measure. | Branch body |
| 18 | return None, None | Return | Exits with (None, None). | Control and any result return to the caller. | Caller |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | fx, fy, cx, cy = intrinsics | Assignment / annotation | Updates (fx, fy, cx, cy) from intrinsics. | Evaluated in measure; state changes may affect later calls. | (fx, fy, cx, cy) |
| 21 | points = np.column_stack(( | Assignment / annotation | Updates points from np.column_stack(((columns - cx) * distance / fx, (rows - cy) * distance / fy)).astype(np.float32). | Evaluated in measure; state changes may affect later calls. | points |
| 22 | (columns - cx) * distance / fx, | Statement / continuation | Contributes (columns - cx) * distance / fx, to the surrounding expression, declaration or configuration. | Interpreted in measure; effects depend on adjacent lines. | Enclosing construct |
| 23 | (rows - cy) * distance / fy, | Statement / continuation | Contributes (rows - cy) * distance / fy, to the surrounding expression, declaration or configuration. | Interpreted in measure; effects depend on adjacent lines. | Enclosing construct |
| 24 | )).astype(np.float32) | Statement / continuation | Contributes )).astype(np.float32) to the surrounding expression, declaration or configuration. | Interpreted in measure; effects depend on adjacent lines. | Enclosing construct |
| 25 | _, sides, _ = cv2.minAreaRect(points) | Assignment / annotation | Updates (_, sides, _) from cv2.minAreaRect(points). | Evaluated in measure; state changes may affect later calls. | (_, sides, _) |
| 26 | width, length = sorted(sides) | Assignment / annotation | Updates (width, length) from sorted(sides). | Evaluated in measure; state changes may affect later calls. | (width, length) |
| 27 | if width &lt;= 0.0: | Conditional | Checks width &lt;= 0.0. | Only the matching branch executes in measure. | Branch body |
| 28 | return None, None | Return | Exits with (None, None). | Control and any result return to the caller. | Caller |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | surface = np.zeros_like(mask, dtype=np.uint8) | Assignment / annotation | Updates surface from np.zeros_like(mask, dtype=np.uint8). | Evaluated in measure; state changes may affect later calls. | surface |
| 31 | surface[rows[valid], columns[valid]] = 1 | Assignment / annotation | Updates surface[rows[valid], columns[valid]] from 1. | Evaluated in measure; state changes may affect later calls. | surface[rows[valid], columns[valid]] |
| 32 | clearance = cv2.distanceTransform(surface, cv2.DIST_L2, cv2.DIST_MASK_PRECISE) | Assignment / annotation | Updates clearance from cv2.distanceTransform(surface, cv2.DIST_L2, cv2.DIST_MASK_PRECISE). | Evaluated in measure; state changes may affect later calls. | clearance |
| 33 | _, radius, _, (u, v) = cv2.minMaxLoc(clearance) | Assignment / annotation | Updates (_, radius, _, (u, v)) from cv2.minMaxLoc(clearance). | Evaluated in measure; state changes may affect later calls. | (_, radius, _, (u, v)) |
| 34 | size = {'visible_length_mm': length * 1000.0, 'visible_width_mm': width * 1000.0} | Assignment / annotation | Updates size from {'visible_length_mm': length * 1000.0, 'visible_width_mm': width * 1000.0}. | Evaluated in measure; state changes may affect later calls. | size |
| 35 | target = None | Assignment / annotation | Updates target from None. | Evaluated in measure; state changes may affect later calls. | target |
| 36 | if radius &gt;= 2.0: | Conditional | Checks radius &gt;= 2.0. | Only the matching branch executes in measure. | Branch body |
| 37 | z = float(depth[v, u]) | Assignment / annotation | Updates z from float(depth[v, u]). | Evaluated in measure; state changes may affect later calls. | z |
| 38 | target = { | Assignment / annotation | Updates target from {'pixel_uv': [u, v], 'xyz_m': [(u - cx) * z / fx, (v - cy) * z / fy, z]}. | Evaluated in measure; state changes may affect later calls. | target |
| 39 | 'pixel_uv': [u, v], | Statement / continuation | Contributes 'pixel_uv': [u, v], to the surrounding expression, declaration or configuration. | Interpreted in measure; effects depend on adjacent lines. | Enclosing construct |
| 40 | 'xyz_m': [(u - cx) * z / fx, (v - cy) * z / fy, z], | Statement / continuation | Contributes 'xyz_m': [(u - cx) * z / fx, (v - cy) * z / fy, z], to the surrounding expression, declaration or configuration. | Interpreted in measure; effects depend on adjacent lines. | Enclosing construct |
| 41 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 | return size, target | Return | Exits with (size, target). | Control and any result return to the caller. | Caller |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | def separate(instances, depth, intrinsics, margin_px, depth_tolerance_m): | Function definition | Binds separate with arguments instances, depth, intrinsics, margin_px, depth_tolerance_m . | Defines the callable during module or class initialization; body runs on invocation. | separate |
| 46 | """Return per-instance geometry, an ID image, and the closest clear candidate.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 47 | labels = np.zeros(depth.shape, dtype=np.uint16) | Assignment / annotation | Updates labels from np.zeros(depth.shape, dtype=np.uint16). | Evaluated in separate; state changes may affect later calls. | labels |
| 48 | counts = np.zeros(depth.shape, dtype=np.uint16) | Assignment / annotation | Updates counts from np.zeros(depth.shape, dtype=np.uint16). | Evaluated in separate; state changes may affect later calls. | counts |
| 49 | for _, _, mask in instances: | Iteration | Binds (_, _, mask) for members of instances. | Repeats the enclosed operations in separate. | Loop body |
| 50 | counts += mask | Assignment / annotation | Updates counts from mask. | Evaluated in separate; state changes may affect later calls. | counts |
| 51 | kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * margin_px + 1,) * 2) | Assignment / annotation | Updates kernel from cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * margin_px + 1,) * 2). | Evaluated in separate; state changes may affect later calls. | kernel |
| 52 | results = [] | Assignment / annotation | Updates results from []. | Evaluated in separate; state changes may affect later calls. | results |
| 53 | for instance_id, (kind, score, mask) in enumerate(instances, start=1): | Iteration | Binds (instance_id, (kind, score, mask)) for members of enumerate(instances, start=1). | Repeats the enclosed operations in separate. | Loop body |
| 54 | labels[mask & (counts == 1)] = instance_id | Assignment / annotation | Updates labels[mask & (counts == 1)] from instance_id. | Evaluated in separate; state changes may affect later calls. | labels[mask & (counts == 1)] |
| 55 | size, target = measure(mask, depth, intrinsics, depth_tolerance_m) | Assignment / annotation | Updates (size, target) from measure(mask, depth, intrinsics, depth_tolerance_m). | Evaluated in separate; state changes may affect later calls. | (size, target) |
| 56 | rows, columns = np.nonzero(mask) | Assignment / annotation | Updates (rows, columns) from np.nonzero(mask). | Evaluated in separate; state changes may affect later calls. | (rows, columns) |
| 57 | height, width = depth.shape | Assignment / annotation | Updates (height, width) from depth.shape. | Evaluated in separate; state changes may affect later calls. | (height, width) |
| 58 | near_border = ( | Assignment / annotation | Updates near_border from columns.min() &lt;= margin_px or rows.min() &lt;= margin_px or columns.max() &gt;= width - 1 - margin_px or (rows.max() &gt;= height - 1 - margin_px). | Evaluated in separate; state changes may affect later calls. | near_border |
| 59 | columns.min() &lt;= margin_px or rows.min() &lt;= margin_px | Function or method call | Applies columns.min to the configured arguments. | Runs when separate reaches the expression. | columns.min |
| 60 | or columns.max() &gt;= width - 1 - margin_px | Function or method call | Applies columns.max to the configured arguments. | Runs when separate reaches the expression. | columns.max |
| 61 | or rows.max() &gt;= height - 1 - margin_px | Function or method call | Applies rows.max to the configured arguments. | Runs when separate reaches the expression. | rows.max |
| 62 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 63 | nearby = cv2.dilate(mask.astype(np.uint8), kernel).astype(bool) | Assignment / annotation | Updates nearby from cv2.dilate(mask.astype(np.uint8), kernel).astype(bool). | Evaluated in separate; state changes may affect later calls. | nearby |
| 64 | near_other = np.any(nearby & (counts &gt; mask)) | Assignment / annotation | Updates near_other from np.any(nearby & (counts &gt; mask)). | Evaluated in separate; state changes may affect later calls. | near_other |
| 65 | if near_border: | Conditional | Checks near_border. | Only the matching branch executes in separate. | Branch body |
| 66 | blocked_by = 'image_boundary' | Assignment / annotation | Updates blocked_by from 'image_boundary'. | Evaluated in separate; state changes may affect later calls. | blocked_by |
| 67 | elif near_other: | Conditional | Checks near_other. | Only the matching branch executes in separate. | Branch body |
| 68 | blocked_by = 'adjacent_or_overlapping_instance' | Assignment / annotation | Updates blocked_by from 'adjacent_or_overlapping_instance'. | Evaluated in separate; state changes may affect later calls. | blocked_by |
| 69 | elif target is None: | Conditional | Checks target is None. | Only the matching branch executes in separate. | Branch body |
| 70 | blocked_by = 'insufficient_surface_depth' | Assignment / annotation | Updates blocked_by from 'insufficient_surface_depth'. | Evaluated in separate; state changes may affect later calls. | blocked_by |
| 71 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in separate; effects depend on adjacent lines. | Enclosing construct |
| 72 | blocked_by = None | Assignment / annotation | Updates blocked_by from None. | Evaluated in separate; state changes may affect later calls. | blocked_by |
| 73 | results.append({ | Function or method call | Applies results.append to {'id': instance_id, 'class': kind, 'confidence': score, 'bbox_xyxy': [int(columns.min()), int(rows.min()), int(columns.max()) + 1, int(rows.max(…. | Runs when separate reaches the expression. | results.append |
| 74 | 'id': instance_id, | Statement / continuation | Contributes 'id': instance_id, to the surrounding expression, declaration or configuration. | Interpreted in separate; effects depend on adjacent lines. | Enclosing construct |
| 75 | 'class': kind, | Statement / continuation | Contributes 'class': kind, to the surrounding expression, declaration or configuration. | Interpreted in separate; effects depend on adjacent lines. | Enclosing construct |
| 76 | 'confidence': score, | Statement / continuation | Contributes 'confidence': score, to the surrounding expression, declaration or configuration. | Interpreted in separate; effects depend on adjacent lines. | Enclosing construct |
| 77 | 'bbox_xyxy': [ | Statement / continuation | Contributes 'bbox_xyxy': [ to the surrounding expression, declaration or configuration. | Interpreted in separate; effects depend on adjacent lines. | Enclosing construct |
| 78 | int(columns.min()), int(rows.min()), int(columns.max()) + 1, int(rows.max()) + 1, | Function or method call | Applies int to columns.min(). | Runs when separate reaches the expression. | int |
| 79 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 80 | 'size': size, | Statement / continuation | Contributes 'size': size, to the surrounding expression, declaration or configuration. | Interpreted in separate; effects depend on adjacent lines. | Enclosing construct |
| 81 | 'surface_point': target, | Statement / continuation | Contributes 'surface_point': target, to the surrounding expression, declaration or configuration. | Interpreted in separate; effects depend on adjacent lines. | Enclosing construct |
| 82 | 'blocked_by': blocked_by, | Statement / continuation | Contributes 'blocked_by': blocked_by, to the surrounding expression, declaration or configuration. | Interpreted in separate; effects depend on adjacent lines. | Enclosing construct |
| 83 | }) | Statement / continuation | Contributes }) to the surrounding expression, declaration or configuration. | Interpreted in separate; effects depend on adjacent lines. | Enclosing construct |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 | clear = [part for part in results if part['blocked_by'] is None] | Assignment / annotation | Updates clear from [part for part in results if part['blocked_by'] is None]. | Evaluated in separate; state changes may affect later calls. | clear |
| 86 | candidate = min(clear, key=lambda part: part['surface_point']['xyz_m'][2], default=None) | Assignment / annotation | Updates candidate from min(clear, key=lambda part: part['surface_point']['xyz_m'][2], default=None). | Evaluated in separate; state changes may affect later calls. | candidate |
| 87 | return results, labels, candidate['id'] if candidate else None | Return | Exits with (results, labels, candidate['id'] if candidate else None). | Control and any result return to the caller. | Caller |

<a id="f-d48b9ca1a1d619"></a>

#### 10.53 Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/fastener_perception_node.py

- Package and format booster_t2_perception · python · mode depends on caller. 180 lines.
- Role Recognize and measure bolt, nut, and washer instances from RGB-D images..
- Entry Python import / console entry point if registered.
- References [Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/fastener_geometry.py](#f-d0b71b2894d48c).
- Referenced by No incoming static filename match.
- Definitions FastenerPerceptionNode L25, main L166, configure L28, load_model L61, on_camera_info L88, infer L92, on_images L113.

**Original source with line numbers**

```python
    1  """Recognize and measure bolt, nut, and washer instances from RGB-D images."""
    2  
    3  import json
    4  import math
    5  from pathlib import Path
    6  
    7  import cv2
    8  from cv_bridge import CvBridge, CvBridgeError
    9  from message_filters import ApproximateTimeSynchronizer, Subscriber
   10  import numpy as np
   11  import rclpy
   12  from rclpy.node import Node
   13  from rclpy.qos import QoSProfile, ReliabilityPolicy
   14  from sensor_msgs.msg import CameraInfo, Image
   15  from std_msgs.msg import String
   16  
   17  from .fastener_geometry import separate
   18  
   19  
   20  PROMPTS = ('bolt', 'hex nut', 'flat washer')
   21  KINDS = ('bolt', 'nut', 'washer')
   22  LABELS = dict(zip(PROMPTS, KINDS)) | {kind: kind for kind in KINDS}
   23  
   24  
   25  class FastenerPerceptionNode(Node):
   26      """Publish an instance image and metric measurements for a fastener pile."""
   27  
   28      def configure(self):
   29          """Load a local segmentation model and connect the ROS topics."""
   30          color = self.declare_parameter('image_topic', '/boostercamera/head/rgb').value
   31          depth = self.declare_parameter('depth_topic', '/boostercamera/head/depth').value
   32          info = self.declare_parameter(
   33              'camera_info_topic', '/boostercamera/head/rgb/camera_info',
   34          ).value
   35          weights = self.declare_parameter('model_path', '').value
   36          embeddings = self.declare_parameter('prompt_embeddings', '').value
   37          self.device = self.declare_parameter('device', 'cpu').value
   38          self.image_size = self.declare_parameter('image_size', 768).value
   39          self.confidence = self.declare_parameter('confidence', 0.20).value
   40          self.margin = self.declare_parameter('clearance_px', 4).value
   41          self.depth_tolerance = self.declare_parameter('depth_tolerance_m', 0.010).value
   42          if (
   43              not 0.0 < self.confidence <= 1.0 or self.image_size < 32
   44              or self.margin < 0 or not math.isfinite(self.depth_tolerance)
   45              or self.depth_tolerance <= 0.0
   46          ):
   47              raise ValueError('Invalid confidence, image size, clearance, or depth tolerance.')
   48          self.model = self.load_model(weights, embeddings)
   49          self.bridge = CvBridge()
   50          self.calibration = None
   51          self.results = self.create_publisher(String, '/perception/fasteners/results', 10)
   52          self.labels = self.create_publisher(Image, '/perception/fasteners/instances', 10)
   53          qos = QoSProfile(depth=5, reliability=ReliabilityPolicy.BEST_EFFORT)
   54          self.create_subscription(CameraInfo, info, self.on_camera_info, qos)
   55          self.color_sub = Subscriber(self, Image, color, qos_profile=qos)
   56          self.depth_sub = Subscriber(self, Image, depth, qos_profile=qos)
   57          self.sync = ApproximateTimeSynchronizer([self.color_sub, self.depth_sub], 5, 0.03)
   58          self.sync.registerCallback(self.on_images)
   59          self.get_logger().info(f'Fastener perception ready. Color: {color}. Depth: {depth}.')
   60  
   61      def load_model(self, weights, embeddings):
   62          """Load a trained segmenter or YOLOE with prepared fastener prompts."""
   63          from ultralytics import YOLO, YOLOE
   64  
   65          model_path = Path(weights).expanduser()
   66          if not model_path.is_file():
   67              raise ValueError(f'Set model_path to a local segmentation checkpoint: {model_path}')
   68          if embeddings:
   69              import torch
   70  
   71              model = YOLOE(str(model_path))
   72              prompts = np.load(Path(embeddings).expanduser(), allow_pickle=False)
   73              if (
   74                  not isinstance(prompts, np.ndarray) or prompts.shape != (1, len(PROMPTS), 512)
   75                  or prompts.dtype != np.float32 or not np.isfinite(prompts).all()
   76              ):
   77                  raise ValueError('Prompt embeddings need a finite tensor for all three classes.')
   78              model.set_classes(list(PROMPTS), torch.from_numpy(prompts))
   79          else:
   80              model = YOLO(str(model_path))
   81          if model.task != 'segment':
   82              raise ValueError('The fastener model must produce instance masks.')
   83          classes = {LABELS.get(name.strip().lower()) for name in model.names.values()}
   84          if not set(KINDS) <= classes:
   85              raise ValueError('The model must recognize bolt, nut, and washer.')
   86          return model
   87  
   88      def on_camera_info(self, message):
   89          """Keep the active color camera calibration."""
   90          self.calibration = message
   91  
   92      def infer(self, image):
   93          """Return masks in color image coordinates."""
   94          result = self.model.predict(
   95              image, device=self.device, imgsz=self.image_size, conf=self.confidence,
   96              retina_masks=True, verbose=False,
   97          )[0]
   98          if result.masks is None or result.boxes is None:
   99              return []
  100          masks = result.masks.data.cpu().numpy()
  101          if masks.shape[1:] != image.shape[:2]:
  102              raise ValueError('Segmentation masks do not match the input image.')
  103          detections = []
  104          for class_id, confidence, mask in zip(
  105              result.boxes.cls.cpu().tolist(), result.boxes.conf.cpu().tolist(), masks,
  106          ):
  107              label = LABELS.get(result.names[int(class_id)].strip().lower())
  108              binary = mask > 0.5
  109              if label is not None and np.count_nonzero(binary) >= 12:
  110                  detections.append((label, confidence, binary))
  111          return detections
  112  
  113      def on_images(self, color, depth):
  114          """Publish measurements and masks with the color optical frame header."""
  115          info = self.calibration
  116          dimensions = (color.width, color.height)
  117          frame = color.header.frame_id
  118          if (
  119              info is None or not frame or info.header.frame_id != frame
  120              or depth.header.frame_id != frame
  121              or (depth.width, depth.height) != dimensions
  122              or (info.width, info.height) != dimensions
  123          ):
  124              self.get_logger().warning(
  125                  'Waiting for aligned RGB-D and matching color CameraInfo.',
  126                  throttle_duration_sec=5.0,
  127              )
  128              return
  129  
  130          fx, fy, cx, cy = (info.p[index] for index in (0, 5, 2, 6))
  131          if not all(math.isfinite(x) for x in (fx, fy, cx, cy)) or min(fx, fy) <= 0:
  132              self.get_logger().warning(
  133                  'CameraInfo needs a valid rectified projection matrix.',
  134                  throttle_duration_sec=5.0,
  135              )
  136              return
  137          try:
  138              image = self.bridge.imgmsg_to_cv2(color, desired_encoding='bgr8')
  139              if depth.encoding not in ('16UC1', '32FC1'):
  140                  raise ValueError('Depth encoding must be 16UC1 (mm) or 32FC1 (m).')
  141              meters = self.bridge.imgmsg_to_cv2(depth, desired_encoding='passthrough')
  142              if depth.encoding == '16UC1':
  143                  meters = meters.astype(np.float32) * 0.001
  144              parts, labels, candidate = separate(
  145                  self.infer(image), meters, (fx, fy, cx, cy), self.margin, self.depth_tolerance,
  146              )
  147              stamp = color.header.stamp
  148              payload = {
  149                  'schema': 1,
  150                  'header': {
  151                      'frame_id': frame, 'stamp': {'sec': stamp.sec, 'nanosec': stamp.nanosec},
  152                  },
  153                  'parts': parts,
  154                  'candidate_id': candidate,
  155              }
  156              label_image = self.bridge.cv2_to_imgmsg(labels, encoding='16UC1')
  157              label_image.header = color.header
  158              self.results.publish(String(data=json.dumps(payload, allow_nan=False)))
  159              self.labels.publish(label_image)
  160          except (CvBridgeError, cv2.error, ValueError, RuntimeError) as error:
  161              self.get_logger().error(
  162                  f'Fastener perception failed: {error}', throttle_duration_sec=5.0,
  163              )
  164  
  165  
  166  def main(args=None):
  167      """Run fastener perception."""
  168      with rclpy.init(args=args):
  169          node = FastenerPerceptionNode('fastener_perception_node')
  170          try:
  171              try:
  172                  node.configure()
  173              except (ImportError, OSError, ValueError, RuntimeError) as error:
  174                  node.get_logger().error(f'Could not start fastener perception: {error}')
  175                  return 1
  176              rclpy.spin(node)
  177          except (KeyboardInterrupt, rclpy.executors.ExternalShutdownException):
  178              pass
  179          finally:
  180              node.destroy_node()
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Recognize and measure bolt, nut, and washer instances from RGB-D images.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | import json | Python import | import json | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 | import math | Python import | import math | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | import cv2 | Python import | import cv2 | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 | from cv_bridge import CvBridge, CvBridgeError | Python import | from cv_bridge import CvBridge, CvBridgeError | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 | from message_filters import ApproximateTimeSynchronizer, Subscriber | Python import | from message_filters import ApproximateTimeSynchronizer, Subscriber | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 | import numpy as np | Python import | import numpy as np | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 | import rclpy | Python import | import rclpy | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 | from rclpy.node import Node | Python import | from rclpy.node import Node | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 | from rclpy.qos import QoSProfile, ReliabilityPolicy | Python import | from rclpy.qos import QoSProfile, ReliabilityPolicy | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 | from sensor_msgs.msg import CameraInfo, Image | Python import | from sensor_msgs.msg import CameraInfo, Image | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 | from std_msgs.msg import String | Python import | from std_msgs.msg import String | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | from .fastener_geometry import separate | Python import | from .fastener_geometry import separate | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | PROMPTS = ('bolt', 'hex nut', 'flat washer') | Assignment / annotation | Updates PROMPTS from ('bolt', 'hex nut', 'flat washer'). | Evaluated in module / file scope; state changes may affect later calls. | PROMPTS |
| 21 | KINDS = ('bolt', 'nut', 'washer') | Assignment / annotation | Updates KINDS from ('bolt', 'nut', 'washer'). | Evaluated in module / file scope; state changes may affect later calls. | KINDS |
| 22 | LABELS = dict(zip(PROMPTS, KINDS)) \| {kind: kind for kind in KINDS} | Assignment / annotation | Updates LABELS from dict(zip(PROMPTS, KINDS)) \| {kind: kind for kind in KINDS}. | Evaluated in module / file scope; state changes may affect later calls. | LABELS |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | class FastenerPerceptionNode(Node): | Class definition | Binds FastenerPerceptionNode with bases Node. | Class body is evaluated when the definition is reached. | FastenerPerceptionNode |
| 26 | """Publish an instance image and metric measurements for a fastener pile.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | def configure(self): | Function definition | Binds configure with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | configure |
| 29 | """Load a local segmentation model and connect the ROS topics.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 30 | color = self.declare_parameter('image_topic', '/boostercamera/head/rgb').value | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'image_topic', '/boostercamera/head/rgb'. Runs in FastenerPerceptionNode.configure. | self.declare_parameter |
| 31 | depth = self.declare_parameter('depth_topic', '/boostercamera/head/depth').value | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'depth_topic', '/boostercamera/head/depth'. Runs in FastenerPerceptionNode.configure. | self.declare_parameter |
| 32 | info = self.declare_parameter( | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'camera_info_topic', '/boostercamera/head/rgb/camera_info'. Runs in FastenerPerceptionNode.configure. | self.declare_parameter |
| 33 | 'camera_info_topic', '/boostercamera/head/rgb/camera_info', | Statement / continuation | Contributes 'camera_info_topic', '/boostercamera/head/rgb/camera_info', to the surrounding expression, declaration or configuration. | Interpreted in FastenerPerceptionNode.configure; effects depend on adjacent lines. | Enclosing construct |
| 34 | ).value | Statement / continuation | Contributes ).value to the surrounding expression, declaration or configuration. | Interpreted in FastenerPerceptionNode.configure; effects depend on adjacent lines. | Enclosing construct |
| 35 | weights = self.declare_parameter('model_path', '').value | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'model_path', ''. Runs in FastenerPerceptionNode.configure. | self.declare_parameter |
| 36 | embeddings = self.declare_parameter('prompt_embeddings', '').value | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'prompt_embeddings', ''. Runs in FastenerPerceptionNode.configure. | self.declare_parameter |
| 37 | self.device = self.declare_parameter('device', 'cpu').value | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'device', 'cpu'. Runs in FastenerPerceptionNode.configure. | self.declare_parameter |
| 38 | self.image_size = self.declare_parameter('image_size', 768).value | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'image_size', 768. Runs in FastenerPerceptionNode.configure. | self.declare_parameter |
| 39 | self.confidence = self.declare_parameter('confidence', 0.20).value | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'confidence', 0.2. Runs in FastenerPerceptionNode.configure. | self.declare_parameter |
| 40 | self.margin = self.declare_parameter('clearance_px', 4).value | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'clearance_px', 4. Runs in FastenerPerceptionNode.configure. | self.declare_parameter |
| 41 | self.depth_tolerance = self.declare_parameter('depth_tolerance_m', 0.010).value | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'depth_tolerance_m', 0.01. Runs in FastenerPerceptionNode.configure. | self.declare_parameter |
| 42 | if ( | Conditional | Checks not 0.0 &lt; self.confidence &lt;= 1.0 or self.image_size &lt; 32 or self.margin &lt; 0 or (not math.isfinite(self.depth_tolerance)) or (self.depth_tolerance &lt;= 0.0). | Only the matching branch executes in FastenerPerceptionNode.configure. | Branch body |
| 43 | not 0.0 &lt; self.confidence &lt;= 1.0 or self.image_size &lt; 32 | Statement / continuation | Contributes not 0.0 &lt; self.confidence &lt;= 1.0 or self.image_size &lt; 32 to the surrounding expression, declaration or configuration. | Interpreted in FastenerPerceptionNode.configure; effects depend on adjacent lines. | Enclosing construct |
| 44 | or self.margin &lt; 0 or not math.isfinite(self.depth_tolerance) | Function or method call | Applies math.isfinite to self.depth_tolerance. | Runs when FastenerPerceptionNode.configure reaches the expression. | math.isfinite |
| 45 | or self.depth_tolerance &lt;= 0.0 | Statement / continuation | Contributes or self.depth_tolerance &lt;= 0.0 to the surrounding expression, declaration or configuration. | Interpreted in FastenerPerceptionNode.configure; effects depend on adjacent lines. | Enclosing construct |
| 46 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in FastenerPerceptionNode.configure; effects depend on adjacent lines. | Enclosing construct |
| 47 | raise ValueError('Invalid confidence, image size, clearance, or depth tolerance.') | Exception | Raises ValueError('Invalid confidence, image size, clearance, or depth tolerance.'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 48 | self.model = self.load_model(weights, embeddings) | Assignment / annotation | Updates self.model from self.load_model(weights, embeddings). | Evaluated in FastenerPerceptionNode.configure; state changes may affect later calls. | self.model |
| 49 | self.bridge = CvBridge() | Assignment / annotation | Updates self.bridge from CvBridge(). | Evaluated in FastenerPerceptionNode.configure; state changes may affect later calls. | self.bridge |
| 50 | self.calibration = None | Assignment / annotation | Updates self.calibration from None. | Evaluated in FastenerPerceptionNode.configure; state changes may affect later calls. | self.calibration |
| 51 | self.results = self.create_publisher(String, '/perception/fasteners/results', 10) | Publisher registration | Registers a writer with the selected message type, topic and QoS. Messages are sent by a separate publish call. | String, '/perception/fasteners/results', 10. Runs in FastenerPerceptionNode.configure. | self.create_publisher |
| 52 | self.labels = self.create_publisher(Image, '/perception/fasteners/instances', 10) | Publisher registration | Registers a writer with the selected message type, topic and QoS. Messages are sent by a separate publish call. | Image, '/perception/fasteners/instances', 10. Runs in FastenerPerceptionNode.configure. | self.create_publisher |
| 53 | qos = QoSProfile(depth=5, reliability=ReliabilityPolicy.BEST_EFFORT) | Assignment / annotation | Updates qos from QoSProfile(depth=5, reliability=ReliabilityPolicy.BEST_EFFORT). | Evaluated in FastenerPerceptionNode.configure; state changes may affect later calls. | qos |
| 54 | self.create_subscription(CameraInfo, info, self.on_camera_info, qos) | Subscription registration | Registers a reader and hands compatible received messages to the configured callback. | CameraInfo, info, self.on_camera_info, qos. Runs in FastenerPerceptionNode.configure. | self.create_subscription |
| 55 | self.color_sub = Subscriber(self, Image, color, qos_profile=qos) | API call | Invokes Subscriber with the resolved arguments. | self, Image, color, qos_profile=qos. Runs in FastenerPerceptionNode.configure. | Subscriber |
| 56 | self.depth_sub = Subscriber(self, Image, depth, qos_profile=qos) | API call | Invokes Subscriber with the resolved arguments. | self, Image, depth, qos_profile=qos. Runs in FastenerPerceptionNode.configure. | Subscriber |
| 57 | self.sync = ApproximateTimeSynchronizer([self.color_sub, self.depth_sub], 5, 0.03) | API call | Invokes ApproximateTimeSynchronizer with the resolved arguments. | [self.color_sub, self.depth_sub], 5, 0.03. Runs in FastenerPerceptionNode.configure. | ApproximateTimeSynchronizer |
| 58 | self.sync.registerCallback(self.on_images) | API call | Invokes self.sync.registerCallback with the resolved arguments. | self.on_images. Runs in FastenerPerceptionNode.configure. | self.sync.registerCallback |
| 59 | self.get_logger().info(f'Fastener perception ready. Color: {color}. Depth: {depth}.') | Function or method call | Applies self.get_logger().info to f'Fastener perception ready. Color: {color}. Depth: {depth}.'. | Runs when FastenerPerceptionNode.configure reaches the expression. | self.get_logger().info |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | def load_model(self, weights, embeddings): | Function definition | Binds load_model with arguments self, weights, embeddings . | Defines the callable during module or class initialization; body runs on invocation. | load_model |
| 62 | """Load a trained segmenter or YOLOE with prepared fastener prompts.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 63 | from ultralytics import YOLO, YOLOE | Python import | from ultralytics import YOLO, YOLOE | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 | model_path = Path(weights).expanduser() | Assignment / annotation | Updates model_path from Path(weights).expanduser(). | Evaluated in FastenerPerceptionNode.load_model; state changes may affect later calls. | model_path |
| 66 | if not model_path.is_file(): | Conditional | Checks not model_path.is_file(). | Only the matching branch executes in FastenerPerceptionNode.load_model. | Branch body |
| 67 | raise ValueError(f'Set model_path to a local segmentation checkpoint: {model_path}') | Exception | Raises ValueError(f'Set model_path to a local segmentation checkpoint: {model_path}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 68 | if embeddings: | Conditional | Checks embeddings. | Only the matching branch executes in FastenerPerceptionNode.load_model. | Branch body |
| 69 | import torch | Python import | import torch | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | model = YOLOE(str(model_path)) | Assignment / annotation | Updates model from YOLOE(str(model_path)). | Evaluated in FastenerPerceptionNode.load_model; state changes may affect later calls. | model |
| 72 | prompts = np.load(Path(embeddings).expanduser(), allow_pickle=False) | Assignment / annotation | Updates prompts from np.load(Path(embeddings).expanduser(), allow_pickle=False). | Evaluated in FastenerPerceptionNode.load_model; state changes may affect later calls. | prompts |
| 73 | if ( | Conditional | Checks not isinstance(prompts, np.ndarray) or prompts.shape != (1, len(PROMPTS), 512) or prompts.dtype != np.float32 or (not np.isfinite(prompts).all()). | Only the matching branch executes in FastenerPerceptionNode.load_model. | Branch body |
| 74 | not isinstance(prompts, np.ndarray) or prompts.shape != (1, len(PROMPTS), 512) | Function or method call | Applies isinstance to prompts, np.ndarray. | Runs when FastenerPerceptionNode.load_model reaches the expression. | isinstance |
| 75 | or prompts.dtype != np.float32 or not np.isfinite(prompts).all() | Function or method call | Applies np.isfinite(prompts).all to the configured arguments. | Runs when FastenerPerceptionNode.load_model reaches the expression. | np.isfinite(prompts).all |
| 76 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in FastenerPerceptionNode.load_model; effects depend on adjacent lines. | Enclosing construct |
| 77 | raise ValueError('Prompt embeddings need a finite tensor for all three classes.') | Exception | Raises ValueError('Prompt embeddings need a finite tensor for all three classes.'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 78 | model.set_classes(list(PROMPTS), torch.from_numpy(prompts)) | Function or method call | Applies model.set_classes to list(PROMPTS), torch.from_numpy(prompts). | Runs when FastenerPerceptionNode.load_model reaches the expression. | model.set_classes |
| 79 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in FastenerPerceptionNode.load_model; effects depend on adjacent lines. | Enclosing construct |
| 80 | model = YOLO(str(model_path)) | Assignment / annotation | Updates model from YOLO(str(model_path)). | Evaluated in FastenerPerceptionNode.load_model; state changes may affect later calls. | model |
| 81 | if model.task != 'segment': | Conditional | Checks model.task != 'segment'. | Only the matching branch executes in FastenerPerceptionNode.load_model. | Branch body |
| 82 | raise ValueError('The fastener model must produce instance masks.') | Exception | Raises ValueError('The fastener model must produce instance masks.'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 83 | classes = {LABELS.get(name.strip().lower()) for name in model.names.values()} | Assignment / annotation | Updates classes from {LABELS.get(name.strip().lower()) for name in model.names.values()}. | Evaluated in FastenerPerceptionNode.load_model; state changes may affect later calls. | classes |
| 84 | if not set(KINDS) &lt;= classes: | Conditional | Checks not set(KINDS) &lt;= classes. | Only the matching branch executes in FastenerPerceptionNode.load_model. | Branch body |
| 85 | raise ValueError('The model must recognize bolt, nut, and washer.') | Exception | Raises ValueError('The model must recognize bolt, nut, and washer.'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 86 | return model | Return | Exits with model. | Control and any result return to the caller. | Caller |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 88 | def on_camera_info(self, message): | Function definition | Binds on_camera_info with arguments self, message . | Defines the callable during module or class initialization; body runs on invocation. | on_camera_info |
| 89 | """Keep the active color camera calibration.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 90 | self.calibration = message | Assignment / annotation | Updates self.calibration from message. | Evaluated in FastenerPerceptionNode.on_camera_info; state changes may affect later calls. | self.calibration |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 | def infer(self, image): | Function definition | Binds infer with arguments self, image . | Defines the callable during module or class initialization; body runs on invocation. | infer |
| 93 | """Return masks in color image coordinates.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 94 | result = self.model.predict( | Assignment / annotation | Updates result from self.model.predict(image, device=self.device, imgsz=self.image_size, conf=self.confidence, retina_masks=True, verbose=False)[0]. | Evaluated in FastenerPerceptionNode.infer; state changes may affect later calls. | result |
| 95 | image, device=self.device, imgsz=self.image_size, conf=self.confidence, | Statement / continuation | Contributes image, device=self.device, imgsz=self.image_size, conf=self.confidence, to the surrounding expression, declaration or configuration. | Interpreted in FastenerPerceptionNode.infer; effects depend on adjacent lines. | Enclosing construct |
| 96 | retina_masks=True, verbose=False, | Statement / continuation | Contributes retina_masks=True, verbose=False, to the surrounding expression, declaration or configuration. | Interpreted in FastenerPerceptionNode.infer; effects depend on adjacent lines. | Enclosing construct |
| 97 | )[0] | Statement / continuation | Contributes )[0] to the surrounding expression, declaration or configuration. | Interpreted in FastenerPerceptionNode.infer; effects depend on adjacent lines. | Enclosing construct |
| 98 | if result.masks is None or result.boxes is None: | Conditional | Checks result.masks is None or result.boxes is None. | Only the matching branch executes in FastenerPerceptionNode.infer. | Branch body |
| 99 | return [] | Return | Exits with []. | Control and any result return to the caller. | Caller |
| 100 | masks = result.masks.data.cpu().numpy() | Assignment / annotation | Updates masks from result.masks.data.cpu().numpy(). | Evaluated in FastenerPerceptionNode.infer; state changes may affect later calls. | masks |
| 101 | if masks.shape[1:] != image.shape[:2]: | Conditional | Checks masks.shape[1:] != image.shape[:2]. | Only the matching branch executes in FastenerPerceptionNode.infer. | Branch body |
| 102 | raise ValueError('Segmentation masks do not match the input image.') | Exception | Raises ValueError('Segmentation masks do not match the input image.'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 103 | detections = [] | Assignment / annotation | Updates detections from []. | Evaluated in FastenerPerceptionNode.infer; state changes may affect later calls. | detections |
| 104 | for class_id, confidence, mask in zip( | Iteration | Binds (class_id, confidence, mask) for members of zip(result.boxes.cls.cpu().tolist(), result.boxes.conf.cpu().tolist(), masks). | Repeats the enclosed operations in FastenerPerceptionNode.infer. | Loop body |
| 105 | result.boxes.cls.cpu().tolist(), result.boxes.conf.cpu().tolist(), masks, | Function or method call | Applies result.boxes.cls.cpu().tolist to the configured arguments. | Runs when FastenerPerceptionNode.infer reaches the expression. | result.boxes.cls.cpu().tolist |
| 106 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in FastenerPerceptionNode.infer; effects depend on adjacent lines. | Enclosing construct |
| 107 | label = LABELS.get(result.names[int(class_id)].strip().lower()) | Assignment / annotation | Updates label from LABELS.get(result.names[int(class_id)].strip().lower()). | Evaluated in FastenerPerceptionNode.infer; state changes may affect later calls. | label |
| 108 | binary = mask &gt; 0.5 | Assignment / annotation | Updates binary from mask &gt; 0.5. | Evaluated in FastenerPerceptionNode.infer; state changes may affect later calls. | binary |
| 109 | if label is not None and np.count_nonzero(binary) &gt;= 12: | Conditional | Checks label is not None and np.count_nonzero(binary) &gt;= 12. | Only the matching branch executes in FastenerPerceptionNode.infer. | Branch body |
| 110 | detections.append((label, confidence, binary)) | Function or method call | Applies detections.append to (label, confidence, binary). | Runs when FastenerPerceptionNode.infer reaches the expression. | detections.append |
| 111 | return detections | Return | Exits with detections. | Control and any result return to the caller. | Caller |
| 112 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 113 | def on_images(self, color, depth): | Function definition | Binds on_images with arguments self, color, depth . | Defines the callable during module or class initialization; body runs on invocation. | on_images |
| 114 | """Publish measurements and masks with the color optical frame header.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 115 | info = self.calibration | Assignment / annotation | Updates info from self.calibration. | Evaluated in FastenerPerceptionNode.on_images; state changes may affect later calls. | info |
| 116 | dimensions = (color.width, color.height) | Assignment / annotation | Updates dimensions from (color.width, color.height). | Evaluated in FastenerPerceptionNode.on_images; state changes may affect later calls. | dimensions |
| 117 | frame = color.header.frame_id | Assignment / annotation | Updates frame from color.header.frame_id. | Evaluated in FastenerPerceptionNode.on_images; state changes may affect later calls. | frame |
| 118 | if ( | Conditional | Checks info is None or not frame or info.header.frame_id != frame or (depth.header.frame_id != frame) or ((depth.width, depth.height) != dimensions) or ((info.width, …. | Only the matching branch executes in FastenerPerceptionNode.on_images. | Branch body |
| 119 | info is None or not frame or info.header.frame_id != frame | Statement / continuation | Contributes info is None or not frame or info.header.frame_id != frame to the surrounding expression, declaration or configuration. | Interpreted in FastenerPerceptionNode.on_images; effects depend on adjacent lines. | Enclosing construct |
| 120 | or depth.header.frame_id != frame | Statement / continuation | Contributes or depth.header.frame_id != frame to the surrounding expression, declaration or configuration. | Interpreted in FastenerPerceptionNode.on_images; effects depend on adjacent lines. | Enclosing construct |
| 121 | or (depth.width, depth.height) != dimensions | Statement / continuation | Contributes or (depth.width, depth.height) != dimensions to the surrounding expression, declaration or configuration. | Interpreted in FastenerPerceptionNode.on_images; effects depend on adjacent lines. | Enclosing construct |
| 122 | or (info.width, info.height) != dimensions | Statement / continuation | Contributes or (info.width, info.height) != dimensions to the surrounding expression, declaration or configuration. | Interpreted in FastenerPerceptionNode.on_images; effects depend on adjacent lines. | Enclosing construct |
| 123 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in FastenerPerceptionNode.on_images; effects depend on adjacent lines. | Enclosing construct |
| 124 | self.get_logger().warning( | Function or method call | Applies self.get_logger().warning to 'Waiting for aligned RGB-D and matching color CameraInfo.'. | Runs when FastenerPerceptionNode.on_images reaches the expression. | self.get_logger().warning |
| 125 | 'Waiting for aligned RGB-D and matching color CameraInfo.', | Statement / continuation | Contributes 'Waiting for aligned RGB-D and matching color CameraInfo.', to the surrounding expression, declaration or configuration. | Interpreted in FastenerPerceptionNode.on_images; effects depend on adjacent lines. | Enclosing construct |
| 126 | throttle_duration_sec=5.0, | Statement / continuation | Contributes throttle_duration_sec=5.0, to the surrounding expression, declaration or configuration. | Interpreted in FastenerPerceptionNode.on_images; effects depend on adjacent lines. | Enclosing construct |
| 127 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 128 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 129 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 130 | fx, fy, cx, cy = (info.p[index] for index in (0, 5, 2, 6)) | Assignment / annotation | Updates (fx, fy, cx, cy) from (info.p[index] for index in (0, 5, 2, 6)). | Evaluated in FastenerPerceptionNode.on_images; state changes may affect later calls. | (fx, fy, cx, cy) |
| 131 | if not all(math.isfinite(x) for x in (fx, fy, cx, cy)) or min(fx, fy) &lt;= 0: | Conditional | Checks not all((math.isfinite(x) for x in (fx, fy, cx, cy))) or min(fx, fy) &lt;= 0. | Only the matching branch executes in FastenerPerceptionNode.on_images. | Branch body |
| 132 | self.get_logger().warning( | Function or method call | Applies self.get_logger().warning to 'CameraInfo needs a valid rectified projection matrix.'. | Runs when FastenerPerceptionNode.on_images reaches the expression. | self.get_logger().warning |
| 133 | 'CameraInfo needs a valid rectified projection matrix.', | Statement / continuation | Contributes 'CameraInfo needs a valid rectified projection matrix.', to the surrounding expression, declaration or configuration. | Interpreted in FastenerPerceptionNode.on_images; effects depend on adjacent lines. | Enclosing construct |
| 134 | throttle_duration_sec=5.0, | Statement / continuation | Contributes throttle_duration_sec=5.0, to the surrounding expression, declaration or configuration. | Interpreted in FastenerPerceptionNode.on_images; effects depend on adjacent lines. | Enclosing construct |
| 135 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 136 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 137 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in FastenerPerceptionNode.on_images; effects depend on adjacent lines. | Enclosing construct |
| 138 | image = self.bridge.imgmsg_to_cv2(color, desired_encoding='bgr8') | Assignment / annotation | Updates image from self.bridge.imgmsg_to_cv2(color, desired_encoding='bgr8'). | Evaluated in FastenerPerceptionNode.on_images; state changes may affect later calls. | image |
| 139 | if depth.encoding not in ('16UC1', '32FC1'): | Conditional | Checks depth.encoding not in ('16UC1', '32FC1'). | Only the matching branch executes in FastenerPerceptionNode.on_images. | Branch body |
| 140 | raise ValueError('Depth encoding must be 16UC1 (mm) or 32FC1 (m).') | Exception | Raises ValueError('Depth encoding must be 16UC1 (mm) or 32FC1 (m).'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 141 | meters = self.bridge.imgmsg_to_cv2(depth, desired_encoding='passthrough') | Assignment / annotation | Updates meters from self.bridge.imgmsg_to_cv2(depth, desired_encoding='passthrough'). | Evaluated in FastenerPerceptionNode.on_images; state changes may affect later calls. | meters |
| 142 | if depth.encoding == '16UC1': | Conditional | Checks depth.encoding == '16UC1'. | Only the matching branch executes in FastenerPerceptionNode.on_images. | Branch body |
| 143 | meters = meters.astype(np.float32) * 0.001 | Assignment / annotation | Updates meters from meters.astype(np.float32) * 0.001. | Evaluated in FastenerPerceptionNode.on_images; state changes may affect later calls. | meters |
| 144 | parts, labels, candidate = separate( | Assignment / annotation | Updates (parts, labels, candidate) from separate(self.infer(image), meters, (fx, fy, cx, cy), self.margin, self.depth_tolerance). | Evaluated in FastenerPerceptionNode.on_images; state changes may affect later calls. | (parts, labels, candidate) |
| 145 | self.infer(image), meters, (fx, fy, cx, cy), self.margin, self.depth_tolerance, | Function or method call | Applies self.infer to image. | Runs when FastenerPerceptionNode.on_images reaches the expression. | self.infer |
| 146 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 147 | stamp = color.header.stamp | Assignment / annotation | Updates stamp from color.header.stamp. | Evaluated in FastenerPerceptionNode.on_images; state changes may affect later calls. | stamp |
| 148 | payload = { | Assignment / annotation | Updates payload from {'schema': 1, 'header': {'frame_id': frame, 'stamp': {'sec': stamp.sec, 'nanosec': stamp.nanosec}}, 'parts': parts, 'candidate_id': candidate}. | Evaluated in FastenerPerceptionNode.on_images; state changes may affect later calls. | payload |
| 149 | 'schema': 1, | Statement / continuation | Contributes 'schema': 1, to the surrounding expression, declaration or configuration. | Interpreted in FastenerPerceptionNode.on_images; effects depend on adjacent lines. | Enclosing construct |
| 150 | 'header': { | Statement / continuation | Contributes 'header': { to the surrounding expression, declaration or configuration. | Interpreted in FastenerPerceptionNode.on_images; effects depend on adjacent lines. | Enclosing construct |
| 151 | 'frame_id': frame, 'stamp': {'sec': stamp.sec, 'nanosec': stamp.nanosec}, | Statement / continuation | Contributes 'frame_id': frame, 'stamp': {'sec': stamp.sec, 'nanosec': stamp.nanosec}, to the surrounding expression, declaration or configuration. | Interpreted in FastenerPerceptionNode.on_images; effects depend on adjacent lines. | Enclosing construct |
| 152 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 153 | 'parts': parts, | Statement / continuation | Contributes 'parts': parts, to the surrounding expression, declaration or configuration. | Interpreted in FastenerPerceptionNode.on_images; effects depend on adjacent lines. | Enclosing construct |
| 154 | 'candidate_id': candidate, | Statement / continuation | Contributes 'candidate_id': candidate, to the surrounding expression, declaration or configuration. | Interpreted in FastenerPerceptionNode.on_images; effects depend on adjacent lines. | Enclosing construct |
| 155 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 156 | label_image = self.bridge.cv2_to_imgmsg(labels, encoding='16UC1') | Assignment / annotation | Updates label_image from self.bridge.cv2_to_imgmsg(labels, encoding='16UC1'). | Evaluated in FastenerPerceptionNode.on_images; state changes may affect later calls. | label_image |
| 157 | label_image.header = color.header | Assignment / annotation | Updates label_image.header from color.header. | Evaluated in FastenerPerceptionNode.on_images; state changes may affect later calls. | label_image.header |
| 158 | self.results.publish(String(data=json.dumps(payload, allow_nan=False))) | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | String(data=json.dumps(payload, allow_nan=False)). Runs in FastenerPerceptionNode.on_images. | self.results.publish |
| 159 | self.labels.publish(label_image) | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | label_image. Runs in FastenerPerceptionNode.on_images. | self.labels.publish |
| 160 | except (CvBridgeError, cv2.error, ValueError, RuntimeError) as error: | Statement / continuation | Contributes except (CvBridgeError, cv2.error, ValueError, RuntimeError) as error: to the surrounding expression, declaration or configuration. | Interpreted in FastenerPerceptionNode.on_images; effects depend on adjacent lines. | Enclosing construct |
| 161 | self.get_logger().error( | Function or method call | Applies self.get_logger().error to f'Fastener perception failed: {error}'. | Runs when FastenerPerceptionNode.on_images reaches the expression. | self.get_logger().error |
| 162 | f'Fastener perception failed: {error}', throttle_duration_sec=5.0, | Statement / continuation | Contributes f'Fastener perception failed: {error}', throttle_duration_sec=5.0, to the surrounding expression, declaration or configuration. | Interpreted in FastenerPerceptionNode.on_images; effects depend on adjacent lines. | Enclosing construct |
| 163 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 164 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 165 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 166 | def main(args=None): | Function definition | Binds main with arguments args=None . | Defines the callable during module or class initialization; body runs on invocation. | main |
| 167 | """Run fastener perception.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 168 | with rclpy.init(args=args): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 169 | node = FastenerPerceptionNode('fastener_perception_node') | Assignment / annotation | Updates node from FastenerPerceptionNode('fastener_perception_node'). | Evaluated in main; state changes may affect later calls. | node |
| 170 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 171 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 172 | node.configure() | Function or method call | Applies node.configure to the configured arguments. | Runs when main reaches the expression. | node.configure |
| 173 | except (ImportError, OSError, ValueError, RuntimeError) as error: | Statement / continuation | Contributes except (ImportError, OSError, ValueError, RuntimeError) as error: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 174 | node.get_logger().error(f'Could not start fastener perception: {error}') | Function or method call | Applies node.get_logger().error to f'Could not start fastener perception: {error}'. | Runs when main reaches the expression. | node.get_logger().error |
| 175 | return 1 | Return | Exits with 1. | Control and any result return to the caller. | Caller |
| 176 | rclpy.spin(node) | API call | Invokes rclpy.spin with the resolved arguments. | node. Runs in main. | rclpy.spin |
| 177 | except (KeyboardInterrupt, rclpy.executors.ExternalShutdownException): | Statement / continuation | Contributes except (KeyboardInterrupt, rclpy.executors.ExternalShutdownException): to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 178 | pass | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 179 | finally: | Statement / continuation | Contributes finally: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 180 | node.destroy_node() | Function or method call | Applies node.destroy_node to the configured arguments. | Runs when main reaches the expression. | node.destroy_node |

<a id="f-f3456b91678668"></a>

#### 10.54 Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/human_pose_node.py

- Package and format booster_t2_perception · python · mode depends on caller. 163 lines.
- Role Run the MediaPipe 33-point Pose Landmarker on a ROS 2 color stream..
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by No incoming static filename match.
- Definitions serialize_landmark L31, HumanPoseNode L40, main L147, configure L43, on_image L77, draw L122.

**Original source with line numbers**

```python
    1  """Run the MediaPipe 33-point Pose Landmarker on a ROS 2 color stream."""
    2  
    3  import json
    4  import math
    5  from pathlib import Path
    6  import time
    7  
    8  import cv2
    9  from cv_bridge import CvBridge, CvBridgeError
   10  import rclpy
   11  from rclpy.executors import ExternalShutdownException
   12  from rclpy.node import Node
   13  from rclpy.qos import QoSProfile, ReliabilityPolicy
   14  from sensor_msgs.msg import Image
   15  from std_msgs.msg import String
   16  
   17  
   18  LANDMARKS = (
   19      'nose', 'left_eye_inner', 'left_eye', 'left_eye_outer',
   20      'right_eye_inner', 'right_eye', 'right_eye_outer', 'left_ear', 'right_ear',
   21      'mouth_left', 'mouth_right', 'left_shoulder', 'right_shoulder', 'left_elbow',
   22      'right_elbow', 'left_wrist', 'right_wrist', 'left_pinky', 'right_pinky',
   23      'left_index', 'right_index', 'left_thumb', 'right_thumb', 'left_hip',
   24      'right_hip', 'left_knee', 'right_knee', 'left_ankle', 'right_ankle',
   25      'left_heel', 'right_heel', 'left_foot_index', 'right_foot_index',
   26  )
   27  RESULTS_TOPIC = '/humanoid/perception/human_pose'
   28  OVERLAY_TOPIC = RESULTS_TOPIC + '/overlay'
   29  
   30  
   31  def serialize_landmark(point):
   32      """Return strict JSON fields for one normalized or hip-relative landmark."""
   33      values = {key: getattr(point, key) for key in ('x', 'y', 'z', 'visibility', 'presence')}
   34      return {
   35          key: float(value) if value is not None and math.isfinite(value) else None
   36          for key, value in values.items()
   37      }
   38  
   39  
   40  class HumanPoseNode(Node):
   41      """Publish 33 named camera and model-relative landmarks plus annotated images."""
   42  
   43      def configure(self):
   44          """Initialize MediaPipe before subscribing to camera frames."""
   45          import mediapipe as mp
   46  
   47          camera = self.declare_parameter('camera_topic', '/camera/color/image_raw').value
   48          model = self.declare_parameter('model_path', '').value
   49          results = self.declare_parameter('results_topic', RESULTS_TOPIC).value
   50          overlay = self.declare_parameter('overlay_topic', OVERLAY_TOPIC).value
   51          num_poses = self.declare_parameter('num_poses', 1).value
   52          self.visibility = self.declare_parameter('min_visible', 0.5).value
   53          if not model or not Path(model).expanduser().is_file():
   54              raise ValueError(f'Set model_path to a Pose Landmarker .task file. Got {model!r}.')
   55          if num_poses < 1 or not 0.0 <= self.visibility <= 1.0:
   56              raise ValueError('num_poses must be positive and min_visible must be in [0, 1].')
   57          self.mp = mp
   58          vision = mp.tasks.vision
   59          self.estimator = vision.PoseLandmarker.create_from_options(
   60              vision.PoseLandmarkerOptions(
   61                  base_options=mp.tasks.BaseOptions(model_asset_path=str(Path(model).expanduser())),
   62                  running_mode=vision.RunningMode.VIDEO,
   63                  num_poses=num_poses,
   64              ),
   65          )
   66          self.connections = vision.PoseLandmarksConnections.POSE_LANDMARKS
   67          self.last_stamp_ms = -1
   68          self.bridge = CvBridge()
   69          self.results = self.create_publisher(String, results, 10)
   70          image_qos = QoSProfile(depth=1, reliability=ReliabilityPolicy.BEST_EFFORT)
   71          self.overlay = self.create_publisher(Image, overlay, image_qos)
   72          self.create_subscription(Image, camera, self.on_image, image_qos)
   73          self.get_logger().info(
   74              f'Pose Landmarker on {camera}. Results: {results}. View: {overlay}.',
   75          )
   76  
   77      def on_image(self, message):
   78          """Run MediaPipe and preserve the source image header in both outputs."""
   79          try:
   80              bgr = self.bridge.imgmsg_to_cv2(message, desired_encoding='bgr8')
   81              rgb = cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)
   82              image = self.mp.Image(image_format=self.mp.ImageFormat.SRGB, data=rgb)
   83              # The tracking API needs increasing timestamps, including after a simulator reset.
   84              stamp_ms = max(self.last_stamp_ms + 1, time.monotonic_ns() // 1_000_000)
   85              self.last_stamp_ms = stamp_ms
   86              result = self.estimator.detect_for_video(image, stamp_ms)
   87              poses = [
   88                  {
   89                      'image_landmarks': [serialize_landmark(point) for point in image_points],
   90                      'world_landmarks': [serialize_landmark(point) for point in world_points],
   91                  }
   92                  for image_points, world_points in zip(
   93                      result.pose_landmarks, result.pose_world_landmarks, strict=True,
   94                  )
   95                  if len(image_points) == len(world_points) == len(LANDMARKS)
   96              ]
   97              output = self.bridge.cv2_to_imgmsg(self.draw(bgr, poses), encoding='bgr8')
   98          except (CvBridgeError, cv2.error, RuntimeError, ValueError) as error:
   99              self.get_logger().error(f'Pose inference failed: {error}', throttle_duration_sec=5.0)
  100              return
  101  
  102          height, width = bgr.shape[:2]
  103          header, stamp = message.header, message.header.stamp
  104          payload = {
  105              'schema': 1,
  106              'header': {
  107                  'frame_id': header.frame_id,
  108                  'stamp': {'sec': stamp.sec, 'nanosec': stamp.nanosec},
  109              },
  110              'image': {'width': width, 'height': height},
  111              'landmark_names': LANDMARKS,
  112              'poses': poses,
  113          }
  114          output.header = header
  115          try:
  116              self.results.publish(String(data=json.dumps(payload, separators=(',', ':'))))
  117              self.overlay.publish(output)
  118          except RuntimeError:
  119              if self.context.ok():
  120                  raise
  121  
  122      def draw(self, bgr, poses):
  123          """Draw visible landmarks, emphasizing heels and forefeet."""
  124          annotated = bgr.copy()
  125          height, width = annotated.shape[:2]
  126          for pose in poses:
  127              pixels = {}
  128              for index, point in enumerate(pose['image_landmarks']):
  129                  x, y, visibility = point['x'], point['y'], point['visibility']
  130                  if (
  131                      visibility is not None and visibility >= self.visibility
  132                      and x is not None and y is not None and 0 <= x < 1 and 0 <= y < 1
  133                  ):
  134                      pixels[index] = (int(x * width), int(y * height))
  135              for edge in self.connections:
  136                  if edge.start in pixels and edge.end in pixels:
  137                      cv2.line(
  138                          annotated, pixels[edge.start], pixels[edge.end], (90, 229, 129),
  139                          2, cv2.LINE_AA,
  140                      )
  141              for index, pixel in pixels.items():
  142                  color = (40, 210, 255) if index in (29, 30, 31, 32) else (245, 245, 245)
  143                  cv2.circle(annotated, pixel, 3, color, -1, cv2.LINE_AA)
  144          return annotated
  145  
  146  
  147  def main(args=None):
  148      """Run the ROS node and release the MediaPipe estimator at shutdown."""
  149      with rclpy.init(args=args):
  150          node = HumanPoseNode('human_pose_node')
  151          node.estimator = None
  152          try:
  153              node.configure()
  154              rclpy.spin(node)
  155          except (KeyboardInterrupt, ExternalShutdownException):
  156              pass
  157          except (ImportError, OSError, RuntimeError, ValueError) as error:
  158              node.get_logger().error(f'Could not run 33-point pose estimation: {error}')
  159              return 1
  160          finally:
  161              if node.estimator is not None:
  162                  node.estimator.close()
  163              node.destroy_node()
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Run the MediaPipe 33-point Pose Landmarker on a ROS 2 color stream.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | import json | Python import | import json | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 | import math | Python import | import math | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | import cv2 | Python import | import cv2 | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 | from cv_bridge import CvBridge, CvBridgeError | Python import | from cv_bridge import CvBridge, CvBridgeError | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 | import rclpy | Python import | import rclpy | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 | from rclpy.executors import ExternalShutdownException | Python import | from rclpy.executors import ExternalShutdownException | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 | from rclpy.node import Node | Python import | from rclpy.node import Node | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 | from rclpy.qos import QoSProfile, ReliabilityPolicy | Python import | from rclpy.qos import QoSProfile, ReliabilityPolicy | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 | from sensor_msgs.msg import Image | Python import | from sensor_msgs.msg import Image | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 | from std_msgs.msg import String | Python import | from std_msgs.msg import String | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | LANDMARKS = ( | Assignment / annotation | Updates LANDMARKS from ('nose', 'left_eye_inner', 'left_eye', 'left_eye_outer', 'right_eye_inner', 'right_eye', 'right_eye_outer', 'left_ear', 'right_ear', 'mouth_left', 'mouth_right…. | Evaluated in module / file scope; state changes may affect later calls. | LANDMARKS |
| 19 | 'nose', 'left_eye_inner', 'left_eye', 'left_eye_outer', | Statement / continuation | Contributes 'nose', 'left_eye_inner', 'left_eye', 'left_eye_outer', to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | 'right_eye_inner', 'right_eye', 'right_eye_outer', 'left_ear', 'right_ear', | Statement / continuation | Contributes 'right_eye_inner', 'right_eye', 'right_eye_outer', 'left_ear', 'right_ear', to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | 'mouth_left', 'mouth_right', 'left_shoulder', 'right_shoulder', 'left_elbow', | Statement / continuation | Contributes 'mouth_left', 'mouth_right', 'left_shoulder', 'right_shoulder', 'left_elbow', to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | 'right_elbow', 'left_wrist', 'right_wrist', 'left_pinky', 'right_pinky', | Statement / continuation | Contributes 'right_elbow', 'left_wrist', 'right_wrist', 'left_pinky', 'right_pinky', to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | 'left_index', 'right_index', 'left_thumb', 'right_thumb', 'left_hip', | Statement / continuation | Contributes 'left_index', 'right_index', 'left_thumb', 'right_thumb', 'left_hip', to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | 'right_hip', 'left_knee', 'right_knee', 'left_ankle', 'right_ankle', | Statement / continuation | Contributes 'right_hip', 'left_knee', 'right_knee', 'left_ankle', 'right_ankle', to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | 'left_heel', 'right_heel', 'left_foot_index', 'right_foot_index', | Statement / continuation | Contributes 'left_heel', 'right_heel', 'left_foot_index', 'right_foot_index', to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 27 | RESULTS_TOPIC = '/humanoid/perception/human_pose' | Assignment / annotation | Updates RESULTS_TOPIC from '/humanoid/perception/human_pose'. | Evaluated in module / file scope; state changes may affect later calls. | RESULTS_TOPIC |
| 28 | OVERLAY_TOPIC = RESULTS_TOPIC + '/overlay' | Assignment / annotation | Updates OVERLAY_TOPIC from RESULTS_TOPIC + '/overlay'. | Evaluated in module / file scope; state changes may affect later calls. | OVERLAY_TOPIC |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | def serialize_landmark(point): | Function definition | Binds serialize_landmark with arguments point . | Defines the callable during module or class initialization; body runs on invocation. | serialize_landmark |
| 32 | """Return strict JSON fields for one normalized or hip-relative landmark.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 33 | values = {key: getattr(point, key) for key in ('x', 'y', 'z', 'visibility', 'presence')} | Assignment / annotation | Updates values from {key: getattr(point, key) for key in ('x', 'y', 'z', 'visibility', 'presence')}. | Evaluated in serialize_landmark; state changes may affect later calls. | values |
| 34 | return { | Return | Exits with {key: float(value) if value is not None and math.isfinite(value) else None for key, value in values.items()}. | Control and any result return to the caller. | Caller |
| 35 | key: float(value) if value is not None and math.isfinite(value) else None | Function or method call | Applies float to value. | Runs when serialize_landmark reaches the expression. | float |
| 36 | for key, value in values.items() | Function or method call | Applies values.items to the configured arguments. | Runs when serialize_landmark reaches the expression. | values.items |
| 37 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | class HumanPoseNode(Node): | Class definition | Binds HumanPoseNode with bases Node. | Class body is evaluated when the definition is reached. | HumanPoseNode |
| 41 | """Publish 33 named camera and model-relative landmarks plus annotated images.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | def configure(self): | Function definition | Binds configure with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | configure |
| 44 | """Initialize MediaPipe before subscribing to camera frames.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 45 | import mediapipe as mp | Python import | import mediapipe as mp | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | camera = self.declare_parameter('camera_topic', '/camera/color/image_raw').value | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'camera_topic', '/camera/color/image_raw'. Runs in HumanPoseNode.configure. | self.declare_parameter |
| 48 | model = self.declare_parameter('model_path', '').value | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'model_path', ''. Runs in HumanPoseNode.configure. | self.declare_parameter |
| 49 | results = self.declare_parameter('results_topic', RESULTS_TOPIC).value | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'results_topic', RESULTS_TOPIC. Runs in HumanPoseNode.configure. | self.declare_parameter |
| 50 | overlay = self.declare_parameter('overlay_topic', OVERLAY_TOPIC).value | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'overlay_topic', OVERLAY_TOPIC. Runs in HumanPoseNode.configure. | self.declare_parameter |
| 51 | num_poses = self.declare_parameter('num_poses', 1).value | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'num_poses', 1. Runs in HumanPoseNode.configure. | self.declare_parameter |
| 52 | self.visibility = self.declare_parameter('min_visible', 0.5).value | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'min_visible', 0.5. Runs in HumanPoseNode.configure. | self.declare_parameter |
| 53 | if not model or not Path(model).expanduser().is_file(): | Conditional | Checks not model or not Path(model).expanduser().is_file(). | Only the matching branch executes in HumanPoseNode.configure. | Branch body |
| 54 | raise ValueError(f'Set model_path to a Pose Landmarker .task file. Got {model!r}.') | Exception | Raises ValueError(f'Set model_path to a Pose Landmarker .task file. Got {model!r}.'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 55 | if num_poses &lt; 1 or not 0.0 &lt;= self.visibility &lt;= 1.0: | Conditional | Checks num_poses &lt; 1 or not 0.0 &lt;= self.visibility &lt;= 1.0. | Only the matching branch executes in HumanPoseNode.configure. | Branch body |
| 56 | raise ValueError('num_poses must be positive and min_visible must be in [0, 1].') | Exception | Raises ValueError('num_poses must be positive and min_visible must be in [0, 1].'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 57 | self.mp = mp | Assignment / annotation | Updates self.mp from mp. | Evaluated in HumanPoseNode.configure; state changes may affect later calls. | self.mp |
| 58 | vision = mp.tasks.vision | Assignment / annotation | Updates vision from mp.tasks.vision. | Evaluated in HumanPoseNode.configure; state changes may affect later calls. | vision |
| 59 | self.estimator = vision.PoseLandmarker.create_from_options( | Assignment / annotation | Updates self.estimator from vision.PoseLandmarker.create_from_options(vision.PoseLandmarkerOptions(base_options=mp.tasks.BaseOptions(model_asset_path=str(Path(model).expanduser())), runni…. | Evaluated in HumanPoseNode.configure; state changes may affect later calls. | self.estimator |
| 60 | vision.PoseLandmarkerOptions( | Function or method call | Applies vision.PoseLandmarkerOptions to the configured arguments. | Runs when HumanPoseNode.configure reaches the expression. | vision.PoseLandmarkerOptions |
| 61 | base_options=mp.tasks.BaseOptions(model_asset_path=str(Path(model).expanduser())), | Function or method call | Applies mp.tasks.BaseOptions to the configured arguments. | Runs when HumanPoseNode.configure reaches the expression. | mp.tasks.BaseOptions |
| 62 | running_mode=vision.RunningMode.VIDEO, | Statement / continuation | Contributes running_mode=vision.RunningMode.VIDEO, to the surrounding expression, declaration or configuration. | Interpreted in HumanPoseNode.configure; effects depend on adjacent lines. | Enclosing construct |
| 63 | num_poses=num_poses, | Statement / continuation | Contributes num_poses=num_poses, to the surrounding expression, declaration or configuration. | Interpreted in HumanPoseNode.configure; effects depend on adjacent lines. | Enclosing construct |
| 64 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 65 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 66 | self.connections = vision.PoseLandmarksConnections.POSE_LANDMARKS | Assignment / annotation | Updates self.connections from vision.PoseLandmarksConnections.POSE_LANDMARKS. | Evaluated in HumanPoseNode.configure; state changes may affect later calls. | self.connections |
| 67 | self.last_stamp_ms = -1 | Assignment / annotation | Updates self.last_stamp_ms from -1. | Evaluated in HumanPoseNode.configure; state changes may affect later calls. | self.last_stamp_ms |
| 68 | self.bridge = CvBridge() | Assignment / annotation | Updates self.bridge from CvBridge(). | Evaluated in HumanPoseNode.configure; state changes may affect later calls. | self.bridge |
| 69 | self.results = self.create_publisher(String, results, 10) | Publisher registration | Registers a writer with the selected message type, topic and QoS. Messages are sent by a separate publish call. | String, results, 10. Runs in HumanPoseNode.configure. | self.create_publisher |
| 70 | image_qos = QoSProfile(depth=1, reliability=ReliabilityPolicy.BEST_EFFORT) | Assignment / annotation | Updates image_qos from QoSProfile(depth=1, reliability=ReliabilityPolicy.BEST_EFFORT). | Evaluated in HumanPoseNode.configure; state changes may affect later calls. | image_qos |
| 71 | self.overlay = self.create_publisher(Image, overlay, image_qos) | Publisher registration | Registers a writer with the selected message type, topic and QoS. Messages are sent by a separate publish call. | Image, overlay, image_qos. Runs in HumanPoseNode.configure. | self.create_publisher |
| 72 | self.create_subscription(Image, camera, self.on_image, image_qos) | Subscription registration | Registers a reader and hands compatible received messages to the configured callback. | Image, camera, self.on_image, image_qos. Runs in HumanPoseNode.configure. | self.create_subscription |
| 73 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to f'Pose Landmarker on {camera}. Results: {results}. View: {overlay}.'. | Runs when HumanPoseNode.configure reaches the expression. | self.get_logger().info |
| 74 | f'Pose Landmarker on {camera}. Results: {results}. View: {overlay}.', | Statement / continuation | Contributes f'Pose Landmarker on {camera}. Results: {results}. View: {overlay}.', to the surrounding expression, declaration or configuration. | Interpreted in HumanPoseNode.configure; effects depend on adjacent lines. | Enclosing construct |
| 75 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 | def on_image(self, message): | Function definition | Binds on_image with arguments self, message . | Defines the callable during module or class initialization; body runs on invocation. | on_image |
| 78 | """Run MediaPipe and preserve the source image header in both outputs.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 79 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in HumanPoseNode.on_image; effects depend on adjacent lines. | Enclosing construct |
| 80 | bgr = self.bridge.imgmsg_to_cv2(message, desired_encoding='bgr8') | Assignment / annotation | Updates bgr from self.bridge.imgmsg_to_cv2(message, desired_encoding='bgr8'). | Evaluated in HumanPoseNode.on_image; state changes may affect later calls. | bgr |
| 81 | rgb = cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB) | Assignment / annotation | Updates rgb from cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB). | Evaluated in HumanPoseNode.on_image; state changes may affect later calls. | rgb |
| 82 | image = self.mp.Image(image_format=self.mp.ImageFormat.SRGB, data=rgb) | Assignment / annotation | Updates image from self.mp.Image(image_format=self.mp.ImageFormat.SRGB, data=rgb). | Evaluated in HumanPoseNode.on_image; state changes may affect later calls. | image |
| 83 | # The tracking API needs increasing timestamps, including after a simulator reset. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 84 | stamp_ms = max(self.last_stamp_ms + 1, time.monotonic_ns() // 1_000_000) | Assignment / annotation | Updates stamp_ms from max(self.last_stamp_ms + 1, time.monotonic_ns() // 1000000). | Evaluated in HumanPoseNode.on_image; state changes may affect later calls. | stamp_ms |
| 85 | self.last_stamp_ms = stamp_ms | Assignment / annotation | Updates self.last_stamp_ms from stamp_ms. | Evaluated in HumanPoseNode.on_image; state changes may affect later calls. | self.last_stamp_ms |
| 86 | result = self.estimator.detect_for_video(image, stamp_ms) | Assignment / annotation | Updates result from self.estimator.detect_for_video(image, stamp_ms). | Evaluated in HumanPoseNode.on_image; state changes may affect later calls. | result |
| 87 | poses = [ | Assignment / annotation | Updates poses from [{'image_landmarks': [serialize_landmark(point) for point in image_points], 'world_landmarks': [serialize_landmark(point) for point in world_points]} for image…. | Evaluated in HumanPoseNode.on_image; state changes may affect later calls. | poses |
| 88 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 89 | 'image_landmarks': [serialize_landmark(point) for point in image_points], | Function or method call | Applies serialize_landmark to point. | Runs when HumanPoseNode.on_image reaches the expression. | serialize_landmark |
| 90 | 'world_landmarks': [serialize_landmark(point) for point in world_points], | Function or method call | Applies serialize_landmark to point. | Runs when HumanPoseNode.on_image reaches the expression. | serialize_landmark |
| 91 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 92 | for image_points, world_points in zip( | Function or method call | Applies zip to result.pose_landmarks, result.pose_world_landmarks. | Runs when HumanPoseNode.on_image reaches the expression. | zip |
| 93 | result.pose_landmarks, result.pose_world_landmarks, strict=True, | Statement / continuation | Contributes result.pose_landmarks, result.pose_world_landmarks, strict=True, to the surrounding expression, declaration or configuration. | Interpreted in HumanPoseNode.on_image; effects depend on adjacent lines. | Enclosing construct |
| 94 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 95 | if len(image_points) == len(world_points) == len(LANDMARKS) | Function or method call | Applies len to image_points. | Runs when HumanPoseNode.on_image reaches the expression. | len |
| 96 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 97 | output = self.bridge.cv2_to_imgmsg(self.draw(bgr, poses), encoding='bgr8') | Assignment / annotation | Updates output from self.bridge.cv2_to_imgmsg(self.draw(bgr, poses), encoding='bgr8'). | Evaluated in HumanPoseNode.on_image; state changes may affect later calls. | output |
| 98 | except (CvBridgeError, cv2.error, RuntimeError, ValueError) as error: | Statement / continuation | Contributes except (CvBridgeError, cv2.error, RuntimeError, ValueError) as error: to the surrounding expression, declaration or configuration. | Interpreted in HumanPoseNode.on_image; effects depend on adjacent lines. | Enclosing construct |
| 99 | self.get_logger().error(f'Pose inference failed: {error}', throttle_duration_sec=5.0) | Function or method call | Applies self.get_logger().error to f'Pose inference failed: {error}'. | Runs when HumanPoseNode.on_image reaches the expression. | self.get_logger().error |
| 100 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 101 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 102 | height, width = bgr.shape[:2] | Assignment / annotation | Updates (height, width) from bgr.shape[:2]. | Evaluated in HumanPoseNode.on_image; state changes may affect later calls. | (height, width) |
| 103 | header, stamp = message.header, message.header.stamp | Assignment / annotation | Updates (header, stamp) from (message.header, message.header.stamp). | Evaluated in HumanPoseNode.on_image; state changes may affect later calls. | (header, stamp) |
| 104 | payload = { | Assignment / annotation | Updates payload from {'schema': 1, 'header': {'frame_id': header.frame_id, 'stamp': {'sec': stamp.sec, 'nanosec': stamp.nanosec}}, 'image': {'width': width, 'height': height}, 'lan…. | Evaluated in HumanPoseNode.on_image; state changes may affect later calls. | payload |
| 105 | 'schema': 1, | Statement / continuation | Contributes 'schema': 1, to the surrounding expression, declaration or configuration. | Interpreted in HumanPoseNode.on_image; effects depend on adjacent lines. | Enclosing construct |
| 106 | 'header': { | Statement / continuation | Contributes 'header': { to the surrounding expression, declaration or configuration. | Interpreted in HumanPoseNode.on_image; effects depend on adjacent lines. | Enclosing construct |
| 107 | 'frame_id': header.frame_id, | Statement / continuation | Contributes 'frame_id': header.frame_id, to the surrounding expression, declaration or configuration. | Interpreted in HumanPoseNode.on_image; effects depend on adjacent lines. | Enclosing construct |
| 108 | 'stamp': {'sec': stamp.sec, 'nanosec': stamp.nanosec}, | Statement / continuation | Contributes 'stamp': {'sec': stamp.sec, 'nanosec': stamp.nanosec}, to the surrounding expression, declaration or configuration. | Interpreted in HumanPoseNode.on_image; effects depend on adjacent lines. | Enclosing construct |
| 109 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 110 | 'image': {'width': width, 'height': height}, | Statement / continuation | Contributes 'image': {'width': width, 'height': height}, to the surrounding expression, declaration or configuration. | Interpreted in HumanPoseNode.on_image; effects depend on adjacent lines. | Enclosing construct |
| 111 | 'landmark_names': LANDMARKS, | Statement / continuation | Contributes 'landmark_names': LANDMARKS, to the surrounding expression, declaration or configuration. | Interpreted in HumanPoseNode.on_image; effects depend on adjacent lines. | Enclosing construct |
| 112 | 'poses': poses, | Statement / continuation | Contributes 'poses': poses, to the surrounding expression, declaration or configuration. | Interpreted in HumanPoseNode.on_image; effects depend on adjacent lines. | Enclosing construct |
| 113 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 114 | output.header = header | Assignment / annotation | Updates output.header from header. | Evaluated in HumanPoseNode.on_image; state changes may affect later calls. | output.header |
| 115 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in HumanPoseNode.on_image; effects depend on adjacent lines. | Enclosing construct |
| 116 | self.results.publish(String(data=json.dumps(payload, separators=(',', ':')))) | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | String(data=json.dumps(payload, separators=(',', ':'))). Runs in HumanPoseNode.on_image. | self.results.publish |
| 117 | self.overlay.publish(output) | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | output. Runs in HumanPoseNode.on_image. | self.overlay.publish |
| 118 | except RuntimeError: | Statement / continuation | Contributes except RuntimeError: to the surrounding expression, declaration or configuration. | Interpreted in HumanPoseNode.on_image; effects depend on adjacent lines. | Enclosing construct |
| 119 | if self.context.ok(): | Conditional | Checks self.context.ok(). | Only the matching branch executes in HumanPoseNode.on_image. | Branch body |
| 120 | raise | Exception | Raises the current failure. | Unwinds until a compatible handler catches it. | Exception handlers |
| 121 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 122 | def draw(self, bgr, poses): | Function definition | Binds draw with arguments self, bgr, poses . | Defines the callable during module or class initialization; body runs on invocation. | draw |
| 123 | """Draw visible landmarks, emphasizing heels and forefeet.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 124 | annotated = bgr.copy() | Assignment / annotation | Updates annotated from bgr.copy(). | Evaluated in HumanPoseNode.draw; state changes may affect later calls. | annotated |
| 125 | height, width = annotated.shape[:2] | Assignment / annotation | Updates (height, width) from annotated.shape[:2]. | Evaluated in HumanPoseNode.draw; state changes may affect later calls. | (height, width) |
| 126 | for pose in poses: | Iteration | Binds pose for members of poses. | Repeats the enclosed operations in HumanPoseNode.draw. | Loop body |
| 127 | pixels = {} | Assignment / annotation | Updates pixels from {}. | Evaluated in HumanPoseNode.draw; state changes may affect later calls. | pixels |
| 128 | for index, point in enumerate(pose['image_landmarks']): | Iteration | Binds (index, point) for members of enumerate(pose['image_landmarks']). | Repeats the enclosed operations in HumanPoseNode.draw. | Loop body |
| 129 | x, y, visibility = point['x'], point['y'], point['visibility'] | Assignment / annotation | Updates (x, y, visibility) from (point['x'], point['y'], point['visibility']). | Evaluated in HumanPoseNode.draw; state changes may affect later calls. | (x, y, visibility) |
| 130 | if ( | Conditional | Checks visibility is not None and visibility &gt;= self.visibility and (x is not None) and (y is not None) and (0 &lt;= x &lt; 1) and (0 &lt;= y &lt; 1). | Only the matching branch executes in HumanPoseNode.draw. | Branch body |
| 131 | visibility is not None and visibility &gt;= self.visibility | Statement / continuation | Contributes visibility is not None and visibility &gt;= self.visibility to the surrounding expression, declaration or configuration. | Interpreted in HumanPoseNode.draw; effects depend on adjacent lines. | Enclosing construct |
| 132 | and x is not None and y is not None and 0 &lt;= x &lt; 1 and 0 &lt;= y &lt; 1 | Statement / continuation | Contributes and x is not None and y is not None and 0 &lt;= x &lt; 1 and 0 &lt;= y &lt; 1 to the surrounding expression, declaration or configuration. | Interpreted in HumanPoseNode.draw; effects depend on adjacent lines. | Enclosing construct |
| 133 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in HumanPoseNode.draw; effects depend on adjacent lines. | Enclosing construct |
| 134 | pixels[index] = (int(x * width), int(y * height)) | Assignment / annotation | Updates pixels[index] from (int(x * width), int(y * height)). | Evaluated in HumanPoseNode.draw; state changes may affect later calls. | pixels[index] |
| 135 | for edge in self.connections: | Iteration | Binds edge for members of self.connections. | Repeats the enclosed operations in HumanPoseNode.draw. | Loop body |
| 136 | if edge.start in pixels and edge.end in pixels: | Conditional | Checks edge.start in pixels and edge.end in pixels. | Only the matching branch executes in HumanPoseNode.draw. | Branch body |
| 137 | cv2.line( | Function or method call | Applies cv2.line to annotated, pixels[edge.start], pixels[edge.end], (90, 229, 129), 2, cv2.LINE_AA. | Runs when HumanPoseNode.draw reaches the expression. | cv2.line |
| 138 | annotated, pixels[edge.start], pixels[edge.end], (90, 229, 129), | Statement / continuation | Contributes annotated, pixels[edge.start], pixels[edge.end], (90, 229, 129), to the surrounding expression, declaration or configuration. | Interpreted in HumanPoseNode.draw; effects depend on adjacent lines. | Enclosing construct |
| 139 | 2, cv2.LINE_AA, | Statement / continuation | Contributes 2, cv2.LINE_AA, to the surrounding expression, declaration or configuration. | Interpreted in HumanPoseNode.draw; effects depend on adjacent lines. | Enclosing construct |
| 140 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 141 | for index, pixel in pixels.items(): | Iteration | Binds (index, pixel) for members of pixels.items(). | Repeats the enclosed operations in HumanPoseNode.draw. | Loop body |
| 142 | color = (40, 210, 255) if index in (29, 30, 31, 32) else (245, 245, 245) | Assignment / annotation | Updates color from (40, 210, 255) if index in (29, 30, 31, 32) else (245, 245, 245). | Evaluated in HumanPoseNode.draw; state changes may affect later calls. | color |
| 143 | cv2.circle(annotated, pixel, 3, color, -1, cv2.LINE_AA) | Function or method call | Applies cv2.circle to annotated, pixel, 3, color, -1, cv2.LINE_AA. | Runs when HumanPoseNode.draw reaches the expression. | cv2.circle |
| 144 | return annotated | Return | Exits with annotated. | Control and any result return to the caller. | Caller |
| 145 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 146 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 147 | def main(args=None): | Function definition | Binds main with arguments args=None . | Defines the callable during module or class initialization; body runs on invocation. | main |
| 148 | """Run the ROS node and release the MediaPipe estimator at shutdown.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 149 | with rclpy.init(args=args): | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 150 | node = HumanPoseNode('human_pose_node') | Assignment / annotation | Updates node from HumanPoseNode('human_pose_node'). | Evaluated in main; state changes may affect later calls. | node |
| 151 | node.estimator = None | Assignment / annotation | Updates node.estimator from None. | Evaluated in main; state changes may affect later calls. | node.estimator |
| 152 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 153 | node.configure() | Function or method call | Applies node.configure to the configured arguments. | Runs when main reaches the expression. | node.configure |
| 154 | rclpy.spin(node) | API call | Invokes rclpy.spin with the resolved arguments. | node. Runs in main. | rclpy.spin |
| 155 | except (KeyboardInterrupt, ExternalShutdownException): | Statement / continuation | Contributes except (KeyboardInterrupt, ExternalShutdownException): to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 156 | pass | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 157 | except (ImportError, OSError, RuntimeError, ValueError) as error: | Statement / continuation | Contributes except (ImportError, OSError, RuntimeError, ValueError) as error: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 158 | node.get_logger().error(f'Could not run 33-point pose estimation: {error}') | Function or method call | Applies node.get_logger().error to f'Could not run 33-point pose estimation: {error}'. | Runs when main reaches the expression. | node.get_logger().error |
| 159 | return 1 | Return | Exits with 1. | Control and any result return to the caller. | Caller |
| 160 | finally: | Statement / continuation | Contributes finally: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 161 | if node.estimator is not None: | Conditional | Checks node.estimator is not None. | Only the matching branch executes in main. | Branch body |
| 162 | node.estimator.close() | Function or method call | Applies node.estimator.close to the configured arguments. | Runs when main reaches the expression. | node.estimator.close |
| 163 | node.destroy_node() | Function or method call | Applies node.destroy_node to the configured arguments. | Runs when main reaches the expression. | node.destroy_node |

<a id="f-ded712c7dfd460"></a>

#### 10.55 Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/image_debug_node.py

- Package and format booster_t2_perception · python · mode depends on caller. 159 lines.
- Role image debug node — ROS 2 node, interface, configuration or launch support.
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by No incoming static filename match.
- Definitions ImageDebugNode L12, main L144, __init__ L32, image_callback L73.

**Original source with line numbers**

```python
    1  #!/usr/bin/env python3
    2  
    3  import time
    4  
    5  import cv2
    6  import rclpy
    7  from rclpy.node import Node
    8  from sensor_msgs.msg import Image
    9  from cv_bridge import CvBridge, CvBridgeError
   10  
   11  
   12  class ImageDebugNode(Node):
   13      """
   14      Phase 14 Step 06 - Step 01
   15  
   16      This node only tests image input and debug image output.
   17  
   18      Input:
   19          /camera/color/image_raw
   20  
   21      Output:
   22          /perception/debug_image
   23  
   24      Later we will add:
   25          YOLO detection
   26          bounding boxes
   27          confidence filtering
   28          class filtering
   29          human-only detection
   30      """
   31  
   32      def __init__(self):
   33          super().__init__("image_debug_node")
   34  
   35          self.declare_parameter("input_topic", "/camera/color/image_raw")
   36          self.declare_parameter("debug_image_topic", "/perception/debug_image")
   37  
   38          self.input_topic = (
   39              self.get_parameter("input_topic")
   40              .get_parameter_value()
   41              .string_value
   42          )
   43  
   44          self.debug_image_topic = (
   45              self.get_parameter("debug_image_topic")
   46              .get_parameter_value()
   47              .string_value
   48          )
   49  
   50          self.bridge = CvBridge()
   51  
   52          self.image_sub = self.create_subscription(
   53              Image,
   54              self.input_topic,
   55              self.image_callback,
   56              10,
   57          )
   58  
   59          self.debug_pub = self.create_publisher(
   60              Image,
   61              self.debug_image_topic,
   62              10,
   63          )
   64  
   65          self.frame_count = 0
   66          self.last_time = time.time()
   67          self.fps = 0.0
   68  
   69          self.get_logger().info("Image Debug Node started")
   70          self.get_logger().info(f"Subscribing: {self.input_topic}")
   71          self.get_logger().info(f"Publishing:  {self.debug_image_topic}")
   72  
   73      def image_callback(self, msg: Image):
   74          try:
   75              cv_image = self.bridge.imgmsg_to_cv2(
   76                  msg,
   77                  desired_encoding="bgr8",
   78              )
   79          except CvBridgeError as error:
   80              self.get_logger().error(f"cv_bridge error: {error}")
   81              return
   82  
   83          self.frame_count += 1
   84          now = time.time()
   85  
   86          if now - self.last_time >= 1.0:
   87              self.fps = self.frame_count / (now - self.last_time)
   88              self.frame_count = 0
   89              self.last_time = now
   90  
   91          height, width = cv_image.shape[:2]
   92  
   93          cv2.putText(
   94              cv_image,
   95              "Humanoid Phase 14 Step 06",
   96              (20, 40),
   97              cv2.FONT_HERSHEY_SIMPLEX,
   98              1.0,
   99              (0, 255, 0),
  100              2,
  101          )
  102  
  103          cv2.putText(
  104              cv_image,
  105              f"Image OK  size={width}x{height}  fps={self.fps:.1f}",
  106              (20, 80),
  107              cv2.FONT_HERSHEY_SIMPLEX,
  108              0.8,
  109              (0, 255, 0),
  110              2,
  111          )
  112  
  113          cv2.circle(
  114              cv_image,
  115              (width // 2, height // 2),
  116              6,
  117              (0, 0, 255),
  118              -1,
  119          )
  120  
  121          cv2.putText(
  122              cv_image,
  123              "camera center",
  124              (width // 2 + 10, height // 2),
  125              cv2.FONT_HERSHEY_SIMPLEX,
  126              0.6,
  127              (0, 0, 255),
  128              2,
  129          )
  130  
  131          try:
  132              debug_msg = self.bridge.cv2_to_imgmsg(
  133                  cv_image,
  134                  encoding="bgr8",
  135              )
  136          except CvBridgeError as error:
  137              self.get_logger().error(f"cv_bridge publish error: {error}")
  138              return
  139  
  140          debug_msg.header = msg.header
  141          self.debug_pub.publish(debug_msg)
  142  
  143  
  144  def main(args=None):
  145      rclpy.init(args=args)
  146  
  147      node = ImageDebugNode()
  148  
  149      try:
  150          rclpy.spin(node)
  151      except KeyboardInterrupt:
  152          pass
  153  
  154      node.destroy_node()
  155      rclpy.shutdown()
  156  
  157  
  158  if __name__ == "__main__":
  159      main()
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #!/usr/bin/env python3 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | import cv2 | Python import | import cv2 | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | import rclpy | Python import | import rclpy | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 | from rclpy.node import Node | Python import | from rclpy.node import Node | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 | from sensor_msgs.msg import Image | Python import | from sensor_msgs.msg import Image | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 | from cv_bridge import CvBridge, CvBridgeError | Python import | from cv_bridge import CvBridge, CvBridgeError | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | class ImageDebugNode(Node): | Class definition | Binds ImageDebugNode with bases Node. | Class body is evaluated when the definition is reached. | ImageDebugNode |
| 13 | """ | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 14 | Phase 14 Step 06 - Step 01 | Statement / continuation | Contributes Phase 14 Step 06 - Step 01 to the surrounding expression, declaration or configuration. | Interpreted in ImageDebugNode; effects depend on adjacent lines. | Enclosing construct |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | This node only tests image input and debug image output. | Statement / continuation | Contributes This node only tests image input and debug image output. to the surrounding expression, declaration or configuration. | Interpreted in ImageDebugNode; effects depend on adjacent lines. | Enclosing construct |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | Input: | Statement / continuation | Contributes Input: to the surrounding expression, declaration or configuration. | Interpreted in ImageDebugNode; effects depend on adjacent lines. | Enclosing construct |
| 19 | /camera/color/image_raw | Statement / continuation | Contributes /camera/color/image_raw to the surrounding expression, declaration or configuration. | Interpreted in ImageDebugNode; effects depend on adjacent lines. | Enclosing construct |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | Output: | Statement / continuation | Contributes Output: to the surrounding expression, declaration or configuration. | Interpreted in ImageDebugNode; effects depend on adjacent lines. | Enclosing construct |
| 22 | /perception/debug_image | Statement / continuation | Contributes /perception/debug_image to the surrounding expression, declaration or configuration. | Interpreted in ImageDebugNode; effects depend on adjacent lines. | Enclosing construct |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | Later we will add: | Statement / continuation | Contributes Later we will add: to the surrounding expression, declaration or configuration. | Interpreted in ImageDebugNode; effects depend on adjacent lines. | Enclosing construct |
| 25 | YOLO detection | Statement / continuation | Contributes YOLO detection to the surrounding expression, declaration or configuration. | Interpreted in ImageDebugNode; effects depend on adjacent lines. | Enclosing construct |
| 26 | bounding boxes | Statement / continuation | Contributes bounding boxes to the surrounding expression, declaration or configuration. | Interpreted in ImageDebugNode; effects depend on adjacent lines. | Enclosing construct |
| 27 | confidence filtering | Statement / continuation | Contributes confidence filtering to the surrounding expression, declaration or configuration. | Interpreted in ImageDebugNode; effects depend on adjacent lines. | Enclosing construct |
| 28 | class filtering | Statement / continuation | Contributes class filtering to the surrounding expression, declaration or configuration. | Interpreted in ImageDebugNode; effects depend on adjacent lines. | Enclosing construct |
| 29 | human-only detection | Statement / continuation | Contributes human-only detection to the surrounding expression, declaration or configuration. | Interpreted in ImageDebugNode; effects depend on adjacent lines. | Enclosing construct |
| 30 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in ImageDebugNode; effects depend on adjacent lines. | Enclosing construct |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | def __init__(self): | Function definition | Binds __init__ with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 33 | super().__init__("image_debug_node") | Function or method call | Applies super().__init__ to 'image_debug_node'. | Runs when ImageDebugNode.__init__ reaches the expression. | super().__init__ |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | self.declare_parameter("input_topic", "/camera/color/image_raw") | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'input_topic', '/camera/color/image_raw'. Runs in ImageDebugNode.__init__. | self.declare_parameter |
| 36 | self.declare_parameter("debug_image_topic", "/perception/debug_image") | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'debug_image_topic', '/perception/debug_image'. Runs in ImageDebugNode.__init__. | self.declare_parameter |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | self.input_topic = ( | Assignment / annotation | Updates self.input_topic from self.get_parameter('input_topic').get_parameter_value().string_value. | Evaluated in ImageDebugNode.__init__; state changes may affect later calls. | self.input_topic |
| 39 | self.get_parameter("input_topic") | ROS parameter lookup | Reads the current configured value. | 'input_topic'. Runs in ImageDebugNode.__init__. | self.get_parameter |
| 40 | .get_parameter_value() | Statement / continuation | Contributes .get_parameter_value() to the surrounding expression, declaration or configuration. | Interpreted in ImageDebugNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 41 | .string_value | Statement / continuation | Contributes .string_value to the surrounding expression, declaration or configuration. | Interpreted in ImageDebugNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 42 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | self.debug_image_topic = ( | Assignment / annotation | Updates self.debug_image_topic from self.get_parameter('debug_image_topic').get_parameter_value().string_value. | Evaluated in ImageDebugNode.__init__; state changes may affect later calls. | self.debug_image_topic |
| 45 | self.get_parameter("debug_image_topic") | ROS parameter lookup | Reads the current configured value. | 'debug_image_topic'. Runs in ImageDebugNode.__init__. | self.get_parameter |
| 46 | .get_parameter_value() | Statement / continuation | Contributes .get_parameter_value() to the surrounding expression, declaration or configuration. | Interpreted in ImageDebugNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 47 | .string_value | Statement / continuation | Contributes .string_value to the surrounding expression, declaration or configuration. | Interpreted in ImageDebugNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 48 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | self.bridge = CvBridge() | Assignment / annotation | Updates self.bridge from CvBridge(). | Evaluated in ImageDebugNode.__init__; state changes may affect later calls. | self.bridge |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | self.image_sub = self.create_subscription( | Subscription registration | Registers a reader and hands compatible received messages to the configured callback. | Image, self.input_topic, self.image_callback, 10. Runs in ImageDebugNode.__init__. | self.create_subscription |
| 53 | Image, | Statement / continuation | Contributes Image, to the surrounding expression, declaration or configuration. | Interpreted in ImageDebugNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 54 | self.input_topic, | Statement / continuation | Contributes self.input_topic, to the surrounding expression, declaration or configuration. | Interpreted in ImageDebugNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 55 | self.image_callback, | Statement / continuation | Contributes self.image_callback, to the surrounding expression, declaration or configuration. | Interpreted in ImageDebugNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 56 | 10, | Statement / continuation | Contributes 10, to the surrounding expression, declaration or configuration. | Interpreted in ImageDebugNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 57 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | self.debug_pub = self.create_publisher( | Publisher registration | Registers a writer with the selected message type, topic and QoS. Messages are sent by a separate publish call. | Image, self.debug_image_topic, 10. Runs in ImageDebugNode.__init__. | self.create_publisher |
| 60 | Image, | Statement / continuation | Contributes Image, to the surrounding expression, declaration or configuration. | Interpreted in ImageDebugNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 61 | self.debug_image_topic, | Statement / continuation | Contributes self.debug_image_topic, to the surrounding expression, declaration or configuration. | Interpreted in ImageDebugNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 62 | 10, | Statement / continuation | Contributes 10, to the surrounding expression, declaration or configuration. | Interpreted in ImageDebugNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 63 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 | self.frame_count = 0 | Assignment / annotation | Updates self.frame_count from 0. | Evaluated in ImageDebugNode.__init__; state changes may affect later calls. | self.frame_count |
| 66 | self.last_time = time.time() | Assignment / annotation | Updates self.last_time from time.time(). | Evaluated in ImageDebugNode.__init__; state changes may affect later calls. | self.last_time |
| 67 | self.fps = 0.0 | Assignment / annotation | Updates self.fps from 0.0. | Evaluated in ImageDebugNode.__init__; state changes may affect later calls. | self.fps |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 | self.get_logger().info("Image Debug Node started") | Function or method call | Applies self.get_logger().info to 'Image Debug Node started'. | Runs when ImageDebugNode.__init__ reaches the expression. | self.get_logger().info |
| 70 | self.get_logger().info(f"Subscribing: {self.input_topic}") | Function or method call | Applies self.get_logger().info to f'Subscribing: {self.input_topic}'. | Runs when ImageDebugNode.__init__ reaches the expression. | self.get_logger().info |
| 71 | self.get_logger().info(f"Publishing:  {self.debug_image_topic}") | Function or method call | Applies self.get_logger().info to f'Publishing: {self.debug_image_topic}'. | Runs when ImageDebugNode.__init__ reaches the expression. | self.get_logger().info |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 | def image_callback(self, msg: Image): | Function definition | Binds image_callback with arguments self, msg: Image . | Defines the callable during module or class initialization; body runs on invocation. | image_callback |
| 74 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in ImageDebugNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 75 | cv_image = self.bridge.imgmsg_to_cv2( | Assignment / annotation | Updates cv_image from self.bridge.imgmsg_to_cv2(msg, desired_encoding='bgr8'). | Evaluated in ImageDebugNode.image_callback; state changes may affect later calls. | cv_image |
| 76 | msg, | Statement / continuation | Contributes msg, to the surrounding expression, declaration or configuration. | Interpreted in ImageDebugNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 77 | desired_encoding="bgr8", | Statement / continuation | Contributes desired_encoding="bgr8", to the surrounding expression, declaration or configuration. | Interpreted in ImageDebugNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 78 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 79 | except CvBridgeError as error: | Statement / continuation | Contributes except CvBridgeError as error: to the surrounding expression, declaration or configuration. | Interpreted in ImageDebugNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 80 | self.get_logger().error(f"cv_bridge error: {error}") | Function or method call | Applies self.get_logger().error to f'cv_bridge error: {error}'. | Runs when ImageDebugNode.image_callback reaches the expression. | self.get_logger().error |
| 81 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 | self.frame_count += 1 | Assignment / annotation | Updates self.frame_count from 1. | Evaluated in ImageDebugNode.image_callback; state changes may affect later calls. | self.frame_count |
| 84 | now = time.time() | Assignment / annotation | Updates now from time.time(). | Evaluated in ImageDebugNode.image_callback; state changes may affect later calls. | now |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 | if now - self.last_time &gt;= 1.0: | Conditional | Checks now - self.last_time &gt;= 1.0. | Only the matching branch executes in ImageDebugNode.image_callback. | Branch body |
| 87 | self.fps = self.frame_count / (now - self.last_time) | Assignment / annotation | Updates self.fps from self.frame_count / (now - self.last_time). | Evaluated in ImageDebugNode.image_callback; state changes may affect later calls. | self.fps |
| 88 | self.frame_count = 0 | Assignment / annotation | Updates self.frame_count from 0. | Evaluated in ImageDebugNode.image_callback; state changes may affect later calls. | self.frame_count |
| 89 | self.last_time = now | Assignment / annotation | Updates self.last_time from now. | Evaluated in ImageDebugNode.image_callback; state changes may affect later calls. | self.last_time |
| 90 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 91 | height, width = cv_image.shape[:2] | Assignment / annotation | Updates (height, width) from cv_image.shape[:2]. | Evaluated in ImageDebugNode.image_callback; state changes may affect later calls. | (height, width) |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | cv2.putText( | Function or method call | Applies cv2.putText to cv_image, 'Humanoid Phase 14 Step 06', (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 1.0, (0, 255, 0), 2. | Runs when ImageDebugNode.image_callback reaches the expression. | cv2.putText |
| 94 | cv_image, | Statement / continuation | Contributes cv_image, to the surrounding expression, declaration or configuration. | Interpreted in ImageDebugNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 95 | "Humanoid Phase 14 Step 06", | Statement / continuation | Contributes "Humanoid Phase 14 Step 06", to the surrounding expression, declaration or configuration. | Interpreted in ImageDebugNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 96 | (20, 40), | Statement / continuation | Contributes (20, 40), to the surrounding expression, declaration or configuration. | Interpreted in ImageDebugNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 97 | cv2.FONT_HERSHEY_SIMPLEX, | Statement / continuation | Contributes cv2.FONT_HERSHEY_SIMPLEX, to the surrounding expression, declaration or configuration. | Interpreted in ImageDebugNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 98 | 1.0, | Statement / continuation | Contributes 1.0, to the surrounding expression, declaration or configuration. | Interpreted in ImageDebugNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 99 | (0, 255, 0), | Statement / continuation | Contributes (0, 255, 0), to the surrounding expression, declaration or configuration. | Interpreted in ImageDebugNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 100 | 2, | Statement / continuation | Contributes 2, to the surrounding expression, declaration or configuration. | Interpreted in ImageDebugNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 101 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 102 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 103 | cv2.putText( | Function or method call | Applies cv2.putText to cv_image, f'Image OK size={width}x{height} fps={self.fps:.1f}', (20, 80), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2. | Runs when ImageDebugNode.image_callback reaches the expression. | cv2.putText |
| 104 | cv_image, | Statement / continuation | Contributes cv_image, to the surrounding expression, declaration or configuration. | Interpreted in ImageDebugNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 105 | f"Image OK  size={width}x{height}  fps={self.fps:.1f}", | Statement / continuation | Contributes f"Image OK size={width}x{height} fps={self.fps:.1f}", to the surrounding expression, declaration or configuration. | Interpreted in ImageDebugNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 106 | (20, 80), | Statement / continuation | Contributes (20, 80), to the surrounding expression, declaration or configuration. | Interpreted in ImageDebugNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 107 | cv2.FONT_HERSHEY_SIMPLEX, | Statement / continuation | Contributes cv2.FONT_HERSHEY_SIMPLEX, to the surrounding expression, declaration or configuration. | Interpreted in ImageDebugNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 108 | 0.8, | Statement / continuation | Contributes 0.8, to the surrounding expression, declaration or configuration. | Interpreted in ImageDebugNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 109 | (0, 255, 0), | Statement / continuation | Contributes (0, 255, 0), to the surrounding expression, declaration or configuration. | Interpreted in ImageDebugNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 110 | 2, | Statement / continuation | Contributes 2, to the surrounding expression, declaration or configuration. | Interpreted in ImageDebugNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 111 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 112 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 113 | cv2.circle( | Function or method call | Applies cv2.circle to cv_image, (width // 2, height // 2), 6, (0, 0, 255), -1. | Runs when ImageDebugNode.image_callback reaches the expression. | cv2.circle |
| 114 | cv_image, | Statement / continuation | Contributes cv_image, to the surrounding expression, declaration or configuration. | Interpreted in ImageDebugNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 115 | (width // 2, height // 2), | Statement / continuation | Contributes (width // 2, height // 2), to the surrounding expression, declaration or configuration. | Interpreted in ImageDebugNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 116 | 6, | Statement / continuation | Contributes 6, to the surrounding expression, declaration or configuration. | Interpreted in ImageDebugNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 117 | (0, 0, 255), | Statement / continuation | Contributes (0, 0, 255), to the surrounding expression, declaration or configuration. | Interpreted in ImageDebugNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 118 | -1, | Statement / continuation | Contributes -1, to the surrounding expression, declaration or configuration. | Interpreted in ImageDebugNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 119 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 120 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 121 | cv2.putText( | Function or method call | Applies cv2.putText to cv_image, 'camera center', (width // 2 + 10, height // 2), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255), 2. | Runs when ImageDebugNode.image_callback reaches the expression. | cv2.putText |
| 122 | cv_image, | Statement / continuation | Contributes cv_image, to the surrounding expression, declaration or configuration. | Interpreted in ImageDebugNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 123 | "camera center", | Statement / continuation | Contributes "camera center", to the surrounding expression, declaration or configuration. | Interpreted in ImageDebugNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 124 | (width // 2 + 10, height // 2), | Statement / continuation | Contributes (width // 2 + 10, height // 2), to the surrounding expression, declaration or configuration. | Interpreted in ImageDebugNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 125 | cv2.FONT_HERSHEY_SIMPLEX, | Statement / continuation | Contributes cv2.FONT_HERSHEY_SIMPLEX, to the surrounding expression, declaration or configuration. | Interpreted in ImageDebugNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 126 | 0.6, | Statement / continuation | Contributes 0.6, to the surrounding expression, declaration or configuration. | Interpreted in ImageDebugNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 127 | (0, 0, 255), | Statement / continuation | Contributes (0, 0, 255), to the surrounding expression, declaration or configuration. | Interpreted in ImageDebugNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 128 | 2, | Statement / continuation | Contributes 2, to the surrounding expression, declaration or configuration. | Interpreted in ImageDebugNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 129 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 130 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 131 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in ImageDebugNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 132 | debug_msg = self.bridge.cv2_to_imgmsg( | Assignment / annotation | Updates debug_msg from self.bridge.cv2_to_imgmsg(cv_image, encoding='bgr8'). | Evaluated in ImageDebugNode.image_callback; state changes may affect later calls. | debug_msg |
| 133 | cv_image, | Statement / continuation | Contributes cv_image, to the surrounding expression, declaration or configuration. | Interpreted in ImageDebugNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 134 | encoding="bgr8", | Statement / continuation | Contributes encoding="bgr8", to the surrounding expression, declaration or configuration. | Interpreted in ImageDebugNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 135 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 136 | except CvBridgeError as error: | Statement / continuation | Contributes except CvBridgeError as error: to the surrounding expression, declaration or configuration. | Interpreted in ImageDebugNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 137 | self.get_logger().error(f"cv_bridge publish error: {error}") | Function or method call | Applies self.get_logger().error to f'cv_bridge publish error: {error}'. | Runs when ImageDebugNode.image_callback reaches the expression. | self.get_logger().error |
| 138 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 139 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 140 | debug_msg.header = msg.header | Assignment / annotation | Updates debug_msg.header from msg.header. | Evaluated in ImageDebugNode.image_callback; state changes may affect later calls. | debug_msg.header |
| 141 | self.debug_pub.publish(debug_msg) | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | debug_msg. Runs in ImageDebugNode.image_callback. | self.debug_pub.publish |
| 142 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 143 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 144 | def main(args=None): | Function definition | Binds main with arguments args=None . | Defines the callable during module or class initialization; body runs on invocation. | main |
| 145 | rclpy.init(args=args) | Function or method call | Applies rclpy.init to the configured arguments. | Runs when main reaches the expression. | rclpy.init |
| 146 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 147 | node = ImageDebugNode() | Assignment / annotation | Updates node from ImageDebugNode(). | Evaluated in main; state changes may affect later calls. | node |
| 148 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 149 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 150 | rclpy.spin(node) | API call | Invokes rclpy.spin with the resolved arguments. | node. Runs in main. | rclpy.spin |
| 151 | except KeyboardInterrupt: | Statement / continuation | Contributes except KeyboardInterrupt: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 152 | pass | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 153 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 154 | node.destroy_node() | Function or method call | Applies node.destroy_node to the configured arguments. | Runs when main reaches the expression. | node.destroy_node |
| 155 | rclpy.shutdown() | Function or method call | Applies rclpy.shutdown to the configured arguments. | Runs when main reaches the expression. | rclpy.shutdown |
| 156 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 157 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 158 | if __name__ == "__main__": | Conditional | Checks __name__ == '__main__'. | Only the matching branch executes in module / file scope. | Branch body |
| 159 | main() | Function or method call | Applies main to the configured arguments. | Runs when module / file scope reaches the expression. | main |

<a id="f-f57f23ecd4f5de"></a>

#### 10.56 Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/image_sequence_camera_node.py

- Package and format booster_t2_perception · python · mode depends on caller. 56 lines.
- Role Compatibility entry point for the humanoid camera slideshow..
- Entry Python import / console entry point if registered.
- References [Booster_T2/dashboard/backend/app/main.py](part_036.md#f-d38f9ff942dcd6), [Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/extended_camera_node.py](part_001.md#f-3a0d821d99c92f), [Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/paths.py](#f-a4a34ea45a117d).
- Referenced by No incoming static filename match.
- Definitions FakeCameraNode L11, main L51, __init__ L16, publisher_parameters L20, configure_source L28, resize_image L36, sequence_frame_index L39.

**Original source with line numbers**

```python
    1  """Compatibility entry point for the humanoid camera slideshow."""
    2  
    3  import math
    4  import time
    5  
    6  from booster_t2_perception.extended_camera_node import ExtendedCameraNode
    7  from booster_t2_perception.extended_camera_node import main as run_camera
    8  from booster_t2_perception.paths import package_share
    9  
   10  
   11  class FakeCameraNode(ExtendedCameraNode):
   12      """Use the shared camera with the legacy ROS parameters and native images."""
   13  
   14      IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png"}
   15  
   16      def __init__(self):
   17          super().__init__(qos=10)
   18          self.last_switch = self.start_time
   19  
   20      def publisher_parameters(self):
   21          fps = self.declare_parameter("publish_rate_hz", 20.0).value
   22          topic = self.declare_parameter("output_topic", "/camera/color/image_raw").value
   23          frame_id = self.declare_parameter("frame_id", "camera_color_optical_frame").value
   24          if not math.isfinite(fps) or fps <= 0:
   25              fps = 10.0
   26          return fps, topic, frame_id
   27  
   28      def configure_source(self):
   29          self.mode = "sequence"
   30          self.source = self.declare_parameter(
   31              "image_directory", str(package_share() / "test_images")
   32          ).value
   33          hold = self.declare_parameter("image_hold_sec", 20.0).value
   34          self.sequence_interval = hold if math.isfinite(hold) and hold > 0 else 20.0
   35  
   36      def resize_image(self, image):
   37          return image
   38  
   39      def sequence_frame_index(self):
   40          if self.sequence_index < 0:
   41              return 0
   42  
   43          now = time.monotonic()
   44          if now - self.last_switch >= self.sequence_interval:
   45              self.last_switch = now
   46              return (self.sequence_index + 1) % len(self.sequence_images)
   47  
   48          return self.sequence_index
   49  
   50  
   51  def main(args=None):
   52      run_camera(args, node_type=FakeCameraNode)
   53  
   54  
   55  if __name__ == "__main__":
   56      main()
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Compatibility entry point for the humanoid camera slideshow.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | import math | Python import | import math | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | from booster_t2_perception.extended_camera_node import ExtendedCameraNode | Python import | from booster_t2_perception.extended_camera_node import ExtendedCameraNode | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 | from booster_t2_perception.extended_camera_node import main as run_camera | Python import | from booster_t2_perception.extended_camera_node import main as run_camera | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 | from booster_t2_perception.paths import package_share | Python import | from booster_t2_perception.paths import package_share | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | class FakeCameraNode(ExtendedCameraNode): | Class definition | Binds FakeCameraNode with bases ExtendedCameraNode. | Class body is evaluated when the definition is reached. | FakeCameraNode |
| 12 | """Use the shared camera with the legacy ROS parameters and native images.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png"} | Assignment / annotation | Updates IMAGE_EXTENSIONS from {'.jpg', '.jpeg', '.png'}. | Evaluated in FakeCameraNode; state changes may affect later calls. | IMAGE_EXTENSIONS |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | def __init__(self): | Function definition | Binds __init__ with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 17 | super().__init__(qos=10) | Function or method call | Applies super().__init__ to the configured arguments. | Runs when FakeCameraNode.__init__ reaches the expression. | super().__init__ |
| 18 | self.last_switch = self.start_time | Assignment / annotation | Updates self.last_switch from self.start_time. | Evaluated in FakeCameraNode.__init__; state changes may affect later calls. | self.last_switch |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | def publisher_parameters(self): | Function definition | Binds publisher_parameters with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | publisher_parameters |
| 21 | fps = self.declare_parameter("publish_rate_hz", 20.0).value | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'publish_rate_hz', 20.0. Runs in FakeCameraNode.publisher_parameters. | self.declare_parameter |
| 22 | topic = self.declare_parameter("output_topic", "/camera/color/image_raw").value | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'output_topic', '/camera/color/image_raw'. Runs in FakeCameraNode.publisher_parameters. | self.declare_parameter |
| 23 | frame_id = self.declare_parameter("frame_id", "camera_color_optical_frame").value | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'frame_id', 'camera_color_optical_frame'. Runs in FakeCameraNode.publisher_parameters. | self.declare_parameter |
| 24 | if not math.isfinite(fps) or fps &lt;= 0: | Conditional | Checks not math.isfinite(fps) or fps &lt;= 0. | Only the matching branch executes in FakeCameraNode.publisher_parameters. | Branch body |
| 25 | fps = 10.0 | Assignment / annotation | Updates fps from 10.0. | Evaluated in FakeCameraNode.publisher_parameters; state changes may affect later calls. | fps |
| 26 | return fps, topic, frame_id | Return | Exits with (fps, topic, frame_id). | Control and any result return to the caller. | Caller |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | def configure_source(self): | Function definition | Binds configure_source with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | configure_source |
| 29 | self.mode = "sequence" | Assignment / annotation | Updates self.mode from 'sequence'. | Evaluated in FakeCameraNode.configure_source; state changes may affect later calls. | self.mode |
| 30 | self.source = self.declare_parameter( | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'image_directory', str(package_share() / 'test_images'). Runs in FakeCameraNode.configure_source. | self.declare_parameter |
| 31 | "image_directory", str(package_share() / "test_images") | Function or method call | Applies str to package_share() / 'test_images'. | Runs when FakeCameraNode.configure_source reaches the expression. | str |
| 32 | ).value | Statement / continuation | Contributes ).value to the surrounding expression, declaration or configuration. | Interpreted in FakeCameraNode.configure_source; effects depend on adjacent lines. | Enclosing construct |
| 33 | hold = self.declare_parameter("image_hold_sec", 20.0).value | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'image_hold_sec', 20.0. Runs in FakeCameraNode.configure_source. | self.declare_parameter |
| 34 | self.sequence_interval = hold if math.isfinite(hold) and hold &gt; 0 else 20.0 | Assignment / annotation | Updates self.sequence_interval from hold if math.isfinite(hold) and hold &gt; 0 else 20.0. | Evaluated in FakeCameraNode.configure_source; state changes may affect later calls. | self.sequence_interval |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | def resize_image(self, image): | Function definition | Binds resize_image with arguments self, image . | Defines the callable during module or class initialization; body runs on invocation. | resize_image |
| 37 | return image | Return | Exits with image. | Control and any result return to the caller. | Caller |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | def sequence_frame_index(self): | Function definition | Binds sequence_frame_index with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | sequence_frame_index |
| 40 | if self.sequence_index &lt; 0: | Conditional | Checks self.sequence_index &lt; 0. | Only the matching branch executes in FakeCameraNode.sequence_frame_index. | Branch body |
| 41 | return 0 | Return | Exits with 0. | Control and any result return to the caller. | Caller |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | now = time.monotonic() | Assignment / annotation | Updates now from time.monotonic(). | Evaluated in FakeCameraNode.sequence_frame_index; state changes may affect later calls. | now |
| 44 | if now - self.last_switch &gt;= self.sequence_interval: | Conditional | Checks now - self.last_switch &gt;= self.sequence_interval. | Only the matching branch executes in FakeCameraNode.sequence_frame_index. | Branch body |
| 45 | self.last_switch = now | Assignment / annotation | Updates self.last_switch from now. | Evaluated in FakeCameraNode.sequence_frame_index; state changes may affect later calls. | self.last_switch |
| 46 | return (self.sequence_index + 1) % len(self.sequence_images) | Return | Exits with (self.sequence_index + 1) % len(self.sequence_images). | Control and any result return to the caller. | Caller |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | return self.sequence_index | Return | Exits with self.sequence_index. | Control and any result return to the caller. | Caller |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | def main(args=None): | Function definition | Binds main with arguments args=None . | Defines the callable during module or class initialization; body runs on invocation. | main |
| 52 | run_camera(args, node_type=FakeCameraNode) | Function or method call | Applies run_camera to args. | Runs when main reaches the expression. | run_camera |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | if __name__ == "__main__": | Conditional | Checks __name__ == '__main__'. | Only the matching branch executes in module / file scope. | Branch body |
| 56 | main() | Function or method call | Applies main to the configured arguments. | Runs when module / file scope reaches the expression. | main |

<a id="f-d27494d4341cea"></a>

#### 10.57 Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/object_detection_node.py

- Package and format booster_t2_perception · python · mode depends on caller. 224 lines.
- Role object detection node — ROS 2 node, interface, configuration or launch support.
- Entry Python import / console entry point if registered.
- References [Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/paths.py](#f-a4a34ea45a117d).
- Referenced by No incoming static filename match.
- Definitions YoloObjectDetectionNode L18, main L209, __init__ L30, get_class_name L116, image_callback L127.

**Original source with line numbers**

```python
    1  #!/usr/bin/env python3
    2  
    3  import json
    4  from pathlib import Path
    5  
    6  import rclpy
    7  from rclpy.node import Node
    8  
    9  from sensor_msgs.msg import Image
   10  from std_msgs.msg import String
   11  from cv_bridge import CvBridge
   12  
   13  from ultralytics import YOLO
   14  
   15  from booster_t2_perception.paths import package_share
   16  
   17  
   18  class YoloObjectDetectionNode(Node):
   19      """
   20      Perception-Layer YOLO object detection node.
   21  
   22      Subscribes:
   23          /camera/color/image_raw       sensor_msgs/Image
   24  
   25      Publishes:
   26          /perception/objects           std_msgs/String, JSON
   27          /perception/debug_image       sensor_msgs/Image
   28      """
   29  
   30      def __init__(self):
   31          super().__init__("object_detection_node")
   32  
   33          # ------------------------------------------------------------
   34          # Parameters
   35          # ------------------------------------------------------------
   36          self.declare_parameter("model_path", str(package_share() / "models/yolo26m-objv1-150.pt"))
   37          self.declare_parameter("input_image_topic", "/camera/color/image_raw")
   38          self.declare_parameter("objects_topic", "/perception/objects")
   39          self.declare_parameter("debug_image_topic", "/perception/debug_image")
   40          self.declare_parameter("confidence_threshold", 0.25)
   41          self.declare_parameter("image_size", 640)
   42          self.declare_parameter("process_every_n_frames", 5)
   43          self.declare_parameter("publish_debug_image", True)
   44  
   45          self.model_path = self.get_parameter("model_path").value
   46          self.input_image_topic = self.get_parameter("input_image_topic").value
   47          self.objects_topic = self.get_parameter("objects_topic").value
   48          self.debug_image_topic = self.get_parameter("debug_image_topic").value
   49          self.confidence_threshold = float(
   50              self.get_parameter("confidence_threshold").value
   51          )
   52          self.image_size = int(self.get_parameter("image_size").value)
   53          self.process_every_n_frames = int(
   54              self.get_parameter("process_every_n_frames").value
   55          )
   56          self.publish_debug_image = bool(
   57              self.get_parameter("publish_debug_image").value
   58          )
   59  
   60          if self.process_every_n_frames < 1:
   61              self.process_every_n_frames = 1
   62  
   63          # ------------------------------------------------------------
   64          # Offline model check
   65          # ------------------------------------------------------------
   66          model_file = Path(self.model_path)
   67  
   68          if not model_file.exists():
   69              raise FileNotFoundError(
   70                  f"YOLO model file not found: {self.model_path}"
   71              )
   72  
   73          self.get_logger().info("Loading YOLO model...")
   74          self.get_logger().info(f"Model path: {self.model_path}")
   75  
   76          self.model = YOLO(self.model_path)
   77  
   78          self.get_logger().info("YOLO model loaded successfully.")
   79  
   80          # ------------------------------------------------------------
   81          # ROS interfaces
   82          # ------------------------------------------------------------
   83          self.bridge = CvBridge()
   84  
   85          self.objects_pub = self.create_publisher(
   86              String,
   87              self.objects_topic,
   88              10
   89          )
   90  
   91          self.debug_image_pub = self.create_publisher(
   92              Image,
   93              self.debug_image_topic,
   94              10
   95          )
   96  
   97          self.image_sub = self.create_subscription(
   98              Image,
   99              self.input_image_topic,
  100              self.image_callback,
  101              10
  102          )
  103  
  104          self.frame_count = 0
  105  
  106          self.get_logger().info("YOLO object detection node started.")
  107          self.get_logger().info(f"Subscribe image topic: {self.input_image_topic}")
  108          self.get_logger().info(f"Publish objects topic: {self.objects_topic}")
  109          self.get_logger().info(f"Publish debug image topic: {self.debug_image_topic}")
  110          self.get_logger().info(f"Confidence threshold: {self.confidence_threshold}")
  111          self.get_logger().info(f"Image size: {self.image_size}")
  112          self.get_logger().info(
  113              f"Process every N frames: {self.process_every_n_frames}"
  114          )
  115  
  116      def get_class_name(self, class_id):
  117          names = self.model.names
  118  
  119          if isinstance(names, dict):
  120              return names.get(class_id, str(class_id))
  121  
  122          if isinstance(names, list) and class_id < len(names):
  123              return names[class_id]
  124  
  125          return str(class_id)
  126  
  127      def image_callback(self, msg):
  128          self.frame_count += 1
  129  
  130          if self.frame_count % self.process_every_n_frames != 0:
  131              return
  132  
  133          try:
  134              # Convert ROS image to OpenCV BGR image.
  135              cv_image = self.bridge.imgmsg_to_cv2(
  136                  msg,
  137                  desired_encoding="bgr8"
  138              )
  139  
  140              height, width = cv_image.shape[:2]
  141  
  142              # Run YOLO inference.
  143              results = self.model.predict(
  144                  source=cv_image,
  145                  conf=self.confidence_threshold,
  146                  imgsz=self.image_size,
  147                  verbose=False
  148              )
  149  
  150              result = results[0]
  151  
  152              detections = []
  153  
  154              for box in result.boxes:
  155                  xyxy = box.xyxy[0].cpu().numpy().tolist()
  156                  class_id = int(box.cls[0].item())
  157                  confidence = float(box.conf[0].item())
  158                  class_name = self.get_class_name(class_id)
  159  
  160                  detection = {
  161                      "class_id": class_id,
  162                      "class_name": class_name,
  163                      "confidence": confidence,
  164                      "bbox_xyxy": {
  165                          "x1": float(xyxy[0]),
  166                          "y1": float(xyxy[1]),
  167                          "x2": float(xyxy[2]),
  168                          "y2": float(xyxy[3])
  169                      }
  170                  }
  171  
  172                  detections.append(detection)
  173  
  174              # Publish JSON object result.
  175              output = {
  176                  "stamp": {
  177                      "sec": msg.header.stamp.sec,
  178                      "nanosec": msg.header.stamp.nanosec
  179                  },
  180                  "frame_id": msg.header.frame_id,
  181                  "image_width": width,
  182                  "image_height": height,
  183                  "detections": detections
  184              }
  185  
  186              objects_msg = String()
  187              objects_msg.data = json.dumps(output)
  188              self.objects_pub.publish(objects_msg)
  189  
  190              # Publish debug image.
  191              if self.publish_debug_image:
  192                  annotated_image = result.plot()
  193  
  194                  debug_msg = self.bridge.cv2_to_imgmsg(
  195                      annotated_image,
  196                      encoding="bgr8"
  197                  )
  198                  debug_msg.header = msg.header
  199                  self.debug_image_pub.publish(debug_msg)
  200  
  201              if detections:
  202                  detected_names = [d["class_name"] for d in detections]
  203                  self.get_logger().info(f"Detected: {detected_names}")
  204  
  205          except Exception as error:
  206              self.get_logger().error(f"YOLO detection failed: {error}")
  207  
  208  
  209  def main(args=None):
  210      rclpy.init(args=args)
  211  
  212      node = YoloObjectDetectionNode()
  213  
  214      try:
  215          rclpy.spin(node)
  216      except KeyboardInterrupt:
  217          pass
  218      finally:
  219          node.destroy_node()
  220          rclpy.shutdown()
  221  
  222  
  223  if __name__ == "__main__":
  224      main()
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #!/usr/bin/env python3 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | import json | Python import | import json | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | import rclpy | Python import | import rclpy | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 | from rclpy.node import Node | Python import | from rclpy.node import Node | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | from sensor_msgs.msg import Image | Python import | from sensor_msgs.msg import Image | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 | from std_msgs.msg import String | Python import | from std_msgs.msg import String | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 | from cv_bridge import CvBridge | Python import | from cv_bridge import CvBridge | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | from ultralytics import YOLO | Python import | from ultralytics import YOLO | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | from booster_t2_perception.paths import package_share | Python import | from booster_t2_perception.paths import package_share | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | class YoloObjectDetectionNode(Node): | Class definition | Binds YoloObjectDetectionNode with bases Node. | Class body is evaluated when the definition is reached. | YoloObjectDetectionNode |
| 19 | """ | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 20 | Perception-Layer YOLO object detection node. | Statement / continuation | Contributes Perception-Layer YOLO object detection node. to the surrounding expression, declaration or configuration. | Interpreted in YoloObjectDetectionNode; effects depend on adjacent lines. | Enclosing construct |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | Subscribes: | Statement / continuation | Contributes Subscribes: to the surrounding expression, declaration or configuration. | Interpreted in YoloObjectDetectionNode; effects depend on adjacent lines. | Enclosing construct |
| 23 | /camera/color/image_raw       sensor_msgs/Image | Statement / continuation | Contributes /camera/color/image_raw sensor_msgs/Image to the surrounding expression, declaration or configuration. | Interpreted in YoloObjectDetectionNode; effects depend on adjacent lines. | Enclosing construct |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | Publishes: | Statement / continuation | Contributes Publishes: to the surrounding expression, declaration or configuration. | Interpreted in YoloObjectDetectionNode; effects depend on adjacent lines. | Enclosing construct |
| 26 | /perception/objects           std_msgs/String, JSON | Statement / continuation | Contributes /perception/objects std_msgs/String, JSON to the surrounding expression, declaration or configuration. | Interpreted in YoloObjectDetectionNode; effects depend on adjacent lines. | Enclosing construct |
| 27 | /perception/debug_image       sensor_msgs/Image | Statement / continuation | Contributes /perception/debug_image sensor_msgs/Image to the surrounding expression, declaration or configuration. | Interpreted in YoloObjectDetectionNode; effects depend on adjacent lines. | Enclosing construct |
| 28 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in YoloObjectDetectionNode; effects depend on adjacent lines. | Enclosing construct |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | def __init__(self): | Function definition | Binds __init__ with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 31 | super().__init__("object_detection_node") | Function or method call | Applies super().__init__ to 'object_detection_node'. | Runs when YoloObjectDetectionNode.__init__ reaches the expression. | super().__init__ |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | # ------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 34 | # Parameters | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 35 | # ------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 36 | self.declare_parameter("model_path", str(package_share() / "models/yolo26m-objv1-150.pt")) | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'model_path', str(package_share() / 'models/yolo26m-objv1-150.pt'). Runs in YoloObjectDetectionNode.__init__. | self.declare_parameter |
| 37 | self.declare_parameter("input_image_topic", "/camera/color/image_raw") | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'input_image_topic', '/camera/color/image_raw'. Runs in YoloObjectDetectionNode.__init__. | self.declare_parameter |
| 38 | self.declare_parameter("objects_topic", "/perception/objects") | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'objects_topic', '/perception/objects'. Runs in YoloObjectDetectionNode.__init__. | self.declare_parameter |
| 39 | self.declare_parameter("debug_image_topic", "/perception/debug_image") | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'debug_image_topic', '/perception/debug_image'. Runs in YoloObjectDetectionNode.__init__. | self.declare_parameter |
| 40 | self.declare_parameter("confidence_threshold", 0.25) | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'confidence_threshold', 0.25. Runs in YoloObjectDetectionNode.__init__. | self.declare_parameter |
| 41 | self.declare_parameter("image_size", 640) | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'image_size', 640. Runs in YoloObjectDetectionNode.__init__. | self.declare_parameter |
| 42 | self.declare_parameter("process_every_n_frames", 5) | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'process_every_n_frames', 5. Runs in YoloObjectDetectionNode.__init__. | self.declare_parameter |
| 43 | self.declare_parameter("publish_debug_image", True) | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'publish_debug_image', True. Runs in YoloObjectDetectionNode.__init__. | self.declare_parameter |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | self.model_path = self.get_parameter("model_path").value | ROS parameter lookup | Reads the current configured value. | 'model_path'. Runs in YoloObjectDetectionNode.__init__. | self.get_parameter |
| 46 | self.input_image_topic = self.get_parameter("input_image_topic").value | ROS parameter lookup | Reads the current configured value. | 'input_image_topic'. Runs in YoloObjectDetectionNode.__init__. | self.get_parameter |
| 47 | self.objects_topic = self.get_parameter("objects_topic").value | ROS parameter lookup | Reads the current configured value. | 'objects_topic'. Runs in YoloObjectDetectionNode.__init__. | self.get_parameter |
| 48 | self.debug_image_topic = self.get_parameter("debug_image_topic").value | ROS parameter lookup | Reads the current configured value. | 'debug_image_topic'. Runs in YoloObjectDetectionNode.__init__. | self.get_parameter |
| 49 | self.confidence_threshold = float( | Assignment / annotation | Updates self.confidence_threshold from float(self.get_parameter('confidence_threshold').value). | Evaluated in YoloObjectDetectionNode.__init__; state changes may affect later calls. | self.confidence_threshold |
| 50 | self.get_parameter("confidence_threshold").value | ROS parameter lookup | Reads the current configured value. | 'confidence_threshold'. Runs in YoloObjectDetectionNode.__init__. | self.get_parameter |
| 51 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 52 | self.image_size = int(self.get_parameter("image_size").value) | ROS parameter lookup | Reads the current configured value. | 'image_size'. Runs in YoloObjectDetectionNode.__init__. | self.get_parameter |
| 53 | self.process_every_n_frames = int( | Assignment / annotation | Updates self.process_every_n_frames from int(self.get_parameter('process_every_n_frames').value). | Evaluated in YoloObjectDetectionNode.__init__; state changes may affect later calls. | self.process_every_n_frames |
| 54 | self.get_parameter("process_every_n_frames").value | ROS parameter lookup | Reads the current configured value. | 'process_every_n_frames'. Runs in YoloObjectDetectionNode.__init__. | self.get_parameter |
| 55 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 56 | self.publish_debug_image = bool( | Assignment / annotation | Updates self.publish_debug_image from bool(self.get_parameter('publish_debug_image').value). | Evaluated in YoloObjectDetectionNode.__init__; state changes may affect later calls. | self.publish_debug_image |
| 57 | self.get_parameter("publish_debug_image").value | ROS parameter lookup | Reads the current configured value. | 'publish_debug_image'. Runs in YoloObjectDetectionNode.__init__. | self.get_parameter |
| 58 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | if self.process_every_n_frames &lt; 1: | Conditional | Checks self.process_every_n_frames &lt; 1. | Only the matching branch executes in YoloObjectDetectionNode.__init__. | Branch body |
| 61 | self.process_every_n_frames = 1 | Assignment / annotation | Updates self.process_every_n_frames from 1. | Evaluated in YoloObjectDetectionNode.__init__; state changes may affect later calls. | self.process_every_n_frames |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 | # ------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 64 | # Offline model check | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 65 | # ------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 66 | model_file = Path(self.model_path) | Assignment / annotation | Updates model_file from Path(self.model_path). | Evaluated in YoloObjectDetectionNode.__init__; state changes may affect later calls. | model_file |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | if not model_file.exists(): | Conditional | Checks not model_file.exists(). | Only the matching branch executes in YoloObjectDetectionNode.__init__. | Branch body |
| 69 | raise FileNotFoundError( | Exception | Raises FileNotFoundError(f'YOLO model file not found: {self.model_path}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 70 | f"YOLO model file not found: {self.model_path}" | Statement / continuation | Contributes f"YOLO model file not found: {self.model_path}" to the surrounding expression, declaration or configuration. | Interpreted in YoloObjectDetectionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 71 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 | self.get_logger().info("Loading YOLO model...") | Function or method call | Applies self.get_logger().info to 'Loading YOLO model...'. | Runs when YoloObjectDetectionNode.__init__ reaches the expression. | self.get_logger().info |
| 74 | self.get_logger().info(f"Model path: {self.model_path}") | Function or method call | Applies self.get_logger().info to f'Model path: {self.model_path}'. | Runs when YoloObjectDetectionNode.__init__ reaches the expression. | self.get_logger().info |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 | self.model = YOLO(self.model_path) | Assignment / annotation | Updates self.model from YOLO(self.model_path). | Evaluated in YoloObjectDetectionNode.__init__; state changes may affect later calls. | self.model |
| 77 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 78 | self.get_logger().info("YOLO model loaded successfully.") | Function or method call | Applies self.get_logger().info to 'YOLO model loaded successfully.'. | Runs when YoloObjectDetectionNode.__init__ reaches the expression. | self.get_logger().info |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 | # ------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 81 | # ROS interfaces | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 82 | # ------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 83 | self.bridge = CvBridge() | Assignment / annotation | Updates self.bridge from CvBridge(). | Evaluated in YoloObjectDetectionNode.__init__; state changes may affect later calls. | self.bridge |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 | self.objects_pub = self.create_publisher( | Publisher registration | Registers a writer with the selected message type, topic and QoS. Messages are sent by a separate publish call. | String, self.objects_topic, 10. Runs in YoloObjectDetectionNode.__init__. | self.create_publisher |
| 86 | String, | Statement / continuation | Contributes String, to the surrounding expression, declaration or configuration. | Interpreted in YoloObjectDetectionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 87 | self.objects_topic, | Statement / continuation | Contributes self.objects_topic, to the surrounding expression, declaration or configuration. | Interpreted in YoloObjectDetectionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 88 | 10 | Statement / continuation | Contributes 10 to the surrounding expression, declaration or configuration. | Interpreted in YoloObjectDetectionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 89 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 90 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 91 | self.debug_image_pub = self.create_publisher( | Publisher registration | Registers a writer with the selected message type, topic and QoS. Messages are sent by a separate publish call. | Image, self.debug_image_topic, 10. Runs in YoloObjectDetectionNode.__init__. | self.create_publisher |
| 92 | Image, | Statement / continuation | Contributes Image, to the surrounding expression, declaration or configuration. | Interpreted in YoloObjectDetectionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 93 | self.debug_image_topic, | Statement / continuation | Contributes self.debug_image_topic, to the surrounding expression, declaration or configuration. | Interpreted in YoloObjectDetectionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 94 | 10 | Statement / continuation | Contributes 10 to the surrounding expression, declaration or configuration. | Interpreted in YoloObjectDetectionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 95 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 96 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 97 | self.image_sub = self.create_subscription( | Subscription registration | Registers a reader and hands compatible received messages to the configured callback. | Image, self.input_image_topic, self.image_callback, 10. Runs in YoloObjectDetectionNode.__init__. | self.create_subscription |
| 98 | Image, | Statement / continuation | Contributes Image, to the surrounding expression, declaration or configuration. | Interpreted in YoloObjectDetectionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 99 | self.input_image_topic, | Statement / continuation | Contributes self.input_image_topic, to the surrounding expression, declaration or configuration. | Interpreted in YoloObjectDetectionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 100 | self.image_callback, | Statement / continuation | Contributes self.image_callback, to the surrounding expression, declaration or configuration. | Interpreted in YoloObjectDetectionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 101 | 10 | Statement / continuation | Contributes 10 to the surrounding expression, declaration or configuration. | Interpreted in YoloObjectDetectionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 102 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 | self.frame_count = 0 | Assignment / annotation | Updates self.frame_count from 0. | Evaluated in YoloObjectDetectionNode.__init__; state changes may affect later calls. | self.frame_count |
| 105 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 106 | self.get_logger().info("YOLO object detection node started.") | Function or method call | Applies self.get_logger().info to 'YOLO object detection node started.'. | Runs when YoloObjectDetectionNode.__init__ reaches the expression. | self.get_logger().info |
| 107 | self.get_logger().info(f"Subscribe image topic: {self.input_image_topic}") | Function or method call | Applies self.get_logger().info to f'Subscribe image topic: {self.input_image_topic}'. | Runs when YoloObjectDetectionNode.__init__ reaches the expression. | self.get_logger().info |
| 108 | self.get_logger().info(f"Publish objects topic: {self.objects_topic}") | Function or method call | Applies self.get_logger().info to f'Publish objects topic: {self.objects_topic}'. | Runs when YoloObjectDetectionNode.__init__ reaches the expression. | self.get_logger().info |
| 109 | self.get_logger().info(f"Publish debug image topic: {self.debug_image_topic}") | Function or method call | Applies self.get_logger().info to f'Publish debug image topic: {self.debug_image_topic}'. | Runs when YoloObjectDetectionNode.__init__ reaches the expression. | self.get_logger().info |
| 110 | self.get_logger().info(f"Confidence threshold: {self.confidence_threshold}") | Function or method call | Applies self.get_logger().info to f'Confidence threshold: {self.confidence_threshold}'. | Runs when YoloObjectDetectionNode.__init__ reaches the expression. | self.get_logger().info |
| 111 | self.get_logger().info(f"Image size: {self.image_size}") | Function or method call | Applies self.get_logger().info to f'Image size: {self.image_size}'. | Runs when YoloObjectDetectionNode.__init__ reaches the expression. | self.get_logger().info |
| 112 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to f'Process every N frames: {self.process_every_n_frames}'. | Runs when YoloObjectDetectionNode.__init__ reaches the expression. | self.get_logger().info |
| 113 | f"Process every N frames: {self.process_every_n_frames}" | Statement / continuation | Contributes f"Process every N frames: {self.process_every_n_frames}" to the surrounding expression, declaration or configuration. | Interpreted in YoloObjectDetectionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 114 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 115 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 116 | def get_class_name(self, class_id): | Function definition | Binds get_class_name with arguments self, class_id . | Defines the callable during module or class initialization; body runs on invocation. | get_class_name |
| 117 | names = self.model.names | Assignment / annotation | Updates names from self.model.names. | Evaluated in YoloObjectDetectionNode.get_class_name; state changes may affect later calls. | names |
| 118 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 119 | if isinstance(names, dict): | Conditional | Checks isinstance(names, dict). | Only the matching branch executes in YoloObjectDetectionNode.get_class_name. | Branch body |
| 120 | return names.get(class_id, str(class_id)) | Return | Exits with names.get(class_id, str(class_id)). | Control and any result return to the caller. | Caller |
| 121 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 122 | if isinstance(names, list) and class_id &lt; len(names): | Conditional | Checks isinstance(names, list) and class_id &lt; len(names). | Only the matching branch executes in YoloObjectDetectionNode.get_class_name. | Branch body |
| 123 | return names[class_id] | Return | Exits with names[class_id]. | Control and any result return to the caller. | Caller |
| 124 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 125 | return str(class_id) | Return | Exits with str(class_id). | Control and any result return to the caller. | Caller |
| 126 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 127 | def image_callback(self, msg): | Function definition | Binds image_callback with arguments self, msg . | Defines the callable during module or class initialization; body runs on invocation. | image_callback |
| 128 | self.frame_count += 1 | Assignment / annotation | Updates self.frame_count from 1. | Evaluated in YoloObjectDetectionNode.image_callback; state changes may affect later calls. | self.frame_count |
| 129 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 130 | if self.frame_count % self.process_every_n_frames != 0: | Conditional | Checks self.frame_count % self.process_every_n_frames != 0. | Only the matching branch executes in YoloObjectDetectionNode.image_callback. | Branch body |
| 131 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 132 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 133 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in YoloObjectDetectionNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 134 | # Convert ROS image to OpenCV BGR image. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 135 | cv_image = self.bridge.imgmsg_to_cv2( | Assignment / annotation | Updates cv_image from self.bridge.imgmsg_to_cv2(msg, desired_encoding='bgr8'). | Evaluated in YoloObjectDetectionNode.image_callback; state changes may affect later calls. | cv_image |
| 136 | msg, | Statement / continuation | Contributes msg, to the surrounding expression, declaration or configuration. | Interpreted in YoloObjectDetectionNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 137 | desired_encoding="bgr8" | Statement / continuation | Contributes desired_encoding="bgr8" to the surrounding expression, declaration or configuration. | Interpreted in YoloObjectDetectionNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 138 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 139 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 140 | height, width = cv_image.shape[:2] | Assignment / annotation | Updates (height, width) from cv_image.shape[:2]. | Evaluated in YoloObjectDetectionNode.image_callback; state changes may affect later calls. | (height, width) |
| 141 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 142 | # Run YOLO inference. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 143 | results = self.model.predict( | Assignment / annotation | Updates results from self.model.predict(source=cv_image, conf=self.confidence_threshold, imgsz=self.image_size, verbose=False). | Evaluated in YoloObjectDetectionNode.image_callback; state changes may affect later calls. | results |
| 144 | source=cv_image, | Statement / continuation | Contributes source=cv_image, to the surrounding expression, declaration or configuration. | Interpreted in YoloObjectDetectionNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 145 | conf=self.confidence_threshold, | Statement / continuation | Contributes conf=self.confidence_threshold, to the surrounding expression, declaration or configuration. | Interpreted in YoloObjectDetectionNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 146 | imgsz=self.image_size, | Statement / continuation | Contributes imgsz=self.image_size, to the surrounding expression, declaration or configuration. | Interpreted in YoloObjectDetectionNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 147 | verbose=False | Statement / continuation | Contributes verbose=False to the surrounding expression, declaration or configuration. | Interpreted in YoloObjectDetectionNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 148 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 149 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 150 | result = results[0] | Assignment / annotation | Updates result from results[0]. | Evaluated in YoloObjectDetectionNode.image_callback; state changes may affect later calls. | result |
| 151 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 152 | detections = [] | Assignment / annotation | Updates detections from []. | Evaluated in YoloObjectDetectionNode.image_callback; state changes may affect later calls. | detections |
| 153 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 154 | for box in result.boxes: | Iteration | Binds box for members of result.boxes. | Repeats the enclosed operations in YoloObjectDetectionNode.image_callback. | Loop body |
| 155 | xyxy = box.xyxy[0].cpu().numpy().tolist() | Assignment / annotation | Updates xyxy from box.xyxy[0].cpu().numpy().tolist(). | Evaluated in YoloObjectDetectionNode.image_callback; state changes may affect later calls. | xyxy |
| 156 | class_id = int(box.cls[0].item()) | Assignment / annotation | Updates class_id from int(box.cls[0].item()). | Evaluated in YoloObjectDetectionNode.image_callback; state changes may affect later calls. | class_id |
| 157 | confidence = float(box.conf[0].item()) | Assignment / annotation | Updates confidence from float(box.conf[0].item()). | Evaluated in YoloObjectDetectionNode.image_callback; state changes may affect later calls. | confidence |
| 158 | class_name = self.get_class_name(class_id) | Assignment / annotation | Updates class_name from self.get_class_name(class_id). | Evaluated in YoloObjectDetectionNode.image_callback; state changes may affect later calls. | class_name |
| 159 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 160 | detection = { | Assignment / annotation | Updates detection from {'class_id': class_id, 'class_name': class_name, 'confidence': confidence, 'bbox_xyxy': {'x1': float(xyxy[0]), 'y1': float(xyxy[1]), 'x2': float(xyxy[2]), 'y2'…. | Evaluated in YoloObjectDetectionNode.image_callback; state changes may affect later calls. | detection |
| 161 | "class_id": class_id, | Statement / continuation | Contributes "class_id": class_id, to the surrounding expression, declaration or configuration. | Interpreted in YoloObjectDetectionNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 162 | "class_name": class_name, | Statement / continuation | Contributes "class_name": class_name, to the surrounding expression, declaration or configuration. | Interpreted in YoloObjectDetectionNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 163 | "confidence": confidence, | Statement / continuation | Contributes "confidence": confidence, to the surrounding expression, declaration or configuration. | Interpreted in YoloObjectDetectionNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 164 | "bbox_xyxy": { | Statement / continuation | Contributes "bbox_xyxy": { to the surrounding expression, declaration or configuration. | Interpreted in YoloObjectDetectionNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 165 | "x1": float(xyxy[0]), | Function or method call | Applies float to xyxy[0]. | Runs when YoloObjectDetectionNode.image_callback reaches the expression. | float |
| 166 | "y1": float(xyxy[1]), | Function or method call | Applies float to xyxy[1]. | Runs when YoloObjectDetectionNode.image_callback reaches the expression. | float |
| 167 | "x2": float(xyxy[2]), | Function or method call | Applies float to xyxy[2]. | Runs when YoloObjectDetectionNode.image_callback reaches the expression. | float |
| 168 | "y2": float(xyxy[3]) | Function or method call | Applies float to xyxy[3]. | Runs when YoloObjectDetectionNode.image_callback reaches the expression. | float |
| 169 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 170 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 171 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 172 | detections.append(detection) | Function or method call | Applies detections.append to detection. | Runs when YoloObjectDetectionNode.image_callback reaches the expression. | detections.append |
| 173 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 174 | # Publish JSON object result. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 175 | output = { | Assignment / annotation | Updates output from {'stamp': {'sec': msg.header.stamp.sec, 'nanosec': msg.header.stamp.nanosec}, 'frame_id': msg.header.frame_id, 'image_width': width, 'image_height': height, 'd…. | Evaluated in YoloObjectDetectionNode.image_callback; state changes may affect later calls. | output |
| 176 | "stamp": { | Statement / continuation | Contributes "stamp": { to the surrounding expression, declaration or configuration. | Interpreted in YoloObjectDetectionNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 177 | "sec": msg.header.stamp.sec, | Statement / continuation | Contributes "sec": msg.header.stamp.sec, to the surrounding expression, declaration or configuration. | Interpreted in YoloObjectDetectionNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 178 | "nanosec": msg.header.stamp.nanosec | Statement / continuation | Contributes "nanosec": msg.header.stamp.nanosec to the surrounding expression, declaration or configuration. | Interpreted in YoloObjectDetectionNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 179 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 180 | "frame_id": msg.header.frame_id, | Statement / continuation | Contributes "frame_id": msg.header.frame_id, to the surrounding expression, declaration or configuration. | Interpreted in YoloObjectDetectionNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 181 | "image_width": width, | Statement / continuation | Contributes "image_width": width, to the surrounding expression, declaration or configuration. | Interpreted in YoloObjectDetectionNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 182 | "image_height": height, | Statement / continuation | Contributes "image_height": height, to the surrounding expression, declaration or configuration. | Interpreted in YoloObjectDetectionNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 183 | "detections": detections | Statement / continuation | Contributes "detections": detections to the surrounding expression, declaration or configuration. | Interpreted in YoloObjectDetectionNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 184 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 185 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 186 | objects_msg = String() | Assignment / annotation | Updates objects_msg from String(). | Evaluated in YoloObjectDetectionNode.image_callback; state changes may affect later calls. | objects_msg |
| 187 | objects_msg.data = json.dumps(output) | Assignment / annotation | Updates objects_msg.data from json.dumps(output). | Evaluated in YoloObjectDetectionNode.image_callback; state changes may affect later calls. | objects_msg.data |
| 188 | self.objects_pub.publish(objects_msg) | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | objects_msg. Runs in YoloObjectDetectionNode.image_callback. | self.objects_pub.publish |
| 189 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 190 | # Publish debug image. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 191 | if self.publish_debug_image: | Conditional | Checks self.publish_debug_image. | Only the matching branch executes in YoloObjectDetectionNode.image_callback. | Branch body |
| 192 | annotated_image = result.plot() | Assignment / annotation | Updates annotated_image from result.plot(). | Evaluated in YoloObjectDetectionNode.image_callback; state changes may affect later calls. | annotated_image |
| 193 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 194 | debug_msg = self.bridge.cv2_to_imgmsg( | Assignment / annotation | Updates debug_msg from self.bridge.cv2_to_imgmsg(annotated_image, encoding='bgr8'). | Evaluated in YoloObjectDetectionNode.image_callback; state changes may affect later calls. | debug_msg |
| 195 | annotated_image, | Statement / continuation | Contributes annotated_image, to the surrounding expression, declaration or configuration. | Interpreted in YoloObjectDetectionNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 196 | encoding="bgr8" | Statement / continuation | Contributes encoding="bgr8" to the surrounding expression, declaration or configuration. | Interpreted in YoloObjectDetectionNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 197 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 198 | debug_msg.header = msg.header | Assignment / annotation | Updates debug_msg.header from msg.header. | Evaluated in YoloObjectDetectionNode.image_callback; state changes may affect later calls. | debug_msg.header |
| 199 | self.debug_image_pub.publish(debug_msg) | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | debug_msg. Runs in YoloObjectDetectionNode.image_callback. | self.debug_image_pub.publish |
| 200 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 201 | if detections: | Conditional | Checks detections. | Only the matching branch executes in YoloObjectDetectionNode.image_callback. | Branch body |
| 202 | detected_names = [d["class_name"] for d in detections] | Assignment / annotation | Updates detected_names from [d['class_name'] for d in detections]. | Evaluated in YoloObjectDetectionNode.image_callback; state changes may affect later calls. | detected_names |
| 203 | self.get_logger().info(f"Detected: {detected_names}") | Function or method call | Applies self.get_logger().info to f'Detected: {detected_names}'. | Runs when YoloObjectDetectionNode.image_callback reaches the expression. | self.get_logger().info |
| 204 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 205 | except Exception as error: | Statement / continuation | Contributes except Exception as error: to the surrounding expression, declaration or configuration. | Interpreted in YoloObjectDetectionNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 206 | self.get_logger().error(f"YOLO detection failed: {error}") | Function or method call | Applies self.get_logger().error to f'YOLO detection failed: {error}'. | Runs when YoloObjectDetectionNode.image_callback reaches the expression. | self.get_logger().error |
| 207 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 208 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 209 | def main(args=None): | Function definition | Binds main with arguments args=None . | Defines the callable during module or class initialization; body runs on invocation. | main |
| 210 | rclpy.init(args=args) | Function or method call | Applies rclpy.init to the configured arguments. | Runs when main reaches the expression. | rclpy.init |
| 211 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 212 | node = YoloObjectDetectionNode() | Assignment / annotation | Updates node from YoloObjectDetectionNode(). | Evaluated in main; state changes may affect later calls. | node |
| 213 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 214 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 215 | rclpy.spin(node) | API call | Invokes rclpy.spin with the resolved arguments. | node. Runs in main. | rclpy.spin |
| 216 | except KeyboardInterrupt: | Statement / continuation | Contributes except KeyboardInterrupt: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 217 | pass | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 218 | finally: | Statement / continuation | Contributes finally: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 219 | node.destroy_node() | Function or method call | Applies node.destroy_node to the configured arguments. | Runs when main reaches the expression. | node.destroy_node |
| 220 | rclpy.shutdown() | Function or method call | Applies rclpy.shutdown to the configured arguments. | Runs when main reaches the expression. | rclpy.shutdown |
| 221 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 222 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 223 | if __name__ == "__main__": | Conditional | Checks __name__ == '__main__'. | Only the matching branch executes in module / file scope. | Branch body |
| 224 | main() | Function or method call | Applies main to the configured arguments. | Runs when module / file scope reaches the expression. | main |

<a id="f-36c80c7fb15a24"></a>

#### 10.58 Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/objects_json_saver_node.py

- Package and format booster_t2_perception · python · mode depends on caller. 120 lines.
- Role objects json saver node — ROS 2 node, interface, configuration or launch support.
- Entry Python import / console entry point if registered.
- References [Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/paths.py](#f-a4a34ea45a117d), [Booster_T2/ros2_ws/src/booster_t2_perception/offline_pkg/04_TEST_LOGS/yolo_object_json/latest_objects_pretty.json](part_004.md#f-3409548448fded), [Booster_T2/ros2_ws/src/booster_t2_perception/offline_pkg/04_TEST_LOGS/yolo_object_json/yolo_objects.jsonl](part_004.md#f-514da692b7627a).
- Referenced by No incoming static filename match.
- Definitions ObjectsJsonSaverNode L16, main L104, __init__ L28, objects_callback L66.

**Original source with line numbers**

```python
    1  #!/usr/bin/env python3
    2  
    3  import json
    4  from pathlib import Path
    5  from datetime import datetime
    6  
    7  import rclpy
    8  from rclpy.node import Node
    9  
   10  from std_msgs.msg import String
   11  
   12  
   13  from booster_t2_perception.paths import perception_log_dir
   14  
   15  
   16  class ObjectsJsonSaverNode(Node):
   17      """
   18      Save YOLO object detection JSON messages.
   19  
   20      Subscribes:
   21          /perception/objects      std_msgs/String, JSON text
   22  
   23      Saves:
   24          yolo_objects.jsonl       one JSON message per line
   25          latest_objects_pretty.json
   26      """
   27  
   28      def __init__(self):
   29          super().__init__("objects_json_saver_node")
   30  
   31          self.declare_parameter("objects_topic", "/perception/objects")
   32          self.declare_parameter("output_dir", str(perception_log_dir() / "yolo_object_json"))
   33          self.declare_parameter("jsonl_filename", "yolo_objects.jsonl")
   34          self.declare_parameter("latest_filename", "latest_objects_pretty.json")
   35          self.declare_parameter("max_messages", 10)
   36  
   37          self.objects_topic = self.get_parameter("objects_topic").value
   38          self.output_dir = Path(self.get_parameter("output_dir").value)
   39          self.jsonl_filename = self.get_parameter("jsonl_filename").value
   40          self.latest_filename = self.get_parameter("latest_filename").value
   41          self.max_messages = int(self.get_parameter("max_messages").value)
   42  
   43          if self.max_messages < 1:
   44              self.max_messages = 1
   45  
   46          self.output_dir.mkdir(parents=True, exist_ok=True)
   47  
   48          self.jsonl_path = self.output_dir / self.jsonl_filename
   49          self.latest_path = self.output_dir / self.latest_filename
   50  
   51          self.saved_count = 0
   52  
   53          self.subscription = self.create_subscription(
   54              String,
   55              self.objects_topic,
   56              self.objects_callback,
   57              10
   58          )
   59  
   60          self.get_logger().info("Objects JSON saver node started.")
   61          self.get_logger().info(f"Subscribe topic: {self.objects_topic}")
   62          self.get_logger().info(f"JSONL output: {self.jsonl_path}")
   63          self.get_logger().info(f"Latest pretty JSON: {self.latest_path}")
   64          self.get_logger().info(f"Max messages: {self.max_messages}")
   65  
   66      def objects_callback(self, msg):
   67          try:
   68              # Parse JSON from object_detection_node.py
   69              data = json.loads(msg.data)
   70  
   71              # Add saver-side metadata.
   72              data["_saved_by"] = "objects_json_saver_node"
   73              data["_saved_wall_time"] = datetime.now().isoformat(timespec="seconds")
   74  
   75              # Append one-line JSON to JSONL file.
   76              with self.jsonl_path.open("a", encoding="utf-8") as f:
   77                  f.write(json.dumps(data, ensure_ascii=False) + "\n")
   78  
   79              # Save latest message as pretty JSON for human checking.
   80              with self.latest_path.open("w", encoding="utf-8") as f:
   81                  json.dump(data, f, indent=2, ensure_ascii=False)
   82  
   83              self.saved_count += 1
   84  
   85              detections = data.get("detections", [])
   86              names = [d.get("class_name", "unknown") for d in detections]
   87  
   88              self.get_logger().info(
   89                  f"Saved object JSON {self.saved_count}/{self.max_messages}: {names}"
   90              )
   91  
   92              if self.saved_count >= self.max_messages:
   93                  self.get_logger().info("Max message count reached. Shutting down.")
   94                  rclpy.shutdown()
   95  
   96          except json.JSONDecodeError as error:
   97              self.get_logger().error(f"Invalid JSON received: {error}")
   98              self.get_logger().error(f"Raw data: {msg.data}")
   99  
  100          except Exception as error:
  101              self.get_logger().error(f"Failed to save object JSON: {error}")
  102  
  103  
  104  def main(args=None):
  105      rclpy.init(args=args)
  106  
  107      node = ObjectsJsonSaverNode()
  108  
  109      try:
  110          rclpy.spin(node)
  111      except KeyboardInterrupt:
  112          pass
  113      finally:
  114          if rclpy.ok():
  115              node.destroy_node()
  116              rclpy.shutdown()
  117  
  118  
  119  if __name__ == "__main__":
  120      main()
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #!/usr/bin/env python3 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | import json | Python import | import json | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 | from datetime import datetime | Python import | from datetime import datetime | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | import rclpy | Python import | import rclpy | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 | from rclpy.node import Node | Python import | from rclpy.node import Node | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | from std_msgs.msg import String | Python import | from std_msgs.msg import String | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | from booster_t2_perception.paths import perception_log_dir | Python import | from booster_t2_perception.paths import perception_log_dir | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | class ObjectsJsonSaverNode(Node): | Class definition | Binds ObjectsJsonSaverNode with bases Node. | Class body is evaluated when the definition is reached. | ObjectsJsonSaverNode |
| 17 | """ | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 18 | Save YOLO object detection JSON messages. | Statement / continuation | Contributes Save YOLO object detection JSON messages. to the surrounding expression, declaration or configuration. | Interpreted in ObjectsJsonSaverNode; effects depend on adjacent lines. | Enclosing construct |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | Subscribes: | Statement / continuation | Contributes Subscribes: to the surrounding expression, declaration or configuration. | Interpreted in ObjectsJsonSaverNode; effects depend on adjacent lines. | Enclosing construct |
| 21 | /perception/objects      std_msgs/String, JSON text | Statement / continuation | Contributes /perception/objects std_msgs/String, JSON text to the surrounding expression, declaration or configuration. | Interpreted in ObjectsJsonSaverNode; effects depend on adjacent lines. | Enclosing construct |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | Saves: | Statement / continuation | Contributes Saves: to the surrounding expression, declaration or configuration. | Interpreted in ObjectsJsonSaverNode; effects depend on adjacent lines. | Enclosing construct |
| 24 | yolo_objects.jsonl       one JSON message per line | Statement / continuation | Contributes yolo_objects.jsonl one JSON message per line to the surrounding expression, declaration or configuration. | Interpreted in ObjectsJsonSaverNode; effects depend on adjacent lines. | Enclosing construct |
| 25 | latest_objects_pretty.json | Statement / continuation | Contributes latest_objects_pretty.json to the surrounding expression, declaration or configuration. | Interpreted in ObjectsJsonSaverNode; effects depend on adjacent lines. | Enclosing construct |
| 26 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in ObjectsJsonSaverNode; effects depend on adjacent lines. | Enclosing construct |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | def __init__(self): | Function definition | Binds __init__ with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 29 | super().__init__("objects_json_saver_node") | Function or method call | Applies super().__init__ to 'objects_json_saver_node'. | Runs when ObjectsJsonSaverNode.__init__ reaches the expression. | super().__init__ |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | self.declare_parameter("objects_topic", "/perception/objects") | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'objects_topic', '/perception/objects'. Runs in ObjectsJsonSaverNode.__init__. | self.declare_parameter |
| 32 | self.declare_parameter("output_dir", str(perception_log_dir() / "yolo_object_json")) | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'output_dir', str(perception_log_dir() / 'yolo_object_json'). Runs in ObjectsJsonSaverNode.__init__. | self.declare_parameter |
| 33 | self.declare_parameter("jsonl_filename", "yolo_objects.jsonl") | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'jsonl_filename', 'yolo_objects.jsonl'. Runs in ObjectsJsonSaverNode.__init__. | self.declare_parameter |
| 34 | self.declare_parameter("latest_filename", "latest_objects_pretty.json") | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'latest_filename', 'latest_objects_pretty.json'. Runs in ObjectsJsonSaverNode.__init__. | self.declare_parameter |
| 35 | self.declare_parameter("max_messages", 10) | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'max_messages', 10. Runs in ObjectsJsonSaverNode.__init__. | self.declare_parameter |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | self.objects_topic = self.get_parameter("objects_topic").value | ROS parameter lookup | Reads the current configured value. | 'objects_topic'. Runs in ObjectsJsonSaverNode.__init__. | self.get_parameter |
| 38 | self.output_dir = Path(self.get_parameter("output_dir").value) | ROS parameter lookup | Reads the current configured value. | 'output_dir'. Runs in ObjectsJsonSaverNode.__init__. | self.get_parameter |
| 39 | self.jsonl_filename = self.get_parameter("jsonl_filename").value | ROS parameter lookup | Reads the current configured value. | 'jsonl_filename'. Runs in ObjectsJsonSaverNode.__init__. | self.get_parameter |
| 40 | self.latest_filename = self.get_parameter("latest_filename").value | ROS parameter lookup | Reads the current configured value. | 'latest_filename'. Runs in ObjectsJsonSaverNode.__init__. | self.get_parameter |
| 41 | self.max_messages = int(self.get_parameter("max_messages").value) | ROS parameter lookup | Reads the current configured value. | 'max_messages'. Runs in ObjectsJsonSaverNode.__init__. | self.get_parameter |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | if self.max_messages &lt; 1: | Conditional | Checks self.max_messages &lt; 1. | Only the matching branch executes in ObjectsJsonSaverNode.__init__. | Branch body |
| 44 | self.max_messages = 1 | Assignment / annotation | Updates self.max_messages from 1. | Evaluated in ObjectsJsonSaverNode.__init__; state changes may affect later calls. | self.max_messages |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | self.output_dir.mkdir(parents=True, exist_ok=True) | Function or method call | Applies self.output_dir.mkdir to the configured arguments. | Runs when ObjectsJsonSaverNode.__init__ reaches the expression. | self.output_dir.mkdir |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | self.jsonl_path = self.output_dir / self.jsonl_filename | Assignment / annotation | Updates self.jsonl_path from self.output_dir / self.jsonl_filename. | Evaluated in ObjectsJsonSaverNode.__init__; state changes may affect later calls. | self.jsonl_path |
| 49 | self.latest_path = self.output_dir / self.latest_filename | Assignment / annotation | Updates self.latest_path from self.output_dir / self.latest_filename. | Evaluated in ObjectsJsonSaverNode.__init__; state changes may affect later calls. | self.latest_path |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | self.saved_count = 0 | Assignment / annotation | Updates self.saved_count from 0. | Evaluated in ObjectsJsonSaverNode.__init__; state changes may affect later calls. | self.saved_count |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | self.subscription = self.create_subscription( | Subscription registration | Registers a reader and hands compatible received messages to the configured callback. | String, self.objects_topic, self.objects_callback, 10. Runs in ObjectsJsonSaverNode.__init__. | self.create_subscription |
| 54 | String, | Statement / continuation | Contributes String, to the surrounding expression, declaration or configuration. | Interpreted in ObjectsJsonSaverNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 55 | self.objects_topic, | Statement / continuation | Contributes self.objects_topic, to the surrounding expression, declaration or configuration. | Interpreted in ObjectsJsonSaverNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 56 | self.objects_callback, | Statement / continuation | Contributes self.objects_callback, to the surrounding expression, declaration or configuration. | Interpreted in ObjectsJsonSaverNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 57 | 10 | Statement / continuation | Contributes 10 to the surrounding expression, declaration or configuration. | Interpreted in ObjectsJsonSaverNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 58 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | self.get_logger().info("Objects JSON saver node started.") | Function or method call | Applies self.get_logger().info to 'Objects JSON saver node started.'. | Runs when ObjectsJsonSaverNode.__init__ reaches the expression. | self.get_logger().info |
| 61 | self.get_logger().info(f"Subscribe topic: {self.objects_topic}") | Function or method call | Applies self.get_logger().info to f'Subscribe topic: {self.objects_topic}'. | Runs when ObjectsJsonSaverNode.__init__ reaches the expression. | self.get_logger().info |
| 62 | self.get_logger().info(f"JSONL output: {self.jsonl_path}") | Function or method call | Applies self.get_logger().info to f'JSONL output: {self.jsonl_path}'. | Runs when ObjectsJsonSaverNode.__init__ reaches the expression. | self.get_logger().info |
| 63 | self.get_logger().info(f"Latest pretty JSON: {self.latest_path}") | Function or method call | Applies self.get_logger().info to f'Latest pretty JSON: {self.latest_path}'. | Runs when ObjectsJsonSaverNode.__init__ reaches the expression. | self.get_logger().info |
| 64 | self.get_logger().info(f"Max messages: {self.max_messages}") | Function or method call | Applies self.get_logger().info to f'Max messages: {self.max_messages}'. | Runs when ObjectsJsonSaverNode.__init__ reaches the expression. | self.get_logger().info |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | def objects_callback(self, msg): | Function definition | Binds objects_callback with arguments self, msg . | Defines the callable during module or class initialization; body runs on invocation. | objects_callback |
| 67 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in ObjectsJsonSaverNode.objects_callback; effects depend on adjacent lines. | Enclosing construct |
| 68 | # Parse JSON from object_detection_node.py | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 69 | data = json.loads(msg.data) | Assignment / annotation | Updates data from json.loads(msg.data). | Evaluated in ObjectsJsonSaverNode.objects_callback; state changes may affect later calls. | data |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | # Add saver-side metadata. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 72 | data["_saved_by"] = "objects_json_saver_node" | Assignment / annotation | Updates data['_saved_by'] from 'objects_json_saver_node'. | Evaluated in ObjectsJsonSaverNode.objects_callback; state changes may affect later calls. | data['_saved_by'] |
| 73 | data["_saved_wall_time"] = datetime.now().isoformat(timespec="seconds") | Assignment / annotation | Updates data['_saved_wall_time'] from datetime.now().isoformat(timespec='seconds'). | Evaluated in ObjectsJsonSaverNode.objects_callback; state changes may affect later calls. | data['_saved_wall_time'] |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 | # Append one-line JSON to JSONL file. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 76 | with self.jsonl_path.open("a", encoding="utf-8") as f: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 77 | f.write(json.dumps(data, ensure_ascii=False) + "\\n") | Function or method call | Applies f.write to json.dumps(data, ensure_ascii=False) + '\\n'. | Runs when ObjectsJsonSaverNode.objects_callback reaches the expression. | f.write |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | # Save latest message as pretty JSON for human checking. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 80 | with self.latest_path.open("w", encoding="utf-8") as f: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 81 | json.dump(data, f, indent=2, ensure_ascii=False) | Function or method call | Applies json.dump to data, f. | Runs when ObjectsJsonSaverNode.objects_callback reaches the expression. | json.dump |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 | self.saved_count += 1 | Assignment / annotation | Updates self.saved_count from 1. | Evaluated in ObjectsJsonSaverNode.objects_callback; state changes may affect later calls. | self.saved_count |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 | detections = data.get("detections", []) | Assignment / annotation | Updates detections from data.get('detections', []). | Evaluated in ObjectsJsonSaverNode.objects_callback; state changes may affect later calls. | detections |
| 86 | names = [d.get("class_name", "unknown") for d in detections] | Assignment / annotation | Updates names from [d.get('class_name', 'unknown') for d in detections]. | Evaluated in ObjectsJsonSaverNode.objects_callback; state changes may affect later calls. | names |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 88 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to f'Saved object JSON {self.saved_count}/{self.max_messages}: {names}'. | Runs when ObjectsJsonSaverNode.objects_callback reaches the expression. | self.get_logger().info |
| 89 | f"Saved object JSON {self.saved_count}/{self.max_messages}: {names}" | Statement / continuation | Contributes f"Saved object JSON {self.saved_count}/{self.max_messages}: {names}" to the surrounding expression, declaration or configuration. | Interpreted in ObjectsJsonSaverNode.objects_callback; effects depend on adjacent lines. | Enclosing construct |
| 90 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 | if self.saved_count &gt;= self.max_messages: | Conditional | Checks self.saved_count &gt;= self.max_messages. | Only the matching branch executes in ObjectsJsonSaverNode.objects_callback. | Branch body |
| 93 | self.get_logger().info("Max message count reached. Shutting down.") | Function or method call | Applies self.get_logger().info to 'Max message count reached. Shutting down.'. | Runs when ObjectsJsonSaverNode.objects_callback reaches the expression. | self.get_logger().info |
| 94 | rclpy.shutdown() | Function or method call | Applies rclpy.shutdown to the configured arguments. | Runs when ObjectsJsonSaverNode.objects_callback reaches the expression. | rclpy.shutdown |
| 95 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 96 | except json.JSONDecodeError as error: | Statement / continuation | Contributes except json.JSONDecodeError as error: to the surrounding expression, declaration or configuration. | Interpreted in ObjectsJsonSaverNode.objects_callback; effects depend on adjacent lines. | Enclosing construct |
| 97 | self.get_logger().error(f"Invalid JSON received: {error}") | Function or method call | Applies self.get_logger().error to f'Invalid JSON received: {error}'. | Runs when ObjectsJsonSaverNode.objects_callback reaches the expression. | self.get_logger().error |
| 98 | self.get_logger().error(f"Raw data: {msg.data}") | Function or method call | Applies self.get_logger().error to f'Raw data: {msg.data}'. | Runs when ObjectsJsonSaverNode.objects_callback reaches the expression. | self.get_logger().error |
| 99 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 100 | except Exception as error: | Statement / continuation | Contributes except Exception as error: to the surrounding expression, declaration or configuration. | Interpreted in ObjectsJsonSaverNode.objects_callback; effects depend on adjacent lines. | Enclosing construct |
| 101 | self.get_logger().error(f"Failed to save object JSON: {error}") | Function or method call | Applies self.get_logger().error to f'Failed to save object JSON: {error}'. | Runs when ObjectsJsonSaverNode.objects_callback reaches the expression. | self.get_logger().error |
| 102 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 | def main(args=None): | Function definition | Binds main with arguments args=None . | Defines the callable during module or class initialization; body runs on invocation. | main |
| 105 | rclpy.init(args=args) | Function or method call | Applies rclpy.init to the configured arguments. | Runs when main reaches the expression. | rclpy.init |
| 106 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 107 | node = ObjectsJsonSaverNode() | Assignment / annotation | Updates node from ObjectsJsonSaverNode(). | Evaluated in main; state changes may affect later calls. | node |
| 108 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 109 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 110 | rclpy.spin(node) | API call | Invokes rclpy.spin with the resolved arguments. | node. Runs in main. | rclpy.spin |
| 111 | except KeyboardInterrupt: | Statement / continuation | Contributes except KeyboardInterrupt: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 112 | pass | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 113 | finally: | Statement / continuation | Contributes finally: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 114 | if rclpy.ok(): | Conditional | Checks rclpy.ok(). | Only the matching branch executes in main. | Branch body |
| 115 | node.destroy_node() | Function or method call | Applies node.destroy_node to the configured arguments. | Runs when main reaches the expression. | node.destroy_node |
| 116 | rclpy.shutdown() | Function or method call | Applies rclpy.shutdown to the configured arguments. | Runs when main reaches the expression. | rclpy.shutdown |
| 117 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 118 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 119 | if __name__ == "__main__": | Conditional | Checks __name__ == '__main__'. | Only the matching branch executes in module / file scope. | Branch body |
| 120 | main() | Function or method call | Applies main to the configured arguments. | Runs when module / file scope reaches the expression. | main |

<a id="f-2ce63f7374e6c6"></a>

#### 10.59 Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/ocr_engine.py

- Package and format booster_t2_perception · python · mode depends on caller. 172 lines.
- Role ocr engine — ROS 2 node, interface, configuration or launch support.
- Entry Python import / console entry point if registered.
- References [Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/paths.py](#f-a4a34ea45a117d).
- Referenced by [Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/ocr_node.py](#f-ffad0048e134b9).
- Definitions OCREngine L17, __init__ L19, recognize L81, recognize_file L142, save_results L159.

**Original source with line numbers**

```python
    1  import os
    2  
    3  os.environ.setdefault(
    4      "PADDLE_PDX_DISABLE_MODEL_SOURCE_CHECK",
    5      "True"
    6  )
    7  
    8  from pathlib import Path
    9  import time
   10  
   11  import cv2
   12  import numpy as np
   13  
   14  from paddleocr import PaddleOCR
   15  
   16  
   17  class OCREngine:
   18  
   19      def __init__(self, model_root=None, min_confidence=0.70):
   20  
   21          self.min_confidence = float(min_confidence)
   22  
   23          if not 0.0 <= self.min_confidence <= 1.0:
   24              raise ValueError('Invalid confidence threshold')
   25  
   26          if model_root is None:
   27              source_models = Path(__file__).resolve().parents[1] / "offline_pkg/05_MODELS"
   28              if source_models.is_dir():
   29                  model_root = source_models
   30              else:
   31                  from .paths import package_share
   32  
   33                  model_root = package_share() / "models"
   34  
   35          self.model_root = Path(model_root)
   36  
   37          self.det_model = (
   38              self.model_root
   39              / "PP-OCRv5_mobile_det"
   40          )
   41  
   42          self.rec_model = (
   43              self.model_root
   44              / "PP-OCRv5_mobile_rec"
   45          )
   46  
   47          for model in (
   48              self.det_model,
   49              self.rec_model
   50          ):
   51  
   52              for filename in (
   53                  "inference.json",
   54                  "inference.pdiparams",
   55                  "inference.yml"
   56              ):
   57  
   58                  path = model / filename
   59  
   60                  if not path.is_file():
   61                      raise FileNotFoundError(path)
   62  
   63          start = time.perf_counter()
   64  
   65          self.ocr = PaddleOCR(
   66              text_detection_model_name="PP-OCRv5_mobile_det",
   67              text_detection_model_dir=str(self.det_model),
   68              text_recognition_model_name="PP-OCRv5_mobile_rec",
   69              text_recognition_model_dir=str(self.rec_model),
   70              use_doc_orientation_classify=False,
   71              use_doc_unwarping=False,
   72              use_textline_orientation=False,
   73              device="cpu",
   74              enable_mkldnn=False,
   75          )
   76  
   77          self.initialization_time = (
   78              time.perf_counter() - start
   79          )
   80  
   81      def recognize(self, image):
   82  
   83          if not isinstance(image, np.ndarray):
   84              raise TypeError("Expected NumPy image")
   85  
   86          if image.size == 0:
   87              raise ValueError("Empty image")
   88  
   89          if (
   90              image.ndim != 3
   91              or image.shape[2] != 3
   92              or image.dtype != np.uint8
   93          ):
   94              raise ValueError(
   95                  "Expected uint8 BGR image"
   96              )
   97  
   98          start = time.perf_counter()
   99  
  100          raw_results = list(
  101              self.ocr.predict(image)
  102          )
  103  
  104          elapsed = time.perf_counter() - start
  105  
  106          detections = []
  107  
  108          for result in raw_results:
  109  
  110              texts = result["rec_texts"]
  111              scores = result["rec_scores"]
  112              polygons = result["rec_polys"]
  113  
  114              for text, score, polygon in zip(
  115                  texts,
  116                  scores,
  117                  polygons
  118              ):
  119  
  120                  if not text.strip():
  121                      continue
  122  
  123                  if not float(score) >= self.min_confidence:
  124                      continue
  125  
  126                  detections.append({
  127                      "text": text,
  128                      "confidence": float(score),
  129                      "polygon": np.asarray(
  130                          polygon
  131                      ).tolist(),
  132                  })
  133  
  134          return {
  135              "width": image.shape[1],
  136              "height": image.shape[0],
  137              "inference_seconds": elapsed,
  138              "text_count": len(detections),
  139              "detections": detections,
  140          }, raw_results
  141  
  142      def recognize_file(self, image_path):
  143  
  144          image_path = Path(image_path)
  145  
  146          if not image_path.is_file():
  147              raise FileNotFoundError(image_path)
  148  
  149          image = cv2.imread(str(image_path))
  150  
  151          if image is None:
  152              raise ValueError(
  153                  f"Cannot decode: {image_path}"
  154              )
  155  
  156          return self.recognize(image)
  157  
  158      @staticmethod
  159      def save_results(raw_results, output_dir):
  160  
  161          output_dir = Path(output_dir)
  162  
  163          output_dir.mkdir(
  164              parents=True,
  165              exist_ok=True
  166          )
  167  
  168          for result in raw_results:
  169  
  170              result.save_to_img(str(output_dir))
  171  
  172              result.save_to_json(str(output_dir))
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | import os | Python import | import os | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | os.environ.setdefault( | Function or method call | Applies os.environ.setdefault to 'PADDLE_PDX_DISABLE_MODEL_SOURCE_CHECK', 'True'. | Runs when module / file scope reaches the expression. | os.environ.setdefault |
| 4 | "PADDLE_PDX_DISABLE_MODEL_SOURCE_CHECK", | Statement / continuation | Contributes "PADDLE_PDX_DISABLE_MODEL_SOURCE_CHECK", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | "True" | Statement / continuation | Contributes "True" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | import cv2 | Python import | import cv2 | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 | import numpy as np | Python import | import numpy as np | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | from paddleocr import PaddleOCR | Python import | from paddleocr import PaddleOCR | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | class OCREngine: | Class definition | Binds OCREngine with bases object. | Class body is evaluated when the definition is reached. | OCREngine |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | def __init__(self, model_root=None, min_confidence=0.70): | Function definition | Binds __init__ with arguments self, model_root=None, min_confidence=0.7 . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | self.min_confidence = float(min_confidence) | Assignment / annotation | Updates self.min_confidence from float(min_confidence). | Evaluated in OCREngine.__init__; state changes may affect later calls. | self.min_confidence |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | if not 0.0 &lt;= self.min_confidence &lt;= 1.0: | Conditional | Checks not 0.0 &lt;= self.min_confidence &lt;= 1.0. | Only the matching branch executes in OCREngine.__init__. | Branch body |
| 24 | raise ValueError('Invalid confidence threshold') | Exception | Raises ValueError('Invalid confidence threshold'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | if model_root is None: | Conditional | Checks model_root is None. | Only the matching branch executes in OCREngine.__init__. | Branch body |
| 27 | source_models = Path(__file__).resolve().parents[1] / "offline_pkg/05_MODELS" | Assignment / annotation | Updates source_models from Path(__file__).resolve().parents[1] / 'offline_pkg/05_MODELS'. | Evaluated in OCREngine.__init__; state changes may affect later calls. | source_models |
| 28 | if source_models.is_dir(): | Conditional | Checks source_models.is_dir(). | Only the matching branch executes in OCREngine.__init__. | Branch body |
| 29 | model_root = source_models | Assignment / annotation | Updates model_root from source_models. | Evaluated in OCREngine.__init__; state changes may affect later calls. | model_root |
| 30 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in OCREngine.__init__; effects depend on adjacent lines. | Enclosing construct |
| 31 | from .paths import package_share | Python import | from .paths import package_share | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | model_root = package_share() / "models" | Assignment / annotation | Updates model_root from package_share() / 'models'. | Evaluated in OCREngine.__init__; state changes may affect later calls. | model_root |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | self.model_root = Path(model_root) | Assignment / annotation | Updates self.model_root from Path(model_root). | Evaluated in OCREngine.__init__; state changes may affect later calls. | self.model_root |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | self.det_model = ( | Assignment / annotation | Updates self.det_model from self.model_root / 'PP-OCRv5_mobile_det'. | Evaluated in OCREngine.__init__; state changes may affect later calls. | self.det_model |
| 38 | self.model_root | Statement / continuation | Contributes self.model_root to the surrounding expression, declaration or configuration. | Interpreted in OCREngine.__init__; effects depend on adjacent lines. | Enclosing construct |
| 39 | / "PP-OCRv5_mobile_det" | Statement / continuation | Contributes / "PP-OCRv5_mobile_det" to the surrounding expression, declaration or configuration. | Interpreted in OCREngine.__init__; effects depend on adjacent lines. | Enclosing construct |
| 40 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | self.rec_model = ( | Assignment / annotation | Updates self.rec_model from self.model_root / 'PP-OCRv5_mobile_rec'. | Evaluated in OCREngine.__init__; state changes may affect later calls. | self.rec_model |
| 43 | self.model_root | Statement / continuation | Contributes self.model_root to the surrounding expression, declaration or configuration. | Interpreted in OCREngine.__init__; effects depend on adjacent lines. | Enclosing construct |
| 44 | / "PP-OCRv5_mobile_rec" | Statement / continuation | Contributes / "PP-OCRv5_mobile_rec" to the surrounding expression, declaration or configuration. | Interpreted in OCREngine.__init__; effects depend on adjacent lines. | Enclosing construct |
| 45 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | for model in ( | Iteration | Binds model for members of (self.det_model, self.rec_model). | Repeats the enclosed operations in OCREngine.__init__. | Loop body |
| 48 | self.det_model, | Statement / continuation | Contributes self.det_model, to the surrounding expression, declaration or configuration. | Interpreted in OCREngine.__init__; effects depend on adjacent lines. | Enclosing construct |
| 49 | self.rec_model | Statement / continuation | Contributes self.rec_model to the surrounding expression, declaration or configuration. | Interpreted in OCREngine.__init__; effects depend on adjacent lines. | Enclosing construct |
| 50 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in OCREngine.__init__; effects depend on adjacent lines. | Enclosing construct |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | for filename in ( | Iteration | Binds filename for members of ('inference.json', 'inference.pdiparams', 'inference.yml'). | Repeats the enclosed operations in OCREngine.__init__. | Loop body |
| 53 | "inference.json", | Statement / continuation | Contributes "inference.json", to the surrounding expression, declaration or configuration. | Interpreted in OCREngine.__init__; effects depend on adjacent lines. | Enclosing construct |
| 54 | "inference.pdiparams", | Statement / continuation | Contributes "inference.pdiparams", to the surrounding expression, declaration or configuration. | Interpreted in OCREngine.__init__; effects depend on adjacent lines. | Enclosing construct |
| 55 | "inference.yml" | Statement / continuation | Contributes "inference.yml" to the surrounding expression, declaration or configuration. | Interpreted in OCREngine.__init__; effects depend on adjacent lines. | Enclosing construct |
| 56 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in OCREngine.__init__; effects depend on adjacent lines. | Enclosing construct |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | path = model / filename | Assignment / annotation | Updates path from model / filename. | Evaluated in OCREngine.__init__; state changes may affect later calls. | path |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | if not path.is_file(): | Conditional | Checks not path.is_file(). | Only the matching branch executes in OCREngine.__init__. | Branch body |
| 61 | raise FileNotFoundError(path) | Exception | Raises FileNotFoundError(path). | Unwinds until a compatible handler catches it. | Exception handlers |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 | start = time.perf_counter() | Assignment / annotation | Updates start from time.perf_counter(). | Evaluated in OCREngine.__init__; state changes may affect later calls. | start |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 | self.ocr = PaddleOCR( | Assignment / annotation | Updates self.ocr from PaddleOCR(text_detection_model_name='PP-OCRv5_mobile_det', text_detection_model_dir=str(self.det_model), text_recognition_model_name='PP-OCRv5_mobile_rec', tex…. | Evaluated in OCREngine.__init__; state changes may affect later calls. | self.ocr |
| 66 | text_detection_model_name="PP-OCRv5_mobile_det", | Statement / continuation | Contributes text_detection_model_name="PP-OCRv5_mobile_det", to the surrounding expression, declaration or configuration. | Interpreted in OCREngine.__init__; effects depend on adjacent lines. | Enclosing construct |
| 67 | text_detection_model_dir=str(self.det_model), | Function or method call | Applies str to self.det_model. | Runs when OCREngine.__init__ reaches the expression. | str |
| 68 | text_recognition_model_name="PP-OCRv5_mobile_rec", | Statement / continuation | Contributes text_recognition_model_name="PP-OCRv5_mobile_rec", to the surrounding expression, declaration or configuration. | Interpreted in OCREngine.__init__; effects depend on adjacent lines. | Enclosing construct |
| 69 | text_recognition_model_dir=str(self.rec_model), | Function or method call | Applies str to self.rec_model. | Runs when OCREngine.__init__ reaches the expression. | str |
| 70 | use_doc_orientation_classify=False, | Statement / continuation | Contributes use_doc_orientation_classify=False, to the surrounding expression, declaration or configuration. | Interpreted in OCREngine.__init__; effects depend on adjacent lines. | Enclosing construct |
| 71 | use_doc_unwarping=False, | Statement / continuation | Contributes use_doc_unwarping=False, to the surrounding expression, declaration or configuration. | Interpreted in OCREngine.__init__; effects depend on adjacent lines. | Enclosing construct |
| 72 | use_textline_orientation=False, | Statement / continuation | Contributes use_textline_orientation=False, to the surrounding expression, declaration or configuration. | Interpreted in OCREngine.__init__; effects depend on adjacent lines. | Enclosing construct |
| 73 | device="cpu", | Statement / continuation | Contributes device="cpu", to the surrounding expression, declaration or configuration. | Interpreted in OCREngine.__init__; effects depend on adjacent lines. | Enclosing construct |
| 74 | enable_mkldnn=False, | Statement / continuation | Contributes enable_mkldnn=False, to the surrounding expression, declaration or configuration. | Interpreted in OCREngine.__init__; effects depend on adjacent lines. | Enclosing construct |
| 75 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 | self.initialization_time = ( | Assignment / annotation | Updates self.initialization_time from time.perf_counter() - start. | Evaluated in OCREngine.__init__; state changes may affect later calls. | self.initialization_time |
| 78 | time.perf_counter() - start | Function or method call | Applies time.perf_counter to the configured arguments. | Runs when OCREngine.__init__ reaches the expression. | time.perf_counter |
| 79 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 80 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 81 | def recognize(self, image): | Function definition | Binds recognize with arguments self, image . | Defines the callable during module or class initialization; body runs on invocation. | recognize |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 | if not isinstance(image, np.ndarray): | Conditional | Checks not isinstance(image, np.ndarray). | Only the matching branch executes in OCREngine.recognize. | Branch body |
| 84 | raise TypeError("Expected NumPy image") | Exception | Raises TypeError('Expected NumPy image'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 | if image.size == 0: | Conditional | Checks image.size == 0. | Only the matching branch executes in OCREngine.recognize. | Branch body |
| 87 | raise ValueError("Empty image") | Exception | Raises ValueError('Empty image'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 | if ( | Conditional | Checks image.ndim != 3 or image.shape[2] != 3 or image.dtype != np.uint8. | Only the matching branch executes in OCREngine.recognize. | Branch body |
| 90 | image.ndim != 3 | Statement / continuation | Contributes image.ndim != 3 to the surrounding expression, declaration or configuration. | Interpreted in OCREngine.recognize; effects depend on adjacent lines. | Enclosing construct |
| 91 | or image.shape[2] != 3 | Statement / continuation | Contributes or image.shape[2] != 3 to the surrounding expression, declaration or configuration. | Interpreted in OCREngine.recognize; effects depend on adjacent lines. | Enclosing construct |
| 92 | or image.dtype != np.uint8 | Statement / continuation | Contributes or image.dtype != np.uint8 to the surrounding expression, declaration or configuration. | Interpreted in OCREngine.recognize; effects depend on adjacent lines. | Enclosing construct |
| 93 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in OCREngine.recognize; effects depend on adjacent lines. | Enclosing construct |
| 94 | raise ValueError( | Exception | Raises ValueError('Expected uint8 BGR image'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 95 | "Expected uint8 BGR image" | Statement / continuation | Contributes "Expected uint8 BGR image" to the surrounding expression, declaration or configuration. | Interpreted in OCREngine.recognize; effects depend on adjacent lines. | Enclosing construct |
| 96 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 | start = time.perf_counter() | Assignment / annotation | Updates start from time.perf_counter(). | Evaluated in OCREngine.recognize; state changes may affect later calls. | start |
| 99 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 100 | raw_results = list( | Assignment / annotation | Updates raw_results from list(self.ocr.predict(image)). | Evaluated in OCREngine.recognize; state changes may affect later calls. | raw_results |
| 101 | self.ocr.predict(image) | Function or method call | Applies self.ocr.predict to image. | Runs when OCREngine.recognize reaches the expression. | self.ocr.predict |
| 102 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 | elapsed = time.perf_counter() - start | Assignment / annotation | Updates elapsed from time.perf_counter() - start. | Evaluated in OCREngine.recognize; state changes may affect later calls. | elapsed |
| 105 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 106 | detections = [] | Assignment / annotation | Updates detections from []. | Evaluated in OCREngine.recognize; state changes may affect later calls. | detections |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 | for result in raw_results: | Iteration | Binds result for members of raw_results. | Repeats the enclosed operations in OCREngine.recognize. | Loop body |
| 109 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 110 | texts = result["rec_texts"] | Assignment / annotation | Updates texts from result['rec_texts']. | Evaluated in OCREngine.recognize; state changes may affect later calls. | texts |
| 111 | scores = result["rec_scores"] | Assignment / annotation | Updates scores from result['rec_scores']. | Evaluated in OCREngine.recognize; state changes may affect later calls. | scores |
| 112 | polygons = result["rec_polys"] | Assignment / annotation | Updates polygons from result['rec_polys']. | Evaluated in OCREngine.recognize; state changes may affect later calls. | polygons |
| 113 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 114 | for text, score, polygon in zip( | Iteration | Binds (text, score, polygon) for members of zip(texts, scores, polygons). | Repeats the enclosed operations in OCREngine.recognize. | Loop body |
| 115 | texts, | Statement / continuation | Contributes texts, to the surrounding expression, declaration or configuration. | Interpreted in OCREngine.recognize; effects depend on adjacent lines. | Enclosing construct |
| 116 | scores, | Statement / continuation | Contributes scores, to the surrounding expression, declaration or configuration. | Interpreted in OCREngine.recognize; effects depend on adjacent lines. | Enclosing construct |
| 117 | polygons | Statement / continuation | Contributes polygons to the surrounding expression, declaration or configuration. | Interpreted in OCREngine.recognize; effects depend on adjacent lines. | Enclosing construct |
| 118 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in OCREngine.recognize; effects depend on adjacent lines. | Enclosing construct |
| 119 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 120 | if not text.strip(): | Conditional | Checks not text.strip(). | Only the matching branch executes in OCREngine.recognize. | Branch body |
| 121 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in OCREngine.recognize; effects depend on adjacent lines. | Enclosing construct |
| 122 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 123 | if not float(score) &gt;= self.min_confidence: | Conditional | Checks not float(score) &gt;= self.min_confidence. | Only the matching branch executes in OCREngine.recognize. | Branch body |
| 124 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in OCREngine.recognize; effects depend on adjacent lines. | Enclosing construct |
| 125 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 126 | detections.append({ | Function or method call | Applies detections.append to {'text': text, 'confidence': float(score), 'polygon': np.asarray(polygon).tolist()}. | Runs when OCREngine.recognize reaches the expression. | detections.append |
| 127 | "text": text, | Statement / continuation | Contributes "text": text, to the surrounding expression, declaration or configuration. | Interpreted in OCREngine.recognize; effects depend on adjacent lines. | Enclosing construct |
| 128 | "confidence": float(score), | Function or method call | Applies float to score. | Runs when OCREngine.recognize reaches the expression. | float |
| 129 | "polygon": np.asarray( | Function or method call | Applies np.asarray(polygon).tolist to the configured arguments. | Runs when OCREngine.recognize reaches the expression. | np.asarray(polygon).tolist |
| 130 | polygon | Statement / continuation | Contributes polygon to the surrounding expression, declaration or configuration. | Interpreted in OCREngine.recognize; effects depend on adjacent lines. | Enclosing construct |
| 131 | ).tolist(), | Statement / continuation | Contributes ).tolist(), to the surrounding expression, declaration or configuration. | Interpreted in OCREngine.recognize; effects depend on adjacent lines. | Enclosing construct |
| 132 | }) | Statement / continuation | Contributes }) to the surrounding expression, declaration or configuration. | Interpreted in OCREngine.recognize; effects depend on adjacent lines. | Enclosing construct |
| 133 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 134 | return { | Return | Exits with ({'width': image.shape[1], 'height': image.shape[0], 'inference_seconds': elapsed, 'text_count': len(detections), 'detections': detections}, raw…. | Control and any result return to the caller. | Caller |
| 135 | "width": image.shape[1], | Statement / continuation | Contributes "width": image.shape[1], to the surrounding expression, declaration or configuration. | Interpreted in OCREngine.recognize; effects depend on adjacent lines. | Enclosing construct |
| 136 | "height": image.shape[0], | Statement / continuation | Contributes "height": image.shape[0], to the surrounding expression, declaration or configuration. | Interpreted in OCREngine.recognize; effects depend on adjacent lines. | Enclosing construct |
| 137 | "inference_seconds": elapsed, | Statement / continuation | Contributes "inference_seconds": elapsed, to the surrounding expression, declaration or configuration. | Interpreted in OCREngine.recognize; effects depend on adjacent lines. | Enclosing construct |
| 138 | "text_count": len(detections), | Function or method call | Applies len to detections. | Runs when OCREngine.recognize reaches the expression. | len |
| 139 | "detections": detections, | Statement / continuation | Contributes "detections": detections, to the surrounding expression, declaration or configuration. | Interpreted in OCREngine.recognize; effects depend on adjacent lines. | Enclosing construct |
| 140 | }, raw_results | Statement / continuation | Contributes }, raw_results to the surrounding expression, declaration or configuration. | Interpreted in OCREngine.recognize; effects depend on adjacent lines. | Enclosing construct |
| 141 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 142 | def recognize_file(self, image_path): | Function definition | Binds recognize_file with arguments self, image_path . | Defines the callable during module or class initialization; body runs on invocation. | recognize_file |
| 143 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 144 | image_path = Path(image_path) | Assignment / annotation | Updates image_path from Path(image_path). | Evaluated in OCREngine.recognize_file; state changes may affect later calls. | image_path |
| 145 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 146 | if not image_path.is_file(): | Conditional | Checks not image_path.is_file(). | Only the matching branch executes in OCREngine.recognize_file. | Branch body |
| 147 | raise FileNotFoundError(image_path) | Exception | Raises FileNotFoundError(image_path). | Unwinds until a compatible handler catches it. | Exception handlers |
| 148 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 149 | image = cv2.imread(str(image_path)) | Assignment / annotation | Updates image from cv2.imread(str(image_path)). | Evaluated in OCREngine.recognize_file; state changes may affect later calls. | image |
| 150 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 151 | if image is None: | Conditional | Checks image is None. | Only the matching branch executes in OCREngine.recognize_file. | Branch body |
| 152 | raise ValueError( | Exception | Raises ValueError(f'Cannot decode: {image_path}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 153 | f"Cannot decode: {image_path}" | Statement / continuation | Contributes f"Cannot decode: {image_path}" to the surrounding expression, declaration or configuration. | Interpreted in OCREngine.recognize_file; effects depend on adjacent lines. | Enclosing construct |
| 154 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 155 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 156 | return self.recognize(image) | Return | Exits with self.recognize(image). | Control and any result return to the caller. | Caller |
| 157 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 158 | @staticmethod | Statement / continuation | Contributes @staticmethod to the surrounding expression, declaration or configuration. | Interpreted in OCREngine; effects depend on adjacent lines. | Enclosing construct |
| 159 | def save_results(raw_results, output_dir): | Function definition | Binds save_results with arguments raw_results, output_dir . | Defines the callable during module or class initialization; body runs on invocation. | save_results |
| 160 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 161 | output_dir = Path(output_dir) | Assignment / annotation | Updates output_dir from Path(output_dir). | Evaluated in OCREngine.save_results; state changes may affect later calls. | output_dir |
| 162 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 163 | output_dir.mkdir( | Function or method call | Applies output_dir.mkdir to the configured arguments. | Runs when OCREngine.save_results reaches the expression. | output_dir.mkdir |
| 164 | parents=True, | Statement / continuation | Contributes parents=True, to the surrounding expression, declaration or configuration. | Interpreted in OCREngine.save_results; effects depend on adjacent lines. | Enclosing construct |
| 165 | exist_ok=True | Statement / continuation | Contributes exist_ok=True to the surrounding expression, declaration or configuration. | Interpreted in OCREngine.save_results; effects depend on adjacent lines. | Enclosing construct |
| 166 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 167 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 168 | for result in raw_results: | Iteration | Binds result for members of raw_results. | Repeats the enclosed operations in OCREngine.save_results. | Loop body |
| 169 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 170 | result.save_to_img(str(output_dir)) | Function or method call | Applies result.save_to_img to str(output_dir). | Runs when OCREngine.save_results reaches the expression. | result.save_to_img |
| 171 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 172 | result.save_to_json(str(output_dir)) | Function or method call | Applies result.save_to_json to str(output_dir). | Runs when OCREngine.save_results reaches the expression. | result.save_to_json |

<a id="f-ffad0048e134b9"></a>

#### 10.60 Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/ocr_node.py

- Package and format booster_t2_perception · python · mode depends on caller. 623 lines.
- Role ocr node — ROS 2 node, interface, configuration or launch support.
- Entry Python import / console entry point if registered.
- References [Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/ocr_engine.py](#f-2ce63f7374e6c6), [Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/ocr_visualizer.py](#f-92b0e8aa5a633a).
- Referenced by No incoming static filename match.
- Definitions OCRNode L24, main L551, __init__ L26, image_callback L216, processing_loop L234, process_frame L323, stop L512.

**Original source with line numbers**

```python
    1  import hashlib
    2  import json
    3  import threading
    4  import time
    5  
    6  import cv2
    7  import rclpy
    8  
    9  from cv_bridge import CvBridge
   10  from rclpy.node import Node
   11  from rclpy.qos import (
   12      QoSProfile,
   13      ReliabilityPolicy,
   14      DurabilityPolicy,
   15      HistoryPolicy,
   16  )
   17  from sensor_msgs.msg import Image
   18  from std_msgs.msg import String
   19  
   20  from .ocr_engine import OCREngine
   21  from .ocr_visualizer import OCRVisualizer
   22  
   23  
   24  class OCRNode(Node):
   25  
   26      def __init__(self):
   27  
   28          super().__init__("ocr_node")
   29  
   30          # 01. Declare configurable parameters.
   31  
   32          self.declare_parameter(
   33              "image_topic", "/camera/image_raw"
   34          )
   35  
   36          self.declare_parameter(
   37              "result_topic", "/ocr/results"
   38          )
   39  
   40          self.declare_parameter("ocr_width", 480)
   41          self.declare_parameter("ocr_height", 360)
   42          self.declare_parameter("min_confidence", 0.70)
   43          self.declare_parameter("max_processing_hz", 2.0)
   44          self.declare_parameter("skip_duplicates", True)
   45          self.declare_parameter("publish_annotated_image", True)
   46          self.declare_parameter("annotated_image_topic", "/ocr/image")
   47          self.declare_parameter("font_path", "")
   48          self.declare_parameter("font_size", 18)
   49  
   50          # 02. Read parameter values.
   51  
   52          self.image_topic = self.get_parameter(
   53              "image_topic"
   54          ).value
   55  
   56          self.result_topic = self.get_parameter(
   57              "result_topic"
   58          ).value
   59  
   60          self.width = self.get_parameter(
   61              "ocr_width"
   62          ).value
   63  
   64          self.height = self.get_parameter(
   65              "ocr_height"
   66          ).value
   67  
   68          self.min_confidence = self.get_parameter(
   69              "min_confidence"
   70          ).value
   71  
   72          self.max_hz = self.get_parameter(
   73              "max_processing_hz"
   74          ).value
   75  
   76          self.skip_duplicates = self.get_parameter(
   77              "skip_duplicates"
   78          ).value
   79  
   80          # 03. Validate configuration.
   81  
   82          if self.width <= 0 or self.height <= 0:
   83              raise ValueError("Invalid OCR resolution")
   84  
   85          if self.max_hz <= 0:
   86              raise ValueError("Invalid processing frequency")
   87  
   88          if not 0.0 <= self.min_confidence <= 1.0:
   89              raise ValueError("Invalid confidence threshold")
   90  
   91          self.processing_interval = 1.0 / self.max_hz
   92  
   93          # 04. Initialize shared frame buffer.
   94  
   95          self.condition = threading.Condition()
   96  
   97          self.latest_frame = None
   98          self.running = True
   99          self.last_frame_hash = None
  100  
  101          # 05. Initialize statistics.
  102  
  103          self.received_frames = 0
  104          self.replaced_frames = 0
  105          self.processed_frames = 0
  106          self.skipped_duplicates = 0
  107          self.failed_frames = 0
  108          self.invalid_timestamps = 0
  109          self.total_processing_time = 0.0
  110  
  111          self.bridge = CvBridge()
  112  
  113          self.publish_annotated_image = self.get_parameter(
  114              "publish_annotated_image"
  115          ).value
  116  
  117          self.annotated_image_topic = self.get_parameter(
  118              "annotated_image_topic"
  119          ).value
  120  
  121          self.visualizer = None
  122  
  123          if self.publish_annotated_image:
  124  
  125              self.visualizer = OCRVisualizer(
  126                  font_path=self.get_parameter(
  127                      "font_path"
  128                  ).value,
  129                  font_size=self.get_parameter(
  130                      "font_size"
  131                  ).value,
  132              )
  133  
  134              if self.visualizer.font_path:
  135  
  136                  self.get_logger().info(
  137                      f"OCR font: {self.visualizer.font_path}"
  138                  )
  139  
  140              else:
  141  
  142                  self.get_logger().warning(
  143                      "No CJK font found; using ASCII labels"
  144                  )
  145  
  146          # 06. Configure camera QoS.
  147  
  148          camera_qos = QoSProfile(
  149              history=HistoryPolicy.KEEP_LAST,
  150              depth=1,
  151              reliability=ReliabilityPolicy.BEST_EFFORT,
  152              durability=DurabilityPolicy.VOLATILE,
  153          )
  154  
  155          # 07. Create camera subscriber.
  156  
  157          self.subscription = self.create_subscription(
  158              Image,
  159              self.image_topic,
  160              self.image_callback,
  161              camera_qos,
  162          )
  163  
  164          # 08. Create result publisher.
  165  
  166          self.result_publisher = self.create_publisher(
  167              String,
  168              self.result_topic,
  169              10,
  170          )
  171  
  172          self.annotated_publisher = None
  173  
  174          if self.publish_annotated_image:
  175  
  176              self.annotated_publisher = self.create_publisher(
  177                  Image,
  178                  self.annotated_image_topic,
  179                  camera_qos,
  180              )
  181  
  182          # 09. Start independent OCR worker.
  183  
  184          self.worker = threading.Thread(
  185              target=self.processing_loop,
  186              name="ocr_worker",
  187              daemon=False,
  188          )
  189  
  190          self.worker.start()
  191  
  192          self.get_logger().info(
  193              "===== PRODUCTION OCR NODE STARTED ====="
  194          )
  195  
  196          self.get_logger().info(
  197              f"Input: {self.image_topic}"
  198          )
  199  
  200          self.get_logger().info(
  201              f"Output: {self.result_topic}"
  202          )
  203  
  204          self.get_logger().info(
  205              f"OCR resolution: {self.width}x{self.height}"
  206          )
  207  
  208          self.get_logger().info(
  209              f"Maximum processing frequency: {self.max_hz} Hz"
  210          )
  211  
  212          self.get_logger().info(
  213              f"Skip duplicates: {self.skip_duplicates}"
  214          )
  215  
  216      def image_callback(self, message):
  217  
  218          # Store only the newest received frame.
  219  
  220          with self.condition:
  221  
  222              if not self.running:
  223                  return
  224  
  225              self.received_frames += 1
  226  
  227              if self.latest_frame is not None:
  228                  self.replaced_frames += 1
  229  
  230              self.latest_frame = message
  231  
  232              self.condition.notify()
  233  
  234      def processing_loop(self):
  235  
  236          # Initialize PaddleOCR inside its worker thread.
  237  
  238          try:
  239  
  240              self.get_logger().info(
  241                  "Initializing OCR engine..."
  242              )
  243  
  244              engine = OCREngine(
  245                  min_confidence=self.min_confidence
  246              )
  247  
  248              self.get_logger().info(
  249                  "OCR engine ready"
  250              )
  251  
  252          except Exception as error:
  253  
  254              self.get_logger().error(
  255                  f"OCR initialization failed: {error}"
  256              )
  257  
  258              with self.condition:
  259                  self.running = False
  260                  self.condition.notify_all()
  261  
  262              return
  263  
  264          next_processing_time = 0.0
  265  
  266          while True:
  267  
  268              # Wait until a frame is available and
  269              # the processing interval has elapsed.
  270  
  271              with self.condition:
  272  
  273                  while self.running:
  274  
  275                      if self.latest_frame is None:
  276  
  277                          self.condition.wait()
  278                          continue
  279  
  280                      remaining = (
  281                          next_processing_time
  282                          - time.monotonic()
  283                      )
  284  
  285                      if remaining > 0:
  286  
  287                          self.condition.wait(
  288                              timeout=remaining
  289                          )
  290  
  291                          continue
  292  
  293                      break
  294  
  295                  if not self.running:
  296                      break
  297  
  298                  message = self.latest_frame
  299                  self.latest_frame = None
  300  
  301              next_processing_time = (
  302                  time.monotonic()
  303                  + self.processing_interval
  304              )
  305  
  306              try:
  307  
  308                  self.process_frame(
  309                      message,
  310                      engine,
  311                  )
  312  
  313              except Exception as error:
  314  
  315                  self.failed_frames += 1
  316  
  317                  if rclpy.ok():
  318  
  319                      self.get_logger().error(
  320                          f"OCR processing failed: {error}"
  321                      )
  322  
  323      def process_frame(self, message, engine):
  324  
  325          start_time = time.perf_counter()
  326  
  327          # 01. Calculate camera timestamp and frame age.
  328  
  329          stamp_ns = (
  330              message.header.stamp.sec * 1000000000
  331              + message.header.stamp.nanosec
  332          )
  333  
  334          # Validate the source timestamp before inference.
  335          if (
  336              stamp_ns <= 0
  337              or not 0 <= message.header.stamp.nanosec < 1000000000
  338          ):
  339  
  340              self.invalid_timestamps += 1
  341  
  342              self.get_logger().warning(
  343                  "OCR rejected invalid camera timestamp"
  344              )
  345  
  346              return
  347  
  348          age = (
  349              self.get_clock().now().nanoseconds
  350              - stamp_ns
  351          ) / 1e9
  352  
  353          # Allow small future-clock differences up to 50 ms.
  354          if age < -0.050:
  355  
  356              self.invalid_timestamps += 1
  357  
  358              self.get_logger().warning(
  359                  f"OCR rejected future timestamp: {age:.6f}s"
  360              )
  361  
  362              return
  363  
  364          frame_age = max(0.0, age)
  365  
  366          # 02. Convert ROS image to OpenCV.
  367  
  368          image = self.bridge.imgmsg_to_cv2(
  369              message,
  370              desired_encoding="bgr8",
  371          )
  372  
  373          # 03. Detect identical consecutive images.
  374  
  375          frame_hash = None
  376  
  377          if self.skip_duplicates:
  378  
  379              frame_hash = hashlib.blake2b(
  380                  image.tobytes(),
  381                  digest_size=16,
  382              ).digest()
  383  
  384              if frame_hash == self.last_frame_hash:
  385  
  386                  self.skipped_duplicates += 1
  387                  return
  388  
  389          # 04. Resize image for OCR inference.
  390  
  391          resized = cv2.resize(
  392              image,
  393              (self.width, self.height),
  394              interpolation=cv2.INTER_AREA,
  395          )
  396  
  397          # 05. Execute the existing OCR engine.
  398  
  399          result, _ = engine.recognize(resized)
  400  
  401          elapsed = time.perf_counter() - start_time
  402  
  403          result_latency = (
  404              self.get_clock().now().nanoseconds
  405              - stamp_ns
  406          ) / 1e9
  407  
  408          if result_latency < 0:
  409  
  410              self.invalid_timestamps += 1
  411  
  412              self.get_logger().warning(
  413                  "OCR rejected negative result latency: "
  414                  f"{result_latency:.6f}s"
  415              )
  416  
  417              return
  418  
  419          # 06. Generate structured recognition results.
  420  
  421          payload = {
  422              "frame_id": message.header.frame_id,
  423  
  424              "stamp": {
  425                  "sec": message.header.stamp.sec,
  426                  "nanosec": message.header.stamp.nanosec,
  427              },
  428  
  429              "camera_width": message.width,
  430              "camera_height": message.height,
  431  
  432              "ocr_width": self.width,
  433              "ocr_height": self.height,
  434  
  435              "polygon_coordinate_space": "ocr_image",
  436  
  437              "frame_age_seconds": frame_age,
  438              "inference_seconds": result["inference_seconds"],
  439              "processing_seconds": elapsed,
  440              "result_latency_seconds": result_latency,
  441  
  442              "text_count": result["text_count"],
  443              "detections": result["detections"],
  444          }
  445  
  446          # 07. Convert results to JSON.
  447  
  448          output = String()
  449  
  450          output.data = json.dumps(
  451              payload,
  452              ensure_ascii=False,
  453              allow_nan=False,
  454          )
  455  
  456          # 08. Publish recognition results.
  457  
  458          if not rclpy.ok():
  459              return
  460  
  461          self.result_publisher.publish(output)
  462  
  463          if self.annotated_publisher is not None:
  464  
  465              try:
  466  
  467                  annotated = self.visualizer.annotate(
  468                      image,
  469                      result,
  470                  )
  471  
  472                  annotated_message = self.bridge.cv2_to_imgmsg(
  473                      annotated,
  474                      encoding="bgr8",
  475                  )
  476  
  477                  annotated_message.header = message.header
  478  
  479                  if rclpy.ok():
  480  
  481                      self.annotated_publisher.publish(
  482                          annotated_message
  483                      )
  484  
  485              except Exception as error:
  486  
  487                  if rclpy.ok():
  488  
  489                      self.get_logger().error(
  490                          f"Image annotation failed: {error}"
  491                      )
  492  
  493          # 09. Update successful processing statistics.
  494  
  495          self.last_frame_hash = frame_hash
  496          self.processed_frames += 1
  497          self.total_processing_time += elapsed
  498  
  499          self.get_logger().info(
  500              f"Processed: {self.processed_frames} | "
  501              f"Texts: {result['text_count']} | "
  502              f"Time: {elapsed:.3f}s"
  503          )
  504  
  505          for item in result["detections"]:
  506  
  507              self.get_logger().info(
  508                  f"  {item['text']} | "
  509                  f"{item['confidence']:.4f}"
  510              )
  511  
  512      def stop(self):
  513  
  514          # Stop accepting new frames and wake worker.
  515  
  516          with self.condition:
  517  
  518              self.running = False
  519              self.latest_frame = None
  520              self.condition.notify_all()
  521  
  522          # Wait for the current inference to finish.
  523  
  524          self.worker.join()
  525  
  526          # Print final statistics.
  527  
  528          print()
  529          print("===== PRODUCTION OCR SUMMARY =====")
  530          print("Received frames:", self.received_frames)
  531          print("Replaced frames:", self.replaced_frames)
  532          print("Processed frames:", self.processed_frames)
  533          print("Skipped duplicates:", self.skipped_duplicates)
  534          print("Failed frames:", self.failed_frames)
  535          print("Invalid timestamps:", self.invalid_timestamps)
  536  
  537          if self.processed_frames > 0:
  538  
  539              average = (
  540                  self.total_processing_time
  541                  / self.processed_frames
  542              )
  543  
  544              print(
  545                  "Average processing:",
  546                  round(average, 3),
  547                  "seconds",
  548              )
  549  
  550  
  551  def main(args=None):
  552  
  553      rclpy.init(args=args)
  554  
  555      node = None
  556  
  557      try:
  558  
  559          node = OCRNode()
  560  
  561          rclpy.spin(node)
  562  
  563      except KeyboardInterrupt:
  564  
  565          pass
  566  
  567      except rclpy.executors.ExternalShutdownException:
  568  
  569          pass
  570  
  571      finally:
  572  
  573          if node is not None:
  574  
  575              print(
  576                  "[SHUTDOWN] Calling node.stop()",
  577                  flush=True,
  578              )
  579  
  580              node.stop()
  581  
  582              print(
  583                  "[SHUTDOWN] node.stop() completed",
  584                  flush=True,
  585              )
  586  
  587              print(
  588                  "[SHUTDOWN] Destroying OCR node",
  589                  flush=True,
  590              )
  591  
  592              node.destroy_node()
  593  
  594              print(
  595                  "[SHUTDOWN] OCR node destroyed",
  596                  flush=True,
  597              )
  598  
  599          if rclpy.ok():
  600  
  601              print(
  602                  "[SHUTDOWN] Shutting down ROS context",
  603                  flush=True,
  604              )
  605  
  606              rclpy.shutdown()
  607  
  608          if not rclpy.ok():
  609  
  610              print(
  611                  "[SHUTDOWN] ROS context inactive",
  612                  flush=True,
  613              )
  614  
  615          print(
  616              "[SHUTDOWN] main() completed",
  617              flush=True,
  618          )
  619  
  620  
  621  if __name__ == "__main__":
  622  
  623      main()
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | import hashlib | Python import | import hashlib | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 2 | import json | Python import | import json | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 3 | import threading | Python import | import threading | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | import cv2 | Python import | import cv2 | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 | import rclpy | Python import | import rclpy | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | from cv_bridge import CvBridge | Python import | from cv_bridge import CvBridge | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 | from rclpy.node import Node | Python import | from rclpy.node import Node | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 | from rclpy.qos import ( | Python import | from rclpy.qos import QoSProfile, ReliabilityPolicy, DurabilityPolicy, HistoryPolicy | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 | QoSProfile, | Statement / continuation | Contributes QoSProfile, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | ReliabilityPolicy, | Statement / continuation | Contributes ReliabilityPolicy, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | DurabilityPolicy, | Statement / continuation | Contributes DurabilityPolicy, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | HistoryPolicy, | Statement / continuation | Contributes HistoryPolicy, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 17 | from sensor_msgs.msg import Image | Python import | from sensor_msgs.msg import Image | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 | from std_msgs.msg import String | Python import | from std_msgs.msg import String | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | from .ocr_engine import OCREngine | Python import | from .ocr_engine import OCREngine | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 21 | from .ocr_visualizer import OCRVisualizer | Python import | from .ocr_visualizer import OCRVisualizer | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | class OCRNode(Node): | Class definition | Binds OCRNode with bases Node. | Class body is evaluated when the definition is reached. | OCRNode |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | def __init__(self): | Function definition | Binds __init__ with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | super().__init__("ocr_node") | Function or method call | Applies super().__init__ to 'ocr_node'. | Runs when OCRNode.__init__ reaches the expression. | super().__init__ |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | # 01. Declare configurable parameters. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | self.declare_parameter( | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'image_topic', '/camera/image_raw'. Runs in OCRNode.__init__. | self.declare_parameter |
| 33 | "image_topic", "/camera/image_raw" | Statement / continuation | Contributes "image_topic", "/camera/image_raw" to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 34 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | self.declare_parameter( | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'result_topic', '/ocr/results'. Runs in OCRNode.__init__. | self.declare_parameter |
| 37 | "result_topic", "/ocr/results" | Statement / continuation | Contributes "result_topic", "/ocr/results" to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 38 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | self.declare_parameter("ocr_width", 480) | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'ocr_width', 480. Runs in OCRNode.__init__. | self.declare_parameter |
| 41 | self.declare_parameter("ocr_height", 360) | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'ocr_height', 360. Runs in OCRNode.__init__. | self.declare_parameter |
| 42 | self.declare_parameter("min_confidence", 0.70) | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'min_confidence', 0.7. Runs in OCRNode.__init__. | self.declare_parameter |
| 43 | self.declare_parameter("max_processing_hz", 2.0) | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'max_processing_hz', 2.0. Runs in OCRNode.__init__. | self.declare_parameter |
| 44 | self.declare_parameter("skip_duplicates", True) | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'skip_duplicates', True. Runs in OCRNode.__init__. | self.declare_parameter |
| 45 | self.declare_parameter("publish_annotated_image", True) | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'publish_annotated_image', True. Runs in OCRNode.__init__. | self.declare_parameter |
| 46 | self.declare_parameter("annotated_image_topic", "/ocr/image") | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'annotated_image_topic', '/ocr/image'. Runs in OCRNode.__init__. | self.declare_parameter |
| 47 | self.declare_parameter("font_path", "") | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'font_path', ''. Runs in OCRNode.__init__. | self.declare_parameter |
| 48 | self.declare_parameter("font_size", 18) | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'font_size', 18. Runs in OCRNode.__init__. | self.declare_parameter |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | # 02. Read parameter values. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | self.image_topic = self.get_parameter( | ROS parameter lookup | Reads the current configured value. | 'image_topic'. Runs in OCRNode.__init__. | self.get_parameter |
| 53 | "image_topic" | Statement / continuation | Contributes "image_topic" to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 54 | ).value | Statement / continuation | Contributes ).value to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 | self.result_topic = self.get_parameter( | ROS parameter lookup | Reads the current configured value. | 'result_topic'. Runs in OCRNode.__init__. | self.get_parameter |
| 57 | "result_topic" | Statement / continuation | Contributes "result_topic" to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 58 | ).value | Statement / continuation | Contributes ).value to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | self.width = self.get_parameter( | ROS parameter lookup | Reads the current configured value. | 'ocr_width'. Runs in OCRNode.__init__. | self.get_parameter |
| 61 | "ocr_width" | Statement / continuation | Contributes "ocr_width" to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 62 | ).value | Statement / continuation | Contributes ).value to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | self.height = self.get_parameter( | ROS parameter lookup | Reads the current configured value. | 'ocr_height'. Runs in OCRNode.__init__. | self.get_parameter |
| 65 | "ocr_height" | Statement / continuation | Contributes "ocr_height" to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 66 | ).value | Statement / continuation | Contributes ).value to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | self.min_confidence = self.get_parameter( | ROS parameter lookup | Reads the current configured value. | 'min_confidence'. Runs in OCRNode.__init__. | self.get_parameter |
| 69 | "min_confidence" | Statement / continuation | Contributes "min_confidence" to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 70 | ).value | Statement / continuation | Contributes ).value to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 | self.max_hz = self.get_parameter( | ROS parameter lookup | Reads the current configured value. | 'max_processing_hz'. Runs in OCRNode.__init__. | self.get_parameter |
| 73 | "max_processing_hz" | Statement / continuation | Contributes "max_processing_hz" to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 74 | ).value | Statement / continuation | Contributes ).value to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 | self.skip_duplicates = self.get_parameter( | ROS parameter lookup | Reads the current configured value. | 'skip_duplicates'. Runs in OCRNode.__init__. | self.get_parameter |
| 77 | "skip_duplicates" | Statement / continuation | Contributes "skip_duplicates" to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 78 | ).value | Statement / continuation | Contributes ).value to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 | # 03. Validate configuration. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 | if self.width &lt;= 0 or self.height &lt;= 0: | Conditional | Checks self.width &lt;= 0 or self.height &lt;= 0. | Only the matching branch executes in OCRNode.__init__. | Branch body |
| 83 | raise ValueError("Invalid OCR resolution") | Exception | Raises ValueError('Invalid OCR resolution'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 | if self.max_hz &lt;= 0: | Conditional | Checks self.max_hz &lt;= 0. | Only the matching branch executes in OCRNode.__init__. | Branch body |
| 86 | raise ValueError("Invalid processing frequency") | Exception | Raises ValueError('Invalid processing frequency'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 88 | if not 0.0 &lt;= self.min_confidence &lt;= 1.0: | Conditional | Checks not 0.0 &lt;= self.min_confidence &lt;= 1.0. | Only the matching branch executes in OCRNode.__init__. | Branch body |
| 89 | raise ValueError("Invalid confidence threshold") | Exception | Raises ValueError('Invalid confidence threshold'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 90 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 91 | self.processing_interval = 1.0 / self.max_hz | Assignment / annotation | Updates self.processing_interval from 1.0 / self.max_hz. | Evaluated in OCRNode.__init__; state changes may affect later calls. | self.processing_interval |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | # 04. Initialize shared frame buffer. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 94 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 95 | self.condition = threading.Condition() | Assignment / annotation | Updates self.condition from threading.Condition(). | Evaluated in OCRNode.__init__; state changes may affect later calls. | self.condition |
| 96 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 97 | self.latest_frame = None | Assignment / annotation | Updates self.latest_frame from None. | Evaluated in OCRNode.__init__; state changes may affect later calls. | self.latest_frame |
| 98 | self.running = True | Assignment / annotation | Updates self.running from True. | Evaluated in OCRNode.__init__; state changes may affect later calls. | self.running |
| 99 | self.last_frame_hash = None | Assignment / annotation | Updates self.last_frame_hash from None. | Evaluated in OCRNode.__init__; state changes may affect later calls. | self.last_frame_hash |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 | # 05. Initialize statistics. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 102 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 103 | self.received_frames = 0 | Assignment / annotation | Updates self.received_frames from 0. | Evaluated in OCRNode.__init__; state changes may affect later calls. | self.received_frames |
| 104 | self.replaced_frames = 0 | Assignment / annotation | Updates self.replaced_frames from 0. | Evaluated in OCRNode.__init__; state changes may affect later calls. | self.replaced_frames |
| 105 | self.processed_frames = 0 | Assignment / annotation | Updates self.processed_frames from 0. | Evaluated in OCRNode.__init__; state changes may affect later calls. | self.processed_frames |
| 106 | self.skipped_duplicates = 0 | Assignment / annotation | Updates self.skipped_duplicates from 0. | Evaluated in OCRNode.__init__; state changes may affect later calls. | self.skipped_duplicates |
| 107 | self.failed_frames = 0 | Assignment / annotation | Updates self.failed_frames from 0. | Evaluated in OCRNode.__init__; state changes may affect later calls. | self.failed_frames |
| 108 | self.invalid_timestamps = 0 | Assignment / annotation | Updates self.invalid_timestamps from 0. | Evaluated in OCRNode.__init__; state changes may affect later calls. | self.invalid_timestamps |
| 109 | self.total_processing_time = 0.0 | Assignment / annotation | Updates self.total_processing_time from 0.0. | Evaluated in OCRNode.__init__; state changes may affect later calls. | self.total_processing_time |
| 110 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 111 | self.bridge = CvBridge() | Assignment / annotation | Updates self.bridge from CvBridge(). | Evaluated in OCRNode.__init__; state changes may affect later calls. | self.bridge |
| 112 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 113 | self.publish_annotated_image = self.get_parameter( | ROS parameter lookup | Reads the current configured value. | 'publish_annotated_image'. Runs in OCRNode.__init__. | self.get_parameter |
| 114 | "publish_annotated_image" | Statement / continuation | Contributes "publish_annotated_image" to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 115 | ).value | Statement / continuation | Contributes ).value to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 116 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 117 | self.annotated_image_topic = self.get_parameter( | ROS parameter lookup | Reads the current configured value. | 'annotated_image_topic'. Runs in OCRNode.__init__. | self.get_parameter |
| 118 | "annotated_image_topic" | Statement / continuation | Contributes "annotated_image_topic" to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 119 | ).value | Statement / continuation | Contributes ).value to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 120 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 121 | self.visualizer = None | Assignment / annotation | Updates self.visualizer from None. | Evaluated in OCRNode.__init__; state changes may affect later calls. | self.visualizer |
| 122 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 123 | if self.publish_annotated_image: | Conditional | Checks self.publish_annotated_image. | Only the matching branch executes in OCRNode.__init__. | Branch body |
| 124 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 125 | self.visualizer = OCRVisualizer( | Assignment / annotation | Updates self.visualizer from OCRVisualizer(font_path=self.get_parameter('font_path').value, font_size=self.get_parameter('font_size').value). | Evaluated in OCRNode.__init__; state changes may affect later calls. | self.visualizer |
| 126 | font_path=self.get_parameter( | ROS parameter lookup | Reads the current configured value. | 'font_path'. Runs in OCRNode.__init__. | self.get_parameter |
| 127 | "font_path" | Statement / continuation | Contributes "font_path" to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 128 | ).value, | Statement / continuation | Contributes ).value, to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 129 | font_size=self.get_parameter( | ROS parameter lookup | Reads the current configured value. | 'font_size'. Runs in OCRNode.__init__. | self.get_parameter |
| 130 | "font_size" | Statement / continuation | Contributes "font_size" to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 131 | ).value, | Statement / continuation | Contributes ).value, to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 132 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 133 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 134 | if self.visualizer.font_path: | Conditional | Checks self.visualizer.font_path. | Only the matching branch executes in OCRNode.__init__. | Branch body |
| 135 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 136 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to f'OCR font: {self.visualizer.font_path}'. | Runs when OCRNode.__init__ reaches the expression. | self.get_logger().info |
| 137 | f"OCR font: {self.visualizer.font_path}" | Statement / continuation | Contributes f"OCR font: {self.visualizer.font_path}" to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 138 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 139 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 140 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 141 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 142 | self.get_logger().warning( | Function or method call | Applies self.get_logger().warning to 'No CJK font found; using ASCII labels'. | Runs when OCRNode.__init__ reaches the expression. | self.get_logger().warning |
| 143 | "No CJK font found; using ASCII labels" | Statement / continuation | Contributes "No CJK font found; using ASCII labels" to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 144 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 145 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 146 | # 06. Configure camera QoS. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 147 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 148 | camera_qos = QoSProfile( | Assignment / annotation | Updates camera_qos from QoSProfile(history=HistoryPolicy.KEEP_LAST, depth=1, reliability=ReliabilityPolicy.BEST_EFFORT, durability=DurabilityPolicy.VOLATILE). | Evaluated in OCRNode.__init__; state changes may affect later calls. | camera_qos |
| 149 | history=HistoryPolicy.KEEP_LAST, | Statement / continuation | Contributes history=HistoryPolicy.KEEP_LAST, to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 150 | depth=1, | Statement / continuation | Contributes depth=1, to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 151 | reliability=ReliabilityPolicy.BEST_EFFORT, | Statement / continuation | Contributes reliability=ReliabilityPolicy.BEST_EFFORT, to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 152 | durability=DurabilityPolicy.VOLATILE, | Statement / continuation | Contributes durability=DurabilityPolicy.VOLATILE, to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 153 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 154 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 155 | # 07. Create camera subscriber. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 156 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 157 | self.subscription = self.create_subscription( | Subscription registration | Registers a reader and hands compatible received messages to the configured callback. | Image, self.image_topic, self.image_callback, camera_qos. Runs in OCRNode.__init__. | self.create_subscription |
| 158 | Image, | Statement / continuation | Contributes Image, to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 159 | self.image_topic, | Statement / continuation | Contributes self.image_topic, to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 160 | self.image_callback, | Statement / continuation | Contributes self.image_callback, to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 161 | camera_qos, | Statement / continuation | Contributes camera_qos, to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 162 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 163 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 164 | # 08. Create result publisher. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 165 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 166 | self.result_publisher = self.create_publisher( | Publisher registration | Registers a writer with the selected message type, topic and QoS. Messages are sent by a separate publish call. | String, self.result_topic, 10. Runs in OCRNode.__init__. | self.create_publisher |
| 167 | String, | Statement / continuation | Contributes String, to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 168 | self.result_topic, | Statement / continuation | Contributes self.result_topic, to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 169 | 10, | Statement / continuation | Contributes 10, to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 170 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 171 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 172 | self.annotated_publisher = None | Assignment / annotation | Updates self.annotated_publisher from None. | Evaluated in OCRNode.__init__; state changes may affect later calls. | self.annotated_publisher |
| 173 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 174 | if self.publish_annotated_image: | Conditional | Checks self.publish_annotated_image. | Only the matching branch executes in OCRNode.__init__. | Branch body |
| 175 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 176 | self.annotated_publisher = self.create_publisher( | Publisher registration | Registers a writer with the selected message type, topic and QoS. Messages are sent by a separate publish call. | Image, self.annotated_image_topic, camera_qos. Runs in OCRNode.__init__. | self.create_publisher |
| 177 | Image, | Statement / continuation | Contributes Image, to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 178 | self.annotated_image_topic, | Statement / continuation | Contributes self.annotated_image_topic, to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 179 | camera_qos, | Statement / continuation | Contributes camera_qos, to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 180 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 181 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 182 | # 09. Start independent OCR worker. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 183 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 184 | self.worker = threading.Thread( | Assignment / annotation | Updates self.worker from threading.Thread(target=self.processing_loop, name='ocr_worker', daemon=False). | Evaluated in OCRNode.__init__; state changes may affect later calls. | self.worker |
| 185 | target=self.processing_loop, | Statement / continuation | Contributes target=self.processing_loop, to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 186 | name="ocr_worker", | Statement / continuation | Contributes name="ocr_worker", to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 187 | daemon=False, | Statement / continuation | Contributes daemon=False, to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 188 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 189 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 190 | self.worker.start() | Function or method call | Applies self.worker.start to the configured arguments. | Runs when OCRNode.__init__ reaches the expression. | self.worker.start |
| 191 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 192 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to '===== PRODUCTION OCR NODE STARTED ====='. | Runs when OCRNode.__init__ reaches the expression. | self.get_logger().info |
| 193 | "===== PRODUCTION OCR NODE STARTED =====" | Statement / continuation | Contributes "===== PRODUCTION OCR NODE STARTED =====" to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 194 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 195 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 196 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to f'Input: {self.image_topic}'. | Runs when OCRNode.__init__ reaches the expression. | self.get_logger().info |
| 197 | f"Input: {self.image_topic}" | Statement / continuation | Contributes f"Input: {self.image_topic}" to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 198 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 199 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 200 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to f'Output: {self.result_topic}'. | Runs when OCRNode.__init__ reaches the expression. | self.get_logger().info |
| 201 | f"Output: {self.result_topic}" | Statement / continuation | Contributes f"Output: {self.result_topic}" to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 202 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 203 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 204 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to f'OCR resolution: {self.width}x{self.height}'. | Runs when OCRNode.__init__ reaches the expression. | self.get_logger().info |
| 205 | f"OCR resolution: {self.width}x{self.height}" | Statement / continuation | Contributes f"OCR resolution: {self.width}x{self.height}" to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 206 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 207 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 208 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to f'Maximum processing frequency: {self.max_hz} Hz'. | Runs when OCRNode.__init__ reaches the expression. | self.get_logger().info |
| 209 | f"Maximum processing frequency: {self.max_hz} Hz" | Statement / continuation | Contributes f"Maximum processing frequency: {self.max_hz} Hz" to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 210 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 211 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 212 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to f'Skip duplicates: {self.skip_duplicates}'. | Runs when OCRNode.__init__ reaches the expression. | self.get_logger().info |
| 213 | f"Skip duplicates: {self.skip_duplicates}" | Statement / continuation | Contributes f"Skip duplicates: {self.skip_duplicates}" to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 214 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 215 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 216 | def image_callback(self, message): | Function definition | Binds image_callback with arguments self, message . | Defines the callable during module or class initialization; body runs on invocation. | image_callback |
| 217 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 218 | # Store only the newest received frame. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 219 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 220 | with self.condition: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 221 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 222 | if not self.running: | Conditional | Checks not self.running. | Only the matching branch executes in OCRNode.image_callback. | Branch body |
| 223 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 224 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 225 | self.received_frames += 1 | Assignment / annotation | Updates self.received_frames from 1. | Evaluated in OCRNode.image_callback; state changes may affect later calls. | self.received_frames |
| 226 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 227 | if self.latest_frame is not None: | Conditional | Checks self.latest_frame is not None. | Only the matching branch executes in OCRNode.image_callback. | Branch body |
| 228 | self.replaced_frames += 1 | Assignment / annotation | Updates self.replaced_frames from 1. | Evaluated in OCRNode.image_callback; state changes may affect later calls. | self.replaced_frames |
| 229 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 230 | self.latest_frame = message | Assignment / annotation | Updates self.latest_frame from message. | Evaluated in OCRNode.image_callback; state changes may affect later calls. | self.latest_frame |
| 231 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 232 | self.condition.notify() | Function or method call | Applies self.condition.notify to the configured arguments. | Runs when OCRNode.image_callback reaches the expression. | self.condition.notify |
| 233 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 234 | def processing_loop(self): | Function definition | Binds processing_loop with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | processing_loop |
| 235 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 236 | # Initialize PaddleOCR inside its worker thread. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 237 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 238 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.processing_loop; effects depend on adjacent lines. | Enclosing construct |
| 239 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 240 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to 'Initializing OCR engine...'. | Runs when OCRNode.processing_loop reaches the expression. | self.get_logger().info |
| 241 | "Initializing OCR engine..." | Statement / continuation | Contributes "Initializing OCR engine..." to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.processing_loop; effects depend on adjacent lines. | Enclosing construct |
| 242 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 243 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 244 | engine = OCREngine( | Assignment / annotation | Updates engine from OCREngine(min_confidence=self.min_confidence). | Evaluated in OCRNode.processing_loop; state changes may affect later calls. | engine |
| 245 | min_confidence=self.min_confidence | Statement / continuation | Contributes min_confidence=self.min_confidence to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.processing_loop; effects depend on adjacent lines. | Enclosing construct |
| 246 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 247 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 248 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to 'OCR engine ready'. | Runs when OCRNode.processing_loop reaches the expression. | self.get_logger().info |
| 249 | "OCR engine ready" | Statement / continuation | Contributes "OCR engine ready" to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.processing_loop; effects depend on adjacent lines. | Enclosing construct |
| 250 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 251 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 252 | except Exception as error: | Statement / continuation | Contributes except Exception as error: to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.processing_loop; effects depend on adjacent lines. | Enclosing construct |
| 253 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 254 | self.get_logger().error( | Function or method call | Applies self.get_logger().error to f'OCR initialization failed: {error}'. | Runs when OCRNode.processing_loop reaches the expression. | self.get_logger().error |
| 255 | f"OCR initialization failed: {error}" | Statement / continuation | Contributes f"OCR initialization failed: {error}" to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.processing_loop; effects depend on adjacent lines. | Enclosing construct |
| 256 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 257 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 258 | with self.condition: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 259 | self.running = False | Assignment / annotation | Updates self.running from False. | Evaluated in OCRNode.processing_loop; state changes may affect later calls. | self.running |
| 260 | self.condition.notify_all() | Function or method call | Applies self.condition.notify_all to the configured arguments. | Runs when OCRNode.processing_loop reaches the expression. | self.condition.notify_all |
| 261 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 262 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 263 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 264 | next_processing_time = 0.0 | Assignment / annotation | Updates next_processing_time from 0.0. | Evaluated in OCRNode.processing_loop; state changes may affect later calls. | next_processing_time |
| 265 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 266 | while True: | Conditional loop | Repeats while True is true. | Runs until the guard changes or control exits. | Loop body |
| 267 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 268 | # Wait until a frame is available and | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 269 | # the processing interval has elapsed. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 270 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 271 | with self.condition: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 272 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 273 | while self.running: | Conditional loop | Repeats while self.running is true. | Runs until the guard changes or control exits. | Loop body |
| 274 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 275 | if self.latest_frame is None: | Conditional | Checks self.latest_frame is None. | Only the matching branch executes in OCRNode.processing_loop. | Branch body |
| 276 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 277 | self.condition.wait() | Function or method call | Applies self.condition.wait to the configured arguments. | Runs when OCRNode.processing_loop reaches the expression. | self.condition.wait |
| 278 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.processing_loop; effects depend on adjacent lines. | Enclosing construct |
| 279 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 280 | remaining = ( | Assignment / annotation | Updates remaining from next_processing_time - time.monotonic(). | Evaluated in OCRNode.processing_loop; state changes may affect later calls. | remaining |
| 281 | next_processing_time | Statement / continuation | Contributes next_processing_time to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.processing_loop; effects depend on adjacent lines. | Enclosing construct |
| 282 | - time.monotonic() | Function or method call | Applies time.monotonic to the configured arguments. | Runs when OCRNode.processing_loop reaches the expression. | time.monotonic |
| 283 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 284 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 285 | if remaining &gt; 0: | Conditional | Checks remaining &gt; 0. | Only the matching branch executes in OCRNode.processing_loop. | Branch body |
| 286 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 287 | self.condition.wait( | Function or method call | Applies self.condition.wait to the configured arguments. | Runs when OCRNode.processing_loop reaches the expression. | self.condition.wait |
| 288 | timeout=remaining | Statement / continuation | Contributes timeout=remaining to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.processing_loop; effects depend on adjacent lines. | Enclosing construct |
| 289 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 290 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 291 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.processing_loop; effects depend on adjacent lines. | Enclosing construct |
| 292 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 293 | break | Statement / continuation | Contributes break to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.processing_loop; effects depend on adjacent lines. | Enclosing construct |
| 294 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 295 | if not self.running: | Conditional | Checks not self.running. | Only the matching branch executes in OCRNode.processing_loop. | Branch body |
| 296 | break | Statement / continuation | Contributes break to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.processing_loop; effects depend on adjacent lines. | Enclosing construct |
| 297 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 298 | message = self.latest_frame | Assignment / annotation | Updates message from self.latest_frame. | Evaluated in OCRNode.processing_loop; state changes may affect later calls. | message |
| 299 | self.latest_frame = None | Assignment / annotation | Updates self.latest_frame from None. | Evaluated in OCRNode.processing_loop; state changes may affect later calls. | self.latest_frame |
| 300 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 301 | next_processing_time = ( | Assignment / annotation | Updates next_processing_time from time.monotonic() + self.processing_interval. | Evaluated in OCRNode.processing_loop; state changes may affect later calls. | next_processing_time |
| 302 | time.monotonic() | Function or method call | Applies time.monotonic to the configured arguments. | Runs when OCRNode.processing_loop reaches the expression. | time.monotonic |
| 303 | + self.processing_interval | Statement / continuation | Contributes + self.processing_interval to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.processing_loop; effects depend on adjacent lines. | Enclosing construct |
| 304 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 305 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 306 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.processing_loop; effects depend on adjacent lines. | Enclosing construct |
| 307 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 308 | self.process_frame( | Function or method call | Applies self.process_frame to message, engine. | Runs when OCRNode.processing_loop reaches the expression. | self.process_frame |
| 309 | message, | Statement / continuation | Contributes message, to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.processing_loop; effects depend on adjacent lines. | Enclosing construct |
| 310 | engine, | Statement / continuation | Contributes engine, to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.processing_loop; effects depend on adjacent lines. | Enclosing construct |
| 311 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 312 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 313 | except Exception as error: | Statement / continuation | Contributes except Exception as error: to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.processing_loop; effects depend on adjacent lines. | Enclosing construct |
| 314 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 315 | self.failed_frames += 1 | Assignment / annotation | Updates self.failed_frames from 1. | Evaluated in OCRNode.processing_loop; state changes may affect later calls. | self.failed_frames |
| 316 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 317 | if rclpy.ok(): | Conditional | Checks rclpy.ok(). | Only the matching branch executes in OCRNode.processing_loop. | Branch body |
| 318 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 319 | self.get_logger().error( | Function or method call | Applies self.get_logger().error to f'OCR processing failed: {error}'. | Runs when OCRNode.processing_loop reaches the expression. | self.get_logger().error |
| 320 | f"OCR processing failed: {error}" | Statement / continuation | Contributes f"OCR processing failed: {error}" to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.processing_loop; effects depend on adjacent lines. | Enclosing construct |
| 321 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 322 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 323 | def process_frame(self, message, engine): | Function definition | Binds process_frame with arguments self, message, engine . | Defines the callable during module or class initialization; body runs on invocation. | process_frame |
| 324 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 325 | start_time = time.perf_counter() | Assignment / annotation | Updates start_time from time.perf_counter(). | Evaluated in OCRNode.process_frame; state changes may affect later calls. | start_time |
| 326 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 327 | # 01. Calculate camera timestamp and frame age. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 328 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 329 | stamp_ns = ( | Assignment / annotation | Updates stamp_ns from message.header.stamp.sec * 1000000000 + message.header.stamp.nanosec. | Evaluated in OCRNode.process_frame; state changes may affect later calls. | stamp_ns |
| 330 | message.header.stamp.sec * 1000000000 | Statement / continuation | Contributes message.header.stamp.sec * 1000000000 to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 331 | + message.header.stamp.nanosec | Statement / continuation | Contributes + message.header.stamp.nanosec to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 332 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 333 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 334 | # Validate the source timestamp before inference. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 335 | if ( | Conditional | Checks stamp_ns &lt;= 0 or not 0 &lt;= message.header.stamp.nanosec &lt; 1000000000. | Only the matching branch executes in OCRNode.process_frame. | Branch body |
| 336 | stamp_ns &lt;= 0 | Statement / continuation | Contributes stamp_ns &lt;= 0 to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 337 | or not 0 &lt;= message.header.stamp.nanosec &lt; 1000000000 | Statement / continuation | Contributes or not 0 &lt;= message.header.stamp.nanosec &lt; 1000000000 to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 338 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 339 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 340 | self.invalid_timestamps += 1 | Assignment / annotation | Updates self.invalid_timestamps from 1. | Evaluated in OCRNode.process_frame; state changes may affect later calls. | self.invalid_timestamps |
| 341 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 342 | self.get_logger().warning( | Function or method call | Applies self.get_logger().warning to 'OCR rejected invalid camera timestamp'. | Runs when OCRNode.process_frame reaches the expression. | self.get_logger().warning |
| 343 | "OCR rejected invalid camera timestamp" | Statement / continuation | Contributes "OCR rejected invalid camera timestamp" to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 344 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 345 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 346 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 347 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 348 | age = ( | Assignment / annotation | Updates age from (self.get_clock().now().nanoseconds - stamp_ns) / 1000000000.0. | Evaluated in OCRNode.process_frame; state changes may affect later calls. | age |
| 349 | self.get_clock().now().nanoseconds | Function or method call | Applies self.get_clock().now to the configured arguments. | Runs when OCRNode.process_frame reaches the expression. | self.get_clock().now |
| 350 | - stamp_ns | Statement / continuation | Contributes - stamp_ns to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 351 | ) / 1e9 | Statement / continuation | Contributes ) / 1e9 to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 352 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 353 | # Allow small future-clock differences up to 50 ms. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 354 | if age &lt; -0.050: | Conditional | Checks age &lt; -0.05. | Only the matching branch executes in OCRNode.process_frame. | Branch body |
| 355 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 356 | self.invalid_timestamps += 1 | Assignment / annotation | Updates self.invalid_timestamps from 1. | Evaluated in OCRNode.process_frame; state changes may affect later calls. | self.invalid_timestamps |
| 357 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 358 | self.get_logger().warning( | Function or method call | Applies self.get_logger().warning to f'OCR rejected future timestamp: {age:.6f}s'. | Runs when OCRNode.process_frame reaches the expression. | self.get_logger().warning |
| 359 | f"OCR rejected future timestamp: {age:.6f}s" | Statement / continuation | Contributes f"OCR rejected future timestamp: {age:.6f}s" to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 360 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 361 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 362 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 363 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 364 | frame_age = max(0.0, age) | Assignment / annotation | Updates frame_age from max(0.0, age). | Evaluated in OCRNode.process_frame; state changes may affect later calls. | frame_age |
| 365 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 366 | # 02. Convert ROS image to OpenCV. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 367 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 368 | image = self.bridge.imgmsg_to_cv2( | Assignment / annotation | Updates image from self.bridge.imgmsg_to_cv2(message, desired_encoding='bgr8'). | Evaluated in OCRNode.process_frame; state changes may affect later calls. | image |
| 369 | message, | Statement / continuation | Contributes message, to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 370 | desired_encoding="bgr8", | Statement / continuation | Contributes desired_encoding="bgr8", to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 371 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 372 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 373 | # 03. Detect identical consecutive images. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 374 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 375 | frame_hash = None | Assignment / annotation | Updates frame_hash from None. | Evaluated in OCRNode.process_frame; state changes may affect later calls. | frame_hash |
| 376 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 377 | if self.skip_duplicates: | Conditional | Checks self.skip_duplicates. | Only the matching branch executes in OCRNode.process_frame. | Branch body |
| 378 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 379 | frame_hash = hashlib.blake2b( | Assignment / annotation | Updates frame_hash from hashlib.blake2b(image.tobytes(), digest_size=16).digest(). | Evaluated in OCRNode.process_frame; state changes may affect later calls. | frame_hash |
| 380 | image.tobytes(), | Function or method call | Applies image.tobytes to the configured arguments. | Runs when OCRNode.process_frame reaches the expression. | image.tobytes |
| 381 | digest_size=16, | Statement / continuation | Contributes digest_size=16, to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 382 | ).digest() | Statement / continuation | Contributes ).digest() to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 383 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 384 | if frame_hash == self.last_frame_hash: | Conditional | Checks frame_hash == self.last_frame_hash. | Only the matching branch executes in OCRNode.process_frame. | Branch body |
| 385 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 386 | self.skipped_duplicates += 1 | Assignment / annotation | Updates self.skipped_duplicates from 1. | Evaluated in OCRNode.process_frame; state changes may affect later calls. | self.skipped_duplicates |
| 387 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 388 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 389 | # 04. Resize image for OCR inference. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 390 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 391 | resized = cv2.resize( | Assignment / annotation | Updates resized from cv2.resize(image, (self.width, self.height), interpolation=cv2.INTER_AREA). | Evaluated in OCRNode.process_frame; state changes may affect later calls. | resized |
| 392 | image, | Statement / continuation | Contributes image, to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 393 | (self.width, self.height), | Statement / continuation | Contributes (self.width, self.height), to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 394 | interpolation=cv2.INTER_AREA, | Statement / continuation | Contributes interpolation=cv2.INTER_AREA, to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 395 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 396 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 397 | # 05. Execute the existing OCR engine. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 398 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 399 | result, _ = engine.recognize(resized) | Assignment / annotation | Updates (result, _) from engine.recognize(resized). | Evaluated in OCRNode.process_frame; state changes may affect later calls. | (result, _) |
| 400 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 401 | elapsed = time.perf_counter() - start_time | Assignment / annotation | Updates elapsed from time.perf_counter() - start_time. | Evaluated in OCRNode.process_frame; state changes may affect later calls. | elapsed |
| 402 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 403 | result_latency = ( | Assignment / annotation | Updates result_latency from (self.get_clock().now().nanoseconds - stamp_ns) / 1000000000.0. | Evaluated in OCRNode.process_frame; state changes may affect later calls. | result_latency |
| 404 | self.get_clock().now().nanoseconds | Function or method call | Applies self.get_clock().now to the configured arguments. | Runs when OCRNode.process_frame reaches the expression. | self.get_clock().now |
| 405 | - stamp_ns | Statement / continuation | Contributes - stamp_ns to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 406 | ) / 1e9 | Statement / continuation | Contributes ) / 1e9 to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 407 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 408 | if result_latency &lt; 0: | Conditional | Checks result_latency &lt; 0. | Only the matching branch executes in OCRNode.process_frame. | Branch body |
| 409 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 410 | self.invalid_timestamps += 1 | Assignment / annotation | Updates self.invalid_timestamps from 1. | Evaluated in OCRNode.process_frame; state changes may affect later calls. | self.invalid_timestamps |
| 411 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 412 | self.get_logger().warning( | Function or method call | Applies self.get_logger().warning to f'OCR rejected negative result latency: {result_latency:.6f}s'. | Runs when OCRNode.process_frame reaches the expression. | self.get_logger().warning |
| 413 | "OCR rejected negative result latency: " | Statement / continuation | Contributes "OCR rejected negative result latency: " to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 414 | f"{result_latency:.6f}s" | Statement / continuation | Contributes f"{result_latency:.6f}s" to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 415 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 416 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 417 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 418 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 419 | # 06. Generate structured recognition results. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 420 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 421 | payload = { | Assignment / annotation | Updates payload from {'frame_id': message.header.frame_id, 'stamp': {'sec': message.header.stamp.sec, 'nanosec': message.header.stamp.nanosec}, 'camera_width': message.width, 'came…. | Evaluated in OCRNode.process_frame; state changes may affect later calls. | payload |
| 422 | "frame_id": message.header.frame_id, | Statement / continuation | Contributes "frame_id": message.header.frame_id, to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 423 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 424 | "stamp": { | Statement / continuation | Contributes "stamp": { to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 425 | "sec": message.header.stamp.sec, | Statement / continuation | Contributes "sec": message.header.stamp.sec, to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 426 | "nanosec": message.header.stamp.nanosec, | Statement / continuation | Contributes "nanosec": message.header.stamp.nanosec, to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 427 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 428 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 429 | "camera_width": message.width, | Statement / continuation | Contributes "camera_width": message.width, to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 430 | "camera_height": message.height, | Statement / continuation | Contributes "camera_height": message.height, to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 431 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 432 | "ocr_width": self.width, | Statement / continuation | Contributes "ocr_width": self.width, to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 433 | "ocr_height": self.height, | Statement / continuation | Contributes "ocr_height": self.height, to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 434 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 435 | "polygon_coordinate_space": "ocr_image", | Statement / continuation | Contributes "polygon_coordinate_space": "ocr_image", to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 436 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 437 | "frame_age_seconds": frame_age, | Statement / continuation | Contributes "frame_age_seconds": frame_age, to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 438 | "inference_seconds": result["inference_seconds"], | Statement / continuation | Contributes "inference_seconds": result["inference_seconds"], to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 439 | "processing_seconds": elapsed, | Statement / continuation | Contributes "processing_seconds": elapsed, to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 440 | "result_latency_seconds": result_latency, | Statement / continuation | Contributes "result_latency_seconds": result_latency, to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 441 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 442 | "text_count": result["text_count"], | Statement / continuation | Contributes "text_count": result["text_count"], to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 443 | "detections": result["detections"], | Statement / continuation | Contributes "detections": result["detections"], to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 444 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 445 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 446 | # 07. Convert results to JSON. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 447 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 448 | output = String() | Assignment / annotation | Updates output from String(). | Evaluated in OCRNode.process_frame; state changes may affect later calls. | output |
| 449 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 450 | output.data = json.dumps( | Assignment / annotation | Updates output.data from json.dumps(payload, ensure_ascii=False, allow_nan=False). | Evaluated in OCRNode.process_frame; state changes may affect later calls. | output.data |
| 451 | payload, | Statement / continuation | Contributes payload, to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 452 | ensure_ascii=False, | Statement / continuation | Contributes ensure_ascii=False, to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 453 | allow_nan=False, | Statement / continuation | Contributes allow_nan=False, to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 454 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 455 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 456 | # 08. Publish recognition results. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 457 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 458 | if not rclpy.ok(): | Conditional | Checks not rclpy.ok(). | Only the matching branch executes in OCRNode.process_frame. | Branch body |
| 459 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 460 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 461 | self.result_publisher.publish(output) | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | output. Runs in OCRNode.process_frame. | self.result_publisher.publish |
| 462 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 463 | if self.annotated_publisher is not None: | Conditional | Checks self.annotated_publisher is not None. | Only the matching branch executes in OCRNode.process_frame. | Branch body |
| 464 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 465 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 466 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 467 | annotated = self.visualizer.annotate( | Assignment / annotation | Updates annotated from self.visualizer.annotate(image, result). | Evaluated in OCRNode.process_frame; state changes may affect later calls. | annotated |
| 468 | image, | Statement / continuation | Contributes image, to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 469 | result, | Statement / continuation | Contributes result, to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 470 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 471 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 472 | annotated_message = self.bridge.cv2_to_imgmsg( | Assignment / annotation | Updates annotated_message from self.bridge.cv2_to_imgmsg(annotated, encoding='bgr8'). | Evaluated in OCRNode.process_frame; state changes may affect later calls. | annotated_message |
| 473 | annotated, | Statement / continuation | Contributes annotated, to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 474 | encoding="bgr8", | Statement / continuation | Contributes encoding="bgr8", to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 475 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 476 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 477 | annotated_message.header = message.header | Assignment / annotation | Updates annotated_message.header from message.header. | Evaluated in OCRNode.process_frame; state changes may affect later calls. | annotated_message.header |
| 478 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 479 | if rclpy.ok(): | Conditional | Checks rclpy.ok(). | Only the matching branch executes in OCRNode.process_frame. | Branch body |
| 480 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 481 | self.annotated_publisher.publish( | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | annotated_message. Runs in OCRNode.process_frame. | self.annotated_publisher.publish |
| 482 | annotated_message | Statement / continuation | Contributes annotated_message to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 483 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 484 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 485 | except Exception as error: | Statement / continuation | Contributes except Exception as error: to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 486 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 487 | if rclpy.ok(): | Conditional | Checks rclpy.ok(). | Only the matching branch executes in OCRNode.process_frame. | Branch body |
| 488 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 489 | self.get_logger().error( | Function or method call | Applies self.get_logger().error to f'Image annotation failed: {error}'. | Runs when OCRNode.process_frame reaches the expression. | self.get_logger().error |
| 490 | f"Image annotation failed: {error}" | Statement / continuation | Contributes f"Image annotation failed: {error}" to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 491 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 492 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 493 | # 09. Update successful processing statistics. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 494 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 495 | self.last_frame_hash = frame_hash | Assignment / annotation | Updates self.last_frame_hash from frame_hash. | Evaluated in OCRNode.process_frame; state changes may affect later calls. | self.last_frame_hash |
| 496 | self.processed_frames += 1 | Assignment / annotation | Updates self.processed_frames from 1. | Evaluated in OCRNode.process_frame; state changes may affect later calls. | self.processed_frames |
| 497 | self.total_processing_time += elapsed | Assignment / annotation | Updates self.total_processing_time from elapsed. | Evaluated in OCRNode.process_frame; state changes may affect later calls. | self.total_processing_time |
| 498 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 499 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to f'Processed: {self.processed_frames} \| Texts: {result['text_count']} \| Time: {elapsed:.3f}s'. | Runs when OCRNode.process_frame reaches the expression. | self.get_logger().info |
| 500 | f"Processed: {self.processed_frames} \| " | Statement / continuation | Contributes f"Processed: {self.processed_frames} \| " to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 501 | f"Texts: {result['text_count']} \| " | Statement / continuation | Contributes f"Texts: {result['text_count']} \| " to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 502 | f"Time: {elapsed:.3f}s" | Statement / continuation | Contributes f"Time: {elapsed:.3f}s" to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 503 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 504 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 505 | for item in result["detections"]: | Iteration | Binds item for members of result['detections']. | Repeats the enclosed operations in OCRNode.process_frame. | Loop body |
| 506 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 507 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to f' {item['text']} \| {item['confidence']:.4f}'. | Runs when OCRNode.process_frame reaches the expression. | self.get_logger().info |
| 508 | f"  {item['text']} \| " | Statement / continuation | Contributes f" {item['text']} \| " to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 509 | f"{item['confidence']:.4f}" | Statement / continuation | Contributes f"{item['confidence']:.4f}" to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 510 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 511 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 512 | def stop(self): | Function definition | Binds stop with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | stop |
| 513 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 514 | # Stop accepting new frames and wake worker. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 515 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 516 | with self.condition: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 517 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 518 | self.running = False | Assignment / annotation | Updates self.running from False. | Evaluated in OCRNode.stop; state changes may affect later calls. | self.running |
| 519 | self.latest_frame = None | Assignment / annotation | Updates self.latest_frame from None. | Evaluated in OCRNode.stop; state changes may affect later calls. | self.latest_frame |
| 520 | self.condition.notify_all() | Function or method call | Applies self.condition.notify_all to the configured arguments. | Runs when OCRNode.stop reaches the expression. | self.condition.notify_all |
| 521 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 522 | # Wait for the current inference to finish. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 523 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 524 | self.worker.join() | Function or method call | Applies self.worker.join to the configured arguments. | Runs when OCRNode.stop reaches the expression. | self.worker.join |
| 525 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 526 | # Print final statistics. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 527 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 528 | print() | Function or method call | Applies print to the configured arguments. | Runs when OCRNode.stop reaches the expression. | print |
| 529 | print("===== PRODUCTION OCR SUMMARY =====") | Function or method call | Applies print to '===== PRODUCTION OCR SUMMARY ====='. | Runs when OCRNode.stop reaches the expression. | print |
| 530 | print("Received frames:", self.received_frames) | Function or method call | Applies print to 'Received frames:', self.received_frames. | Runs when OCRNode.stop reaches the expression. | print |
| 531 | print("Replaced frames:", self.replaced_frames) | Function or method call | Applies print to 'Replaced frames:', self.replaced_frames. | Runs when OCRNode.stop reaches the expression. | print |
| 532 | print("Processed frames:", self.processed_frames) | Function or method call | Applies print to 'Processed frames:', self.processed_frames. | Runs when OCRNode.stop reaches the expression. | print |
| 533 | print("Skipped duplicates:", self.skipped_duplicates) | Function or method call | Applies print to 'Skipped duplicates:', self.skipped_duplicates. | Runs when OCRNode.stop reaches the expression. | print |
| 534 | print("Failed frames:", self.failed_frames) | Function or method call | Applies print to 'Failed frames:', self.failed_frames. | Runs when OCRNode.stop reaches the expression. | print |
| 535 | print("Invalid timestamps:", self.invalid_timestamps) | Function or method call | Applies print to 'Invalid timestamps:', self.invalid_timestamps. | Runs when OCRNode.stop reaches the expression. | print |
| 536 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 537 | if self.processed_frames &gt; 0: | Conditional | Checks self.processed_frames &gt; 0. | Only the matching branch executes in OCRNode.stop. | Branch body |
| 538 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 539 | average = ( | Assignment / annotation | Updates average from self.total_processing_time / self.processed_frames. | Evaluated in OCRNode.stop; state changes may affect later calls. | average |
| 540 | self.total_processing_time | Statement / continuation | Contributes self.total_processing_time to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.stop; effects depend on adjacent lines. | Enclosing construct |
| 541 | / self.processed_frames | Statement / continuation | Contributes / self.processed_frames to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.stop; effects depend on adjacent lines. | Enclosing construct |
| 542 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 543 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 544 | print( | Function or method call | Applies print to 'Average processing:', round(average, 3), 'seconds'. | Runs when OCRNode.stop reaches the expression. | print |
| 545 | "Average processing:", | Statement / continuation | Contributes "Average processing:", to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.stop; effects depend on adjacent lines. | Enclosing construct |
| 546 | round(average, 3), | Function or method call | Applies round to average, 3. | Runs when OCRNode.stop reaches the expression. | round |
| 547 | "seconds", | Statement / continuation | Contributes "seconds", to the surrounding expression, declaration or configuration. | Interpreted in OCRNode.stop; effects depend on adjacent lines. | Enclosing construct |
| 548 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 549 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 550 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 551 | def main(args=None): | Function definition | Binds main with arguments args=None . | Defines the callable during module or class initialization; body runs on invocation. | main |
| 552 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 553 | rclpy.init(args=args) | Function or method call | Applies rclpy.init to the configured arguments. | Runs when main reaches the expression. | rclpy.init |
| 554 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 555 | node = None | Assignment / annotation | Updates node from None. | Evaluated in main; state changes may affect later calls. | node |
| 556 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 557 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 558 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 559 | node = OCRNode() | Assignment / annotation | Updates node from OCRNode(). | Evaluated in main; state changes may affect later calls. | node |
| 560 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 561 | rclpy.spin(node) | API call | Invokes rclpy.spin with the resolved arguments. | node. Runs in main. | rclpy.spin |
| 562 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 563 | except KeyboardInterrupt: | Statement / continuation | Contributes except KeyboardInterrupt: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 564 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 565 | pass | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 566 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 567 | except rclpy.executors.ExternalShutdownException: | Statement / continuation | Contributes except rclpy.executors.ExternalShutdownException: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 568 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 569 | pass | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 570 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 571 | finally: | Statement / continuation | Contributes finally: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 572 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 573 | if node is not None: | Conditional | Checks node is not None. | Only the matching branch executes in main. | Branch body |
| 574 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 575 | print( | Function or method call | Applies print to '[SHUTDOWN] Calling node.stop()'. | Runs when main reaches the expression. | print |
| 576 | "[SHUTDOWN] Calling node.stop()", | Statement / continuation | Contributes "[SHUTDOWN] Calling node.stop()", to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 577 | flush=True, | Statement / continuation | Contributes flush=True, to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 578 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 579 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 580 | node.stop() | Function or method call | Applies node.stop to the configured arguments. | Runs when main reaches the expression. | node.stop |
| 581 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 582 | print( | Function or method call | Applies print to '[SHUTDOWN] node.stop() completed'. | Runs when main reaches the expression. | print |
| 583 | "[SHUTDOWN] node.stop() completed", | Statement / continuation | Contributes "[SHUTDOWN] node.stop() completed", to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 584 | flush=True, | Statement / continuation | Contributes flush=True, to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 585 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 586 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 587 | print( | Function or method call | Applies print to '[SHUTDOWN] Destroying OCR node'. | Runs when main reaches the expression. | print |
| 588 | "[SHUTDOWN] Destroying OCR node", | Statement / continuation | Contributes "[SHUTDOWN] Destroying OCR node", to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 589 | flush=True, | Statement / continuation | Contributes flush=True, to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 590 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 591 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 592 | node.destroy_node() | Function or method call | Applies node.destroy_node to the configured arguments. | Runs when main reaches the expression. | node.destroy_node |
| 593 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 594 | print( | Function or method call | Applies print to '[SHUTDOWN] OCR node destroyed'. | Runs when main reaches the expression. | print |
| 595 | "[SHUTDOWN] OCR node destroyed", | Statement / continuation | Contributes "[SHUTDOWN] OCR node destroyed", to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 596 | flush=True, | Statement / continuation | Contributes flush=True, to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 597 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 598 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 599 | if rclpy.ok(): | Conditional | Checks rclpy.ok(). | Only the matching branch executes in main. | Branch body |
| 600 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 601 | print( | Function or method call | Applies print to '[SHUTDOWN] Shutting down ROS context'. | Runs when main reaches the expression. | print |
| 602 | "[SHUTDOWN] Shutting down ROS context", | Statement / continuation | Contributes "[SHUTDOWN] Shutting down ROS context", to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 603 | flush=True, | Statement / continuation | Contributes flush=True, to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 604 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 605 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 606 | rclpy.shutdown() | Function or method call | Applies rclpy.shutdown to the configured arguments. | Runs when main reaches the expression. | rclpy.shutdown |
| 607 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 608 | if not rclpy.ok(): | Conditional | Checks not rclpy.ok(). | Only the matching branch executes in main. | Branch body |
| 609 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 610 | print( | Function or method call | Applies print to '[SHUTDOWN] ROS context inactive'. | Runs when main reaches the expression. | print |
| 611 | "[SHUTDOWN] ROS context inactive", | Statement / continuation | Contributes "[SHUTDOWN] ROS context inactive", to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 612 | flush=True, | Statement / continuation | Contributes flush=True, to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 613 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 614 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 615 | print( | Function or method call | Applies print to '[SHUTDOWN] main() completed'. | Runs when main reaches the expression. | print |
| 616 | "[SHUTDOWN] main() completed", | Statement / continuation | Contributes "[SHUTDOWN] main() completed", to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 617 | flush=True, | Statement / continuation | Contributes flush=True, to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 618 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 619 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 620 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 621 | if __name__ == "__main__": | Conditional | Checks __name__ == '__main__'. | Only the matching branch executes in module / file scope. | Branch body |
| 622 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 623 | main() | Function or method call | Applies main to the configured arguments. | Runs when module / file scope reaches the expression. | main |

<a id="f-92b0e8aa5a633a"></a>

#### 10.61 Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/ocr_visualizer.py

- Package and format booster_t2_perception · python · mode depends on caller. 264 lines.
- Role ocr visualizer — ROS 2 node, interface, configuration or launch support.
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by [Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/ocr_node.py](#f-ffad0048e134b9).
- Definitions OCRVisualizer L10, __init__ L12, annotate L61.

**Original source with line numbers**

```python
    1  from pathlib import Path
    2  
    3  import cv2
    4  import numpy as np
    5  
    6  from PIL import Image as PILImage
    7  from PIL import ImageDraw, ImageFont
    8  
    9  
   10  class OCRVisualizer:
   11  
   12      def __init__(self, font_path="", font_size=18):
   13  
   14          self.font_size = font_size
   15          self.font = None
   16          self.font_path = None
   17  
   18          # 01. Locate a Unicode-compatible font.
   19  
   20          candidates = []
   21  
   22          if font_path:
   23              candidates.append(Path(font_path))
   24  
   25          candidates.extend([
   26              Path(
   27                  "/usr/share/fonts/opentype/noto/"
   28                  "NotoSansCJK-Regular.ttc"
   29              ),
   30              Path(
   31                  "/usr/share/fonts/opentype/noto/"
   32                  "NotoSansCJKsc-Regular.otf"
   33              ),
   34              Path(
   35                  "/usr/share/fonts/truetype/wqy/"
   36                  "wqy-zenhei.ttc"
   37              ),
   38          ])
   39  
   40          # 02. Load the first available font.
   41  
   42          for candidate in candidates:
   43  
   44              if not candidate.is_file():
   45                  continue
   46  
   47              try:
   48  
   49                  self.font = ImageFont.truetype(
   50                      str(candidate),
   51                      self.font_size,
   52                  )
   53  
   54                  self.font_path = str(candidate)
   55                  break
   56  
   57              except OSError:
   58  
   59                  continue
   60  
   61      def annotate(self, image, result):
   62  
   63          # 03. Preserve the original camera image.
   64  
   65          annotated = image.copy()
   66  
   67          camera_height, camera_width = (
   68              annotated.shape[:2]
   69          )
   70  
   71          ocr_width = result["width"]
   72          ocr_height = result["height"]
   73  
   74          if ocr_width <= 0 or ocr_height <= 0:
   75              raise ValueError("Invalid OCR dimensions")
   76  
   77          scale_x = camera_width / ocr_width
   78          scale_y = camera_height / ocr_height
   79  
   80          labels = []
   81  
   82          # 04. Draw every accepted detection polygon.
   83  
   84          for index, detection in enumerate(
   85              result["detections"],
   86              start=1,
   87          ):
   88  
   89              polygon = np.asarray(
   90                  detection["polygon"],
   91                  dtype=np.float32,
   92              )
   93  
   94              if (
   95                  polygon.ndim != 2
   96                  or polygon.shape[1] != 2
   97                  or len(polygon) < 3
   98              ):
   99                  continue
  100  
  101              if not np.isfinite(polygon).all():
  102                  continue
  103  
  104              polygon[:, 0] *= scale_x
  105              polygon[:, 1] *= scale_y
  106  
  107              polygon = np.rint(
  108                  polygon
  109              ).astype(np.int32)
  110  
  111              polygon[:, 0] = np.clip(
  112                  polygon[:, 0],
  113                  0,
  114                  camera_width - 1,
  115              )
  116  
  117              polygon[:, 1] = np.clip(
  118                  polygon[:, 1],
  119                  0,
  120                  camera_height - 1,
  121              )
  122  
  123              cv2.polylines(
  124                  annotated,
  125                  [polygon],
  126                  isClosed=True,
  127                  color=(0, 255, 0),
  128                  thickness=2,
  129                  lineType=cv2.LINE_AA,
  130              )
  131  
  132              # 05. Prepare the recognition label.
  133  
  134              text = detection["text"]
  135  
  136              confidence = (
  137                  detection["confidence"] * 100.0
  138              )
  139  
  140              label = (
  141                  f"#{index} {text} "
  142                  f"{confidence:.1f}%"
  143              )
  144  
  145              x = int(polygon[:, 0].min())
  146              y = int(polygon[:, 1].min())
  147  
  148              labels.append((x, y, label))
  149  
  150          # 06. Draw recognition labels.
  151  
  152          if self.font is not None:
  153  
  154              rgb = cv2.cvtColor(
  155                  annotated,
  156                  cv2.COLOR_BGR2RGB,
  157              )
  158  
  159              pil_image = PILImage.fromarray(rgb)
  160  
  161              draw = ImageDraw.Draw(pil_image)
  162  
  163              for x, y, label in labels:
  164  
  165                  bounds = draw.textbbox(
  166                      (0, 0),
  167                      label,
  168                      font=self.font,
  169                  )
  170  
  171                  text_width = bounds[2] - bounds[0]
  172                  text_height = bounds[3] - bounds[1]
  173  
  174                  box_width = text_width + 8
  175                  box_height = text_height + 8
  176  
  177                  x = max(
  178                      0,
  179                      min(
  180                          x,
  181                          camera_width - box_width,
  182                      ),
  183                  )
  184  
  185                  y = max(0, y - box_height)
  186  
  187                  draw.rectangle(
  188                      (
  189                          x,
  190                          y,
  191                          x + box_width,
  192                          y + box_height,
  193                      ),
  194                      fill=(0, 110, 40),
  195                  )
  196  
  197                  draw.text(
  198                      (
  199                          x + 4 - bounds[0],
  200                          y + 4 - bounds[1],
  201                      ),
  202                      label,
  203                      font=self.font,
  204                      fill=(255, 255, 255),
  205                  )
  206  
  207              annotated = cv2.cvtColor(
  208                  np.asarray(pil_image),
  209                  cv2.COLOR_RGB2BGR,
  210              )
  211  
  212          else:
  213  
  214              # ASCII fallback when no CJK font exists.
  215  
  216              for x, y, label in labels:
  217  
  218                  ascii_label = (
  219                      label.encode("ascii", "replace")
  220                      .decode("ascii")
  221                  )
  222  
  223                  cv2.putText(
  224                      annotated,
  225                      ascii_label,
  226                      (x, max(18, y - 5)),
  227                      cv2.FONT_HERSHEY_SIMPLEX,
  228                      0.45,
  229                      (0, 255, 0),
  230                      1,
  231                      cv2.LINE_AA,
  232                  )
  233  
  234          # 07. Draw the performance information.
  235  
  236          inference_ms = (
  237              result["inference_seconds"] * 1000.0
  238          )
  239  
  240          summary = (
  241              f"OCR: {result['text_count']} texts | "
  242              f"{inference_ms:.0f} ms"
  243          )
  244  
  245          cv2.rectangle(
  246              annotated,
  247              (0, 0),
  248              (camera_width - 1, 28),
  249              (30, 30, 30),
  250              -1,
  251          )
  252  
  253          cv2.putText(
  254              annotated,
  255              summary,
  256              (8, 20),
  257              cv2.FONT_HERSHEY_SIMPLEX,
  258              0.55,
  259              (255, 255, 255),
  260              1,
  261              cv2.LINE_AA,
  262          )
  263  
  264          return annotated
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | import cv2 | Python import | import cv2 | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 | import numpy as np | Python import | import numpy as np | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | from PIL import Image as PILImage | Python import | from PIL import Image as PILImage | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 | from PIL import ImageDraw, ImageFont | Python import | from PIL import ImageDraw, ImageFont | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | class OCRVisualizer: | Class definition | Binds OCRVisualizer with bases object. | Class body is evaluated when the definition is reached. | OCRVisualizer |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | def __init__(self, font_path="", font_size=18): | Function definition | Binds __init__ with arguments self, font_path='', font_size=18 . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | self.font_size = font_size | Assignment / annotation | Updates self.font_size from font_size. | Evaluated in OCRVisualizer.__init__; state changes may affect later calls. | self.font_size |
| 15 | self.font = None | Assignment / annotation | Updates self.font from None. | Evaluated in OCRVisualizer.__init__; state changes may affect later calls. | self.font |
| 16 | self.font_path = None | Assignment / annotation | Updates self.font_path from None. | Evaluated in OCRVisualizer.__init__; state changes may affect later calls. | self.font_path |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | # 01. Locate a Unicode-compatible font. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | candidates = [] | Assignment / annotation | Updates candidates from []. | Evaluated in OCRVisualizer.__init__; state changes may affect later calls. | candidates |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | if font_path: | Conditional | Checks font_path. | Only the matching branch executes in OCRVisualizer.__init__. | Branch body |
| 23 | candidates.append(Path(font_path)) | Function or method call | Applies candidates.append to Path(font_path). | Runs when OCRVisualizer.__init__ reaches the expression. | candidates.append |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | candidates.extend([ | Function or method call | Applies candidates.extend to [Path('/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'), Path('/usr/share/fonts/opentype/noto/NotoSansCJKsc-Regular.otf'), Path('/usr/sh…. | Runs when OCRVisualizer.__init__ reaches the expression. | candidates.extend |
| 26 | Path( | Function or method call | Applies Path to '/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'. | Runs when OCRVisualizer.__init__ reaches the expression. | Path |
| 27 | "/usr/share/fonts/opentype/noto/" | Statement / continuation | Contributes "/usr/share/fonts/opentype/noto/" to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.__init__; effects depend on adjacent lines. | Enclosing construct |
| 28 | "NotoSansCJK-Regular.ttc" | Statement / continuation | Contributes "NotoSansCJK-Regular.ttc" to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.__init__; effects depend on adjacent lines. | Enclosing construct |
| 29 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 30 | Path( | Function or method call | Applies Path to '/usr/share/fonts/opentype/noto/NotoSansCJKsc-Regular.otf'. | Runs when OCRVisualizer.__init__ reaches the expression. | Path |
| 31 | "/usr/share/fonts/opentype/noto/" | Statement / continuation | Contributes "/usr/share/fonts/opentype/noto/" to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.__init__; effects depend on adjacent lines. | Enclosing construct |
| 32 | "NotoSansCJKsc-Regular.otf" | Statement / continuation | Contributes "NotoSansCJKsc-Regular.otf" to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.__init__; effects depend on adjacent lines. | Enclosing construct |
| 33 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 34 | Path( | Function or method call | Applies Path to '/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc'. | Runs when OCRVisualizer.__init__ reaches the expression. | Path |
| 35 | "/usr/share/fonts/truetype/wqy/" | Statement / continuation | Contributes "/usr/share/fonts/truetype/wqy/" to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.__init__; effects depend on adjacent lines. | Enclosing construct |
| 36 | "wqy-zenhei.ttc" | Statement / continuation | Contributes "wqy-zenhei.ttc" to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.__init__; effects depend on adjacent lines. | Enclosing construct |
| 37 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 38 | ]) | Statement / continuation | Contributes ]) to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.__init__; effects depend on adjacent lines. | Enclosing construct |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | # 02. Load the first available font. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | for candidate in candidates: | Iteration | Binds candidate for members of candidates. | Repeats the enclosed operations in OCRVisualizer.__init__. | Loop body |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | if not candidate.is_file(): | Conditional | Checks not candidate.is_file(). | Only the matching branch executes in OCRVisualizer.__init__. | Branch body |
| 45 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.__init__; effects depend on adjacent lines. | Enclosing construct |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.__init__; effects depend on adjacent lines. | Enclosing construct |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | self.font = ImageFont.truetype( | Assignment / annotation | Updates self.font from ImageFont.truetype(str(candidate), self.font_size). | Evaluated in OCRVisualizer.__init__; state changes may affect later calls. | self.font |
| 50 | str(candidate), | Function or method call | Applies str to candidate. | Runs when OCRVisualizer.__init__ reaches the expression. | str |
| 51 | self.font_size, | Statement / continuation | Contributes self.font_size, to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.__init__; effects depend on adjacent lines. | Enclosing construct |
| 52 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | self.font_path = str(candidate) | Assignment / annotation | Updates self.font_path from str(candidate). | Evaluated in OCRVisualizer.__init__; state changes may affect later calls. | self.font_path |
| 55 | break | Statement / continuation | Contributes break to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.__init__; effects depend on adjacent lines. | Enclosing construct |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | except OSError: | Statement / continuation | Contributes except OSError: to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.__init__; effects depend on adjacent lines. | Enclosing construct |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.__init__; effects depend on adjacent lines. | Enclosing construct |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | def annotate(self, image, result): | Function definition | Binds annotate with arguments self, image, result . | Defines the callable during module or class initialization; body runs on invocation. | annotate |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 | # 03. Preserve the original camera image. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 | annotated = image.copy() | Assignment / annotation | Updates annotated from image.copy(). | Evaluated in OCRVisualizer.annotate; state changes may affect later calls. | annotated |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | camera_height, camera_width = ( | Assignment / annotation | Updates (camera_height, camera_width) from annotated.shape[:2]. | Evaluated in OCRVisualizer.annotate; state changes may affect later calls. | (camera_height, camera_width) |
| 68 | annotated.shape[:2] | Statement / continuation | Contributes annotated.shape[:2] to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.annotate; effects depend on adjacent lines. | Enclosing construct |
| 69 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | ocr_width = result["width"] | Assignment / annotation | Updates ocr_width from result['width']. | Evaluated in OCRVisualizer.annotate; state changes may affect later calls. | ocr_width |
| 72 | ocr_height = result["height"] | Assignment / annotation | Updates ocr_height from result['height']. | Evaluated in OCRVisualizer.annotate; state changes may affect later calls. | ocr_height |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 | if ocr_width &lt;= 0 or ocr_height &lt;= 0: | Conditional | Checks ocr_width &lt;= 0 or ocr_height &lt;= 0. | Only the matching branch executes in OCRVisualizer.annotate. | Branch body |
| 75 | raise ValueError("Invalid OCR dimensions") | Exception | Raises ValueError('Invalid OCR dimensions'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 | scale_x = camera_width / ocr_width | Assignment / annotation | Updates scale_x from camera_width / ocr_width. | Evaluated in OCRVisualizer.annotate; state changes may affect later calls. | scale_x |
| 78 | scale_y = camera_height / ocr_height | Assignment / annotation | Updates scale_y from camera_height / ocr_height. | Evaluated in OCRVisualizer.annotate; state changes may affect later calls. | scale_y |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 | labels = [] | Assignment / annotation | Updates labels from []. | Evaluated in OCRVisualizer.annotate; state changes may affect later calls. | labels |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 | # 04. Draw every accepted detection polygon. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 | for index, detection in enumerate( | Iteration | Binds (index, detection) for members of enumerate(result['detections'], start=1). | Repeats the enclosed operations in OCRVisualizer.annotate. | Loop body |
| 85 | result["detections"], | Statement / continuation | Contributes result["detections"], to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.annotate; effects depend on adjacent lines. | Enclosing construct |
| 86 | start=1, | Statement / continuation | Contributes start=1, to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.annotate; effects depend on adjacent lines. | Enclosing construct |
| 87 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.annotate; effects depend on adjacent lines. | Enclosing construct |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 | polygon = np.asarray( | Assignment / annotation | Updates polygon from np.asarray(detection['polygon'], dtype=np.float32). | Evaluated in OCRVisualizer.annotate; state changes may affect later calls. | polygon |
| 90 | detection["polygon"], | Statement / continuation | Contributes detection["polygon"], to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.annotate; effects depend on adjacent lines. | Enclosing construct |
| 91 | dtype=np.float32, | Statement / continuation | Contributes dtype=np.float32, to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.annotate; effects depend on adjacent lines. | Enclosing construct |
| 92 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 93 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 94 | if ( | Conditional | Checks polygon.ndim != 2 or polygon.shape[1] != 2 or len(polygon) &lt; 3. | Only the matching branch executes in OCRVisualizer.annotate. | Branch body |
| 95 | polygon.ndim != 2 | Statement / continuation | Contributes polygon.ndim != 2 to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.annotate; effects depend on adjacent lines. | Enclosing construct |
| 96 | or polygon.shape[1] != 2 | Statement / continuation | Contributes or polygon.shape[1] != 2 to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.annotate; effects depend on adjacent lines. | Enclosing construct |
| 97 | or len(polygon) &lt; 3 | Function or method call | Applies len to polygon. | Runs when OCRVisualizer.annotate reaches the expression. | len |
| 98 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.annotate; effects depend on adjacent lines. | Enclosing construct |
| 99 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.annotate; effects depend on adjacent lines. | Enclosing construct |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 | if not np.isfinite(polygon).all(): | Conditional | Checks not np.isfinite(polygon).all(). | Only the matching branch executes in OCRVisualizer.annotate. | Branch body |
| 102 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.annotate; effects depend on adjacent lines. | Enclosing construct |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 | polygon[:, 0] *= scale_x | Assignment / annotation | Updates polygon[:, 0] from scale_x. | Evaluated in OCRVisualizer.annotate; state changes may affect later calls. | polygon[:, 0] |
| 105 | polygon[:, 1] *= scale_y | Assignment / annotation | Updates polygon[:, 1] from scale_y. | Evaluated in OCRVisualizer.annotate; state changes may affect later calls. | polygon[:, 1] |
| 106 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 107 | polygon = np.rint( | Assignment / annotation | Updates polygon from np.rint(polygon).astype(np.int32). | Evaluated in OCRVisualizer.annotate; state changes may affect later calls. | polygon |
| 108 | polygon | Statement / continuation | Contributes polygon to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.annotate; effects depend on adjacent lines. | Enclosing construct |
| 109 | ).astype(np.int32) | Statement / continuation | Contributes ).astype(np.int32) to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.annotate; effects depend on adjacent lines. | Enclosing construct |
| 110 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 111 | polygon[:, 0] = np.clip( | Assignment / annotation | Updates polygon[:, 0] from np.clip(polygon[:, 0], 0, camera_width - 1). | Evaluated in OCRVisualizer.annotate; state changes may affect later calls. | polygon[:, 0] |
| 112 | polygon[:, 0], | Statement / continuation | Contributes polygon[:, 0], to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.annotate; effects depend on adjacent lines. | Enclosing construct |
| 113 | 0, | Statement / continuation | Contributes 0, to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.annotate; effects depend on adjacent lines. | Enclosing construct |
| 114 | camera_width - 1, | Statement / continuation | Contributes camera_width - 1, to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.annotate; effects depend on adjacent lines. | Enclosing construct |
| 115 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 116 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 117 | polygon[:, 1] = np.clip( | Assignment / annotation | Updates polygon[:, 1] from np.clip(polygon[:, 1], 0, camera_height - 1). | Evaluated in OCRVisualizer.annotate; state changes may affect later calls. | polygon[:, 1] |
| 118 | polygon[:, 1], | Statement / continuation | Contributes polygon[:, 1], to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.annotate; effects depend on adjacent lines. | Enclosing construct |
| 119 | 0, | Statement / continuation | Contributes 0, to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.annotate; effects depend on adjacent lines. | Enclosing construct |
| 120 | camera_height - 1, | Statement / continuation | Contributes camera_height - 1, to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.annotate; effects depend on adjacent lines. | Enclosing construct |
| 121 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 122 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 123 | cv2.polylines( | Function or method call | Applies cv2.polylines to annotated, [polygon]. | Runs when OCRVisualizer.annotate reaches the expression. | cv2.polylines |
| 124 | annotated, | Statement / continuation | Contributes annotated, to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.annotate; effects depend on adjacent lines. | Enclosing construct |
| 125 | [polygon], | Statement / continuation | Contributes [polygon], to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.annotate; effects depend on adjacent lines. | Enclosing construct |
| 126 | isClosed=True, | Statement / continuation | Contributes isClosed=True, to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.annotate; effects depend on adjacent lines. | Enclosing construct |
| 127 | color=(0, 255, 0), | Statement / continuation | Contributes color=(0, 255, 0), to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.annotate; effects depend on adjacent lines. | Enclosing construct |
| 128 | thickness=2, | Statement / continuation | Contributes thickness=2, to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.annotate; effects depend on adjacent lines. | Enclosing construct |
| 129 | lineType=cv2.LINE_AA, | Statement / continuation | Contributes lineType=cv2.LINE_AA, to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.annotate; effects depend on adjacent lines. | Enclosing construct |
| 130 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 131 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 132 | # 05. Prepare the recognition label. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 133 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 134 | text = detection["text"] | Assignment / annotation | Updates text from detection['text']. | Evaluated in OCRVisualizer.annotate; state changes may affect later calls. | text |
| 135 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 136 | confidence = ( | Assignment / annotation | Updates confidence from detection['confidence'] * 100.0. | Evaluated in OCRVisualizer.annotate; state changes may affect later calls. | confidence |
| 137 | detection["confidence"] * 100.0 | Statement / continuation | Contributes detection["confidence"] * 100.0 to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.annotate; effects depend on adjacent lines. | Enclosing construct |
| 138 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 139 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 140 | label = ( | Assignment / annotation | Updates label from f'#{index} {text} {confidence:.1f}%'. | Evaluated in OCRVisualizer.annotate; state changes may affect later calls. | label |
| 141 | f"#{index} {text} " | Statement / continuation | Contributes f"#{index} {text} " to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.annotate; effects depend on adjacent lines. | Enclosing construct |
| 142 | f"{confidence:.1f}%" | Statement / continuation | Contributes f"{confidence:.1f}%" to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.annotate; effects depend on adjacent lines. | Enclosing construct |
| 143 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 144 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 145 | x = int(polygon[:, 0].min()) | Assignment / annotation | Updates x from int(polygon[:, 0].min()). | Evaluated in OCRVisualizer.annotate; state changes may affect later calls. | x |
| 146 | y = int(polygon[:, 1].min()) | Assignment / annotation | Updates y from int(polygon[:, 1].min()). | Evaluated in OCRVisualizer.annotate; state changes may affect later calls. | y |
| 147 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 148 | labels.append((x, y, label)) | Function or method call | Applies labels.append to (x, y, label). | Runs when OCRVisualizer.annotate reaches the expression. | labels.append |
| 149 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 150 | # 06. Draw recognition labels. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 151 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 152 | if self.font is not None: | Conditional | Checks self.font is not None. | Only the matching branch executes in OCRVisualizer.annotate. | Branch body |
| 153 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 154 | rgb = cv2.cvtColor( | Assignment / annotation | Updates rgb from cv2.cvtColor(annotated, cv2.COLOR_BGR2RGB). | Evaluated in OCRVisualizer.annotate; state changes may affect later calls. | rgb |
| 155 | annotated, | Statement / continuation | Contributes annotated, to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.annotate; effects depend on adjacent lines. | Enclosing construct |
| 156 | cv2.COLOR_BGR2RGB, | Statement / continuation | Contributes cv2.COLOR_BGR2RGB, to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.annotate; effects depend on adjacent lines. | Enclosing construct |
| 157 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 158 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 159 | pil_image = PILImage.fromarray(rgb) | Assignment / annotation | Updates pil_image from PILImage.fromarray(rgb). | Evaluated in OCRVisualizer.annotate; state changes may affect later calls. | pil_image |
| 160 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 161 | draw = ImageDraw.Draw(pil_image) | Assignment / annotation | Updates draw from ImageDraw.Draw(pil_image). | Evaluated in OCRVisualizer.annotate; state changes may affect later calls. | draw |
| 162 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 163 | for x, y, label in labels: | Iteration | Binds (x, y, label) for members of labels. | Repeats the enclosed operations in OCRVisualizer.annotate. | Loop body |
| 164 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 165 | bounds = draw.textbbox( | Assignment / annotation | Updates bounds from draw.textbbox((0, 0), label, font=self.font). | Evaluated in OCRVisualizer.annotate; state changes may affect later calls. | bounds |
| 166 | (0, 0), | Statement / continuation | Contributes (0, 0), to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.annotate; effects depend on adjacent lines. | Enclosing construct |
| 167 | label, | Statement / continuation | Contributes label, to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.annotate; effects depend on adjacent lines. | Enclosing construct |
| 168 | font=self.font, | Statement / continuation | Contributes font=self.font, to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.annotate; effects depend on adjacent lines. | Enclosing construct |
| 169 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 170 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 171 | text_width = bounds[2] - bounds[0] | Assignment / annotation | Updates text_width from bounds[2] - bounds[0]. | Evaluated in OCRVisualizer.annotate; state changes may affect later calls. | text_width |
| 172 | text_height = bounds[3] - bounds[1] | Assignment / annotation | Updates text_height from bounds[3] - bounds[1]. | Evaluated in OCRVisualizer.annotate; state changes may affect later calls. | text_height |
| 173 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 174 | box_width = text_width + 8 | Assignment / annotation | Updates box_width from text_width + 8. | Evaluated in OCRVisualizer.annotate; state changes may affect later calls. | box_width |
| 175 | box_height = text_height + 8 | Assignment / annotation | Updates box_height from text_height + 8. | Evaluated in OCRVisualizer.annotate; state changes may affect later calls. | box_height |
| 176 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 177 | x = max( | Assignment / annotation | Updates x from max(0, min(x, camera_width - box_width)). | Evaluated in OCRVisualizer.annotate; state changes may affect later calls. | x |
| 178 | 0, | Statement / continuation | Contributes 0, to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.annotate; effects depend on adjacent lines. | Enclosing construct |
| 179 | min( | Function or method call | Applies min to x, camera_width - box_width. | Runs when OCRVisualizer.annotate reaches the expression. | min |
| 180 | x, | Statement / continuation | Contributes x, to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.annotate; effects depend on adjacent lines. | Enclosing construct |
| 181 | camera_width - box_width, | Statement / continuation | Contributes camera_width - box_width, to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.annotate; effects depend on adjacent lines. | Enclosing construct |
| 182 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 183 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 184 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 185 | y = max(0, y - box_height) | Assignment / annotation | Updates y from max(0, y - box_height). | Evaluated in OCRVisualizer.annotate; state changes may affect later calls. | y |
| 186 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 187 | draw.rectangle( | Function or method call | Applies draw.rectangle to (x, y, x + box_width, y + box_height). | Runs when OCRVisualizer.annotate reaches the expression. | draw.rectangle |
| 188 | ( | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 189 | x, | Statement / continuation | Contributes x, to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.annotate; effects depend on adjacent lines. | Enclosing construct |
| 190 | y, | Statement / continuation | Contributes y, to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.annotate; effects depend on adjacent lines. | Enclosing construct |
| 191 | x + box_width, | Statement / continuation | Contributes x + box_width, to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.annotate; effects depend on adjacent lines. | Enclosing construct |
| 192 | y + box_height, | Statement / continuation | Contributes y + box_height, to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.annotate; effects depend on adjacent lines. | Enclosing construct |
| 193 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 194 | fill=(0, 110, 40), | Statement / continuation | Contributes fill=(0, 110, 40), to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.annotate; effects depend on adjacent lines. | Enclosing construct |
| 195 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 196 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 197 | draw.text( | Function or method call | Applies draw.text to (x + 4 - bounds[0], y + 4 - bounds[1]), label. | Runs when OCRVisualizer.annotate reaches the expression. | draw.text |
| 198 | ( | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 199 | x + 4 - bounds[0], | Statement / continuation | Contributes x + 4 - bounds[0], to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.annotate; effects depend on adjacent lines. | Enclosing construct |
| 200 | y + 4 - bounds[1], | Statement / continuation | Contributes y + 4 - bounds[1], to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.annotate; effects depend on adjacent lines. | Enclosing construct |
| 201 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 202 | label, | Statement / continuation | Contributes label, to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.annotate; effects depend on adjacent lines. | Enclosing construct |
| 203 | font=self.font, | Statement / continuation | Contributes font=self.font, to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.annotate; effects depend on adjacent lines. | Enclosing construct |
| 204 | fill=(255, 255, 255), | Statement / continuation | Contributes fill=(255, 255, 255), to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.annotate; effects depend on adjacent lines. | Enclosing construct |
| 205 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 206 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 207 | annotated = cv2.cvtColor( | Assignment / annotation | Updates annotated from cv2.cvtColor(np.asarray(pil_image), cv2.COLOR_RGB2BGR). | Evaluated in OCRVisualizer.annotate; state changes may affect later calls. | annotated |
| 208 | np.asarray(pil_image), | Function or method call | Applies np.asarray to pil_image. | Runs when OCRVisualizer.annotate reaches the expression. | np.asarray |
| 209 | cv2.COLOR_RGB2BGR, | Statement / continuation | Contributes cv2.COLOR_RGB2BGR, to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.annotate; effects depend on adjacent lines. | Enclosing construct |
| 210 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 211 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 212 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.annotate; effects depend on adjacent lines. | Enclosing construct |
| 213 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 214 | # ASCII fallback when no CJK font exists. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 215 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 216 | for x, y, label in labels: | Iteration | Binds (x, y, label) for members of labels. | Repeats the enclosed operations in OCRVisualizer.annotate. | Loop body |
| 217 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 218 | ascii_label = ( | Assignment / annotation | Updates ascii_label from label.encode('ascii', 'replace').decode('ascii'). | Evaluated in OCRVisualizer.annotate; state changes may affect later calls. | ascii_label |
| 219 | label.encode("ascii", "replace") | Function or method call | Applies label.encode('ascii', 'replace').decode to 'ascii'. | Runs when OCRVisualizer.annotate reaches the expression. | label.encode('ascii', 'replace').decode |
| 220 | .decode("ascii") | Statement / continuation | Contributes .decode("ascii") to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.annotate; effects depend on adjacent lines. | Enclosing construct |
| 221 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 222 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 223 | cv2.putText( | Function or method call | Applies cv2.putText to annotated, ascii_label, (x, max(18, y - 5)), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (0, 255, 0), 1, cv2.LINE_AA. | Runs when OCRVisualizer.annotate reaches the expression. | cv2.putText |
| 224 | annotated, | Statement / continuation | Contributes annotated, to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.annotate; effects depend on adjacent lines. | Enclosing construct |
| 225 | ascii_label, | Statement / continuation | Contributes ascii_label, to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.annotate; effects depend on adjacent lines. | Enclosing construct |
| 226 | (x, max(18, y - 5)), | Function or method call | Applies max to 18, y - 5. | Runs when OCRVisualizer.annotate reaches the expression. | max |
| 227 | cv2.FONT_HERSHEY_SIMPLEX, | Statement / continuation | Contributes cv2.FONT_HERSHEY_SIMPLEX, to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.annotate; effects depend on adjacent lines. | Enclosing construct |
| 228 | 0.45, | Statement / continuation | Contributes 0.45, to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.annotate; effects depend on adjacent lines. | Enclosing construct |
| 229 | (0, 255, 0), | Statement / continuation | Contributes (0, 255, 0), to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.annotate; effects depend on adjacent lines. | Enclosing construct |
| 230 | 1, | Statement / continuation | Contributes 1, to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.annotate; effects depend on adjacent lines. | Enclosing construct |
| 231 | cv2.LINE_AA, | Statement / continuation | Contributes cv2.LINE_AA, to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.annotate; effects depend on adjacent lines. | Enclosing construct |
| 232 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 233 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 234 | # 07. Draw the performance information. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 235 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 236 | inference_ms = ( | Assignment / annotation | Updates inference_ms from result['inference_seconds'] * 1000.0. | Evaluated in OCRVisualizer.annotate; state changes may affect later calls. | inference_ms |
| 237 | result["inference_seconds"] * 1000.0 | Statement / continuation | Contributes result["inference_seconds"] * 1000.0 to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.annotate; effects depend on adjacent lines. | Enclosing construct |
| 238 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 239 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 240 | summary = ( | Assignment / annotation | Updates summary from f'OCR: {result['text_count']} texts \| {inference_ms:.0f} ms'. | Evaluated in OCRVisualizer.annotate; state changes may affect later calls. | summary |
| 241 | f"OCR: {result['text_count']} texts \| " | Statement / continuation | Contributes f"OCR: {result['text_count']} texts \| " to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.annotate; effects depend on adjacent lines. | Enclosing construct |
| 242 | f"{inference_ms:.0f} ms" | Statement / continuation | Contributes f"{inference_ms:.0f} ms" to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.annotate; effects depend on adjacent lines. | Enclosing construct |
| 243 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 244 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 245 | cv2.rectangle( | Function or method call | Applies cv2.rectangle to annotated, (0, 0), (camera_width - 1, 28), (30, 30, 30), -1. | Runs when OCRVisualizer.annotate reaches the expression. | cv2.rectangle |
| 246 | annotated, | Statement / continuation | Contributes annotated, to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.annotate; effects depend on adjacent lines. | Enclosing construct |
| 247 | (0, 0), | Statement / continuation | Contributes (0, 0), to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.annotate; effects depend on adjacent lines. | Enclosing construct |
| 248 | (camera_width - 1, 28), | Statement / continuation | Contributes (camera_width - 1, 28), to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.annotate; effects depend on adjacent lines. | Enclosing construct |
| 249 | (30, 30, 30), | Statement / continuation | Contributes (30, 30, 30), to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.annotate; effects depend on adjacent lines. | Enclosing construct |
| 250 | -1, | Statement / continuation | Contributes -1, to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.annotate; effects depend on adjacent lines. | Enclosing construct |
| 251 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 252 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 253 | cv2.putText( | Function or method call | Applies cv2.putText to annotated, summary, (8, 20), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (255, 255, 255), 1, cv2.LINE_AA. | Runs when OCRVisualizer.annotate reaches the expression. | cv2.putText |
| 254 | annotated, | Statement / continuation | Contributes annotated, to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.annotate; effects depend on adjacent lines. | Enclosing construct |
| 255 | summary, | Statement / continuation | Contributes summary, to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.annotate; effects depend on adjacent lines. | Enclosing construct |
| 256 | (8, 20), | Statement / continuation | Contributes (8, 20), to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.annotate; effects depend on adjacent lines. | Enclosing construct |
| 257 | cv2.FONT_HERSHEY_SIMPLEX, | Statement / continuation | Contributes cv2.FONT_HERSHEY_SIMPLEX, to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.annotate; effects depend on adjacent lines. | Enclosing construct |
| 258 | 0.55, | Statement / continuation | Contributes 0.55, to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.annotate; effects depend on adjacent lines. | Enclosing construct |
| 259 | (255, 255, 255), | Statement / continuation | Contributes (255, 255, 255), to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.annotate; effects depend on adjacent lines. | Enclosing construct |
| 260 | 1, | Statement / continuation | Contributes 1, to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.annotate; effects depend on adjacent lines. | Enclosing construct |
| 261 | cv2.LINE_AA, | Statement / continuation | Contributes cv2.LINE_AA, to the surrounding expression, declaration or configuration. | Interpreted in OCRVisualizer.annotate; effects depend on adjacent lines. | Enclosing construct |
| 262 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 263 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 264 | return annotated | Return | Exits with annotated. | Control and any result return to the caller. | Caller |

<a id="f-5e8aae063431f9"></a>

#### 10.62 Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/opencv_perception_node.py

- Package and format booster_t2_perception · python · mode depends on caller. 170 lines.
- Role opencv perception node — ROS 2 node, interface, configuration or launch support.
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by No incoming static filename match.
- Definitions OpenCVPerceptionNode L13, main L145, __init__ L15, image_callback L60.

**Original source with line numbers**

```python
    1  
    2  import time
    3  
    4  import cv2
    5  import rclpy
    6  
    7  from cv_bridge import CvBridge
    8  from rclpy.node import Node
    9  from rclpy.qos import qos_profile_sensor_data
   10  from sensor_msgs.msg import Image
   11  
   12  
   13  class OpenCVPerceptionNode(Node):
   14  
   15      def __init__(self):
   16  
   17          super().__init__(
   18              "opencv_perception_node"
   19          )
   20  
   21          self.bridge = CvBridge()
   22  
   23          self.frame_count = 0
   24  
   25          self.subscription = self.create_subscription(
   26              Image,
   27              "/camera/image_raw",
   28              self.image_callback,
   29              qos_profile_sensor_data
   30          )
   31  
   32          self.gray_publisher = self.create_publisher(
   33              Image,
   34              "/camera/image_gray",
   35              qos_profile_sensor_data
   36          )
   37  
   38          self.edge_publisher = self.create_publisher(
   39              Image,
   40              "/camera/image_edges",
   41              qos_profile_sensor_data
   42          )
   43  
   44          self.get_logger().info(
   45              "===== OPENCV PERCEPTION STARTED ====="
   46          )
   47  
   48          self.get_logger().info(
   49              "Input: /camera/image_raw"
   50          )
   51  
   52          self.get_logger().info(
   53              "Output: /camera/image_gray"
   54          )
   55  
   56          self.get_logger().info(
   57              "Output: /camera/image_edges"
   58          )
   59  
   60      def image_callback(self, msg):
   61  
   62          start_time = time.perf_counter()
   63  
   64          try:
   65  
   66              # 01. Convert ROS image to OpenCV.
   67  
   68              image = self.bridge.imgmsg_to_cv2(
   69                  msg,
   70                  desired_encoding="bgr8"
   71              )
   72  
   73              # 02. Convert to grayscale.
   74  
   75              gray = cv2.cvtColor(
   76                  image,
   77                  cv2.COLOR_BGR2GRAY
   78              )
   79  
   80              # 03. Apply Gaussian filtering.
   81  
   82              blurred = cv2.GaussianBlur(
   83                  gray,
   84                  (5, 5),
   85                  0
   86              )
   87  
   88              # 04. Detect edges.
   89  
   90              edges = cv2.Canny(
   91                  blurred,
   92                  50,
   93                  150
   94              )
   95  
   96              # 05. Convert grayscale image to ROS.
   97  
   98              gray_msg = self.bridge.cv2_to_imgmsg(
   99                  gray,
  100                  encoding="mono8"
  101              )
  102  
  103              # 06. Convert edge image to ROS.
  104  
  105              edge_msg = self.bridge.cv2_to_imgmsg(
  106                  edges,
  107                  encoding="mono8"
  108              )
  109  
  110              # 07. Preserve original camera header.
  111  
  112              gray_msg.header = msg.header
  113              edge_msg.header = msg.header
  114  
  115              # 08. Publish processed images.
  116  
  117              self.gray_publisher.publish(gray_msg)
  118              self.edge_publisher.publish(edge_msg)
  119  
  120              # 09. Update successful frame counter.
  121  
  122              self.frame_count += 1
  123  
  124              # 10. Calculate processing time.
  125  
  126              elapsed_ms = (
  127                  time.perf_counter() - start_time
  128              ) * 1000.0
  129  
  130              self.get_logger().info(
  131                  f"Frames: {self.frame_count} | "
  132                  f"Resolution: {msg.width}x{msg.height} | "
  133                  f"Processing: {elapsed_ms:.3f} ms",
  134                  throttle_duration_sec=1.0
  135              )
  136  
  137          except Exception as error:
  138  
  139              self.get_logger().error(
  140                  f"Image processing failed: {error}",
  141                  throttle_duration_sec=1.0
  142              )
  143  
  144  
  145  def main(args=None):
  146  
  147      rclpy.init(args=args)
  148  
  149      node = OpenCVPerceptionNode()
  150  
  151      try:
  152  
  153          rclpy.spin(node)
  154  
  155      except KeyboardInterrupt:
  156  
  157          pass
  158  
  159      finally:
  160  
  161          node.destroy_node()
  162  
  163          if rclpy.ok():
  164  
  165              rclpy.shutdown()
  166  
  167  
  168  if __name__ == "__main__":
  169  
  170      main()
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 2 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | import cv2 | Python import | import cv2 | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 | import rclpy | Python import | import rclpy | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | from cv_bridge import CvBridge | Python import | from cv_bridge import CvBridge | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 | from rclpy.node import Node | Python import | from rclpy.node import Node | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 | from rclpy.qos import qos_profile_sensor_data | Python import | from rclpy.qos import qos_profile_sensor_data | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 | from sensor_msgs.msg import Image | Python import | from sensor_msgs.msg import Image | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | class OpenCVPerceptionNode(Node): | Class definition | Binds OpenCVPerceptionNode with bases Node. | Class body is evaluated when the definition is reached. | OpenCVPerceptionNode |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | def __init__(self): | Function definition | Binds __init__ with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | super().__init__( | Function or method call | Applies super().__init__ to 'opencv_perception_node'. | Runs when OpenCVPerceptionNode.__init__ reaches the expression. | super().__init__ |
| 18 | "opencv_perception_node" | Statement / continuation | Contributes "opencv_perception_node" to the surrounding expression, declaration or configuration. | Interpreted in OpenCVPerceptionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 19 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | self.bridge = CvBridge() | Assignment / annotation | Updates self.bridge from CvBridge(). | Evaluated in OpenCVPerceptionNode.__init__; state changes may affect later calls. | self.bridge |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | self.frame_count = 0 | Assignment / annotation | Updates self.frame_count from 0. | Evaluated in OpenCVPerceptionNode.__init__; state changes may affect later calls. | self.frame_count |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | self.subscription = self.create_subscription( | Subscription registration | Registers a reader and hands compatible received messages to the configured callback. | Image, '/camera/image_raw', self.image_callback, qos_profile_sensor_data. Runs in OpenCVPerceptionNode.__init__. | self.create_subscription |
| 26 | Image, | Statement / continuation | Contributes Image, to the surrounding expression, declaration or configuration. | Interpreted in OpenCVPerceptionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 27 | "/camera/image_raw", | Statement / continuation | Contributes "/camera/image_raw", to the surrounding expression, declaration or configuration. | Interpreted in OpenCVPerceptionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 28 | self.image_callback, | Statement / continuation | Contributes self.image_callback, to the surrounding expression, declaration or configuration. | Interpreted in OpenCVPerceptionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 29 | qos_profile_sensor_data | Statement / continuation | Contributes qos_profile_sensor_data to the surrounding expression, declaration or configuration. | Interpreted in OpenCVPerceptionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 30 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | self.gray_publisher = self.create_publisher( | Publisher registration | Registers a writer with the selected message type, topic and QoS. Messages are sent by a separate publish call. | Image, '/camera/image_gray', qos_profile_sensor_data. Runs in OpenCVPerceptionNode.__init__. | self.create_publisher |
| 33 | Image, | Statement / continuation | Contributes Image, to the surrounding expression, declaration or configuration. | Interpreted in OpenCVPerceptionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 34 | "/camera/image_gray", | Statement / continuation | Contributes "/camera/image_gray", to the surrounding expression, declaration or configuration. | Interpreted in OpenCVPerceptionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 35 | qos_profile_sensor_data | Statement / continuation | Contributes qos_profile_sensor_data to the surrounding expression, declaration or configuration. | Interpreted in OpenCVPerceptionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 36 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | self.edge_publisher = self.create_publisher( | Publisher registration | Registers a writer with the selected message type, topic and QoS. Messages are sent by a separate publish call. | Image, '/camera/image_edges', qos_profile_sensor_data. Runs in OpenCVPerceptionNode.__init__. | self.create_publisher |
| 39 | Image, | Statement / continuation | Contributes Image, to the surrounding expression, declaration or configuration. | Interpreted in OpenCVPerceptionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 40 | "/camera/image_edges", | Statement / continuation | Contributes "/camera/image_edges", to the surrounding expression, declaration or configuration. | Interpreted in OpenCVPerceptionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 41 | qos_profile_sensor_data | Statement / continuation | Contributes qos_profile_sensor_data to the surrounding expression, declaration or configuration. | Interpreted in OpenCVPerceptionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 42 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to '===== OPENCV PERCEPTION STARTED ====='. | Runs when OpenCVPerceptionNode.__init__ reaches the expression. | self.get_logger().info |
| 45 | "===== OPENCV PERCEPTION STARTED =====" | Statement / continuation | Contributes "===== OPENCV PERCEPTION STARTED =====" to the surrounding expression, declaration or configuration. | Interpreted in OpenCVPerceptionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 46 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to 'Input: /camera/image_raw'. | Runs when OpenCVPerceptionNode.__init__ reaches the expression. | self.get_logger().info |
| 49 | "Input: /camera/image_raw" | Statement / continuation | Contributes "Input: /camera/image_raw" to the surrounding expression, declaration or configuration. | Interpreted in OpenCVPerceptionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 50 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to 'Output: /camera/image_gray'. | Runs when OpenCVPerceptionNode.__init__ reaches the expression. | self.get_logger().info |
| 53 | "Output: /camera/image_gray" | Statement / continuation | Contributes "Output: /camera/image_gray" to the surrounding expression, declaration or configuration. | Interpreted in OpenCVPerceptionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 54 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to 'Output: /camera/image_edges'. | Runs when OpenCVPerceptionNode.__init__ reaches the expression. | self.get_logger().info |
| 57 | "Output: /camera/image_edges" | Statement / continuation | Contributes "Output: /camera/image_edges" to the surrounding expression, declaration or configuration. | Interpreted in OpenCVPerceptionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 58 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | def image_callback(self, msg): | Function definition | Binds image_callback with arguments self, msg . | Defines the callable during module or class initialization; body runs on invocation. | image_callback |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | start_time = time.perf_counter() | Assignment / annotation | Updates start_time from time.perf_counter(). | Evaluated in OpenCVPerceptionNode.image_callback; state changes may affect later calls. | start_time |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in OpenCVPerceptionNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | # 01. Convert ROS image to OpenCV. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | image = self.bridge.imgmsg_to_cv2( | Assignment / annotation | Updates image from self.bridge.imgmsg_to_cv2(msg, desired_encoding='bgr8'). | Evaluated in OpenCVPerceptionNode.image_callback; state changes may affect later calls. | image |
| 69 | msg, | Statement / continuation | Contributes msg, to the surrounding expression, declaration or configuration. | Interpreted in OpenCVPerceptionNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 70 | desired_encoding="bgr8" | Statement / continuation | Contributes desired_encoding="bgr8" to the surrounding expression, declaration or configuration. | Interpreted in OpenCVPerceptionNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 71 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 | # 02. Convert to grayscale. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 | gray = cv2.cvtColor( | Assignment / annotation | Updates gray from cv2.cvtColor(image, cv2.COLOR_BGR2GRAY). | Evaluated in OpenCVPerceptionNode.image_callback; state changes may affect later calls. | gray |
| 76 | image, | Statement / continuation | Contributes image, to the surrounding expression, declaration or configuration. | Interpreted in OpenCVPerceptionNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 77 | cv2.COLOR_BGR2GRAY | Statement / continuation | Contributes cv2.COLOR_BGR2GRAY to the surrounding expression, declaration or configuration. | Interpreted in OpenCVPerceptionNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 78 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 79 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 80 | # 03. Apply Gaussian filtering. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 | blurred = cv2.GaussianBlur( | Assignment / annotation | Updates blurred from cv2.GaussianBlur(gray, (5, 5), 0). | Evaluated in OpenCVPerceptionNode.image_callback; state changes may affect later calls. | blurred |
| 83 | gray, | Statement / continuation | Contributes gray, to the surrounding expression, declaration or configuration. | Interpreted in OpenCVPerceptionNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 84 | (5, 5), | Statement / continuation | Contributes (5, 5), to the surrounding expression, declaration or configuration. | Interpreted in OpenCVPerceptionNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 85 | 0 | Statement / continuation | Contributes 0 to the surrounding expression, declaration or configuration. | Interpreted in OpenCVPerceptionNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 86 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 88 | # 04. Detect edges. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 89 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 90 | edges = cv2.Canny( | Assignment / annotation | Updates edges from cv2.Canny(blurred, 50, 150). | Evaluated in OpenCVPerceptionNode.image_callback; state changes may affect later calls. | edges |
| 91 | blurred, | Statement / continuation | Contributes blurred, to the surrounding expression, declaration or configuration. | Interpreted in OpenCVPerceptionNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 92 | 50, | Statement / continuation | Contributes 50, to the surrounding expression, declaration or configuration. | Interpreted in OpenCVPerceptionNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 93 | 150 | Statement / continuation | Contributes 150 to the surrounding expression, declaration or configuration. | Interpreted in OpenCVPerceptionNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 94 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 95 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 96 | # 05. Convert grayscale image to ROS. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 | gray_msg = self.bridge.cv2_to_imgmsg( | Assignment / annotation | Updates gray_msg from self.bridge.cv2_to_imgmsg(gray, encoding='mono8'). | Evaluated in OpenCVPerceptionNode.image_callback; state changes may affect later calls. | gray_msg |
| 99 | gray, | Statement / continuation | Contributes gray, to the surrounding expression, declaration or configuration. | Interpreted in OpenCVPerceptionNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 100 | encoding="mono8" | Statement / continuation | Contributes encoding="mono8" to the surrounding expression, declaration or configuration. | Interpreted in OpenCVPerceptionNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 101 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 102 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 103 | # 06. Convert edge image to ROS. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 104 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 105 | edge_msg = self.bridge.cv2_to_imgmsg( | Assignment / annotation | Updates edge_msg from self.bridge.cv2_to_imgmsg(edges, encoding='mono8'). | Evaluated in OpenCVPerceptionNode.image_callback; state changes may affect later calls. | edge_msg |
| 106 | edges, | Statement / continuation | Contributes edges, to the surrounding expression, declaration or configuration. | Interpreted in OpenCVPerceptionNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 107 | encoding="mono8" | Statement / continuation | Contributes encoding="mono8" to the surrounding expression, declaration or configuration. | Interpreted in OpenCVPerceptionNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 108 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 109 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 110 | # 07. Preserve original camera header. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 111 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 112 | gray_msg.header = msg.header | Assignment / annotation | Updates gray_msg.header from msg.header. | Evaluated in OpenCVPerceptionNode.image_callback; state changes may affect later calls. | gray_msg.header |
| 113 | edge_msg.header = msg.header | Assignment / annotation | Updates edge_msg.header from msg.header. | Evaluated in OpenCVPerceptionNode.image_callback; state changes may affect later calls. | edge_msg.header |
| 114 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 115 | # 08. Publish processed images. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 116 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 117 | self.gray_publisher.publish(gray_msg) | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | gray_msg. Runs in OpenCVPerceptionNode.image_callback. | self.gray_publisher.publish |
| 118 | self.edge_publisher.publish(edge_msg) | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | edge_msg. Runs in OpenCVPerceptionNode.image_callback. | self.edge_publisher.publish |
| 119 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 120 | # 09. Update successful frame counter. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 121 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 122 | self.frame_count += 1 | Assignment / annotation | Updates self.frame_count from 1. | Evaluated in OpenCVPerceptionNode.image_callback; state changes may affect later calls. | self.frame_count |
| 123 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 124 | # 10. Calculate processing time. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 125 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 126 | elapsed_ms = ( | Assignment / annotation | Updates elapsed_ms from (time.perf_counter() - start_time) * 1000.0. | Evaluated in OpenCVPerceptionNode.image_callback; state changes may affect later calls. | elapsed_ms |
| 127 | time.perf_counter() - start_time | Function or method call | Applies time.perf_counter to the configured arguments. | Runs when OpenCVPerceptionNode.image_callback reaches the expression. | time.perf_counter |
| 128 | ) * 1000.0 | Statement / continuation | Contributes ) * 1000.0 to the surrounding expression, declaration or configuration. | Interpreted in OpenCVPerceptionNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 129 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 130 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to f'Frames: {self.frame_count} \| Resolution: {msg.width}x{msg.height} \| Processing: {elapsed_ms:.3f} ms'. | Runs when OpenCVPerceptionNode.image_callback reaches the expression. | self.get_logger().info |
| 131 | f"Frames: {self.frame_count} \| " | Statement / continuation | Contributes f"Frames: {self.frame_count} \| " to the surrounding expression, declaration or configuration. | Interpreted in OpenCVPerceptionNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 132 | f"Resolution: {msg.width}x{msg.height} \| " | Statement / continuation | Contributes f"Resolution: {msg.width}x{msg.height} \| " to the surrounding expression, declaration or configuration. | Interpreted in OpenCVPerceptionNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 133 | f"Processing: {elapsed_ms:.3f} ms", | Statement / continuation | Contributes f"Processing: {elapsed_ms:.3f} ms", to the surrounding expression, declaration or configuration. | Interpreted in OpenCVPerceptionNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 134 | throttle_duration_sec=1.0 | Statement / continuation | Contributes throttle_duration_sec=1.0 to the surrounding expression, declaration or configuration. | Interpreted in OpenCVPerceptionNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 135 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 136 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 137 | except Exception as error: | Statement / continuation | Contributes except Exception as error: to the surrounding expression, declaration or configuration. | Interpreted in OpenCVPerceptionNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 138 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 139 | self.get_logger().error( | Function or method call | Applies self.get_logger().error to f'Image processing failed: {error}'. | Runs when OpenCVPerceptionNode.image_callback reaches the expression. | self.get_logger().error |
| 140 | f"Image processing failed: {error}", | Statement / continuation | Contributes f"Image processing failed: {error}", to the surrounding expression, declaration or configuration. | Interpreted in OpenCVPerceptionNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 141 | throttle_duration_sec=1.0 | Statement / continuation | Contributes throttle_duration_sec=1.0 to the surrounding expression, declaration or configuration. | Interpreted in OpenCVPerceptionNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 142 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 143 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 144 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 145 | def main(args=None): | Function definition | Binds main with arguments args=None . | Defines the callable during module or class initialization; body runs on invocation. | main |
| 146 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 147 | rclpy.init(args=args) | Function or method call | Applies rclpy.init to the configured arguments. | Runs when main reaches the expression. | rclpy.init |
| 148 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 149 | node = OpenCVPerceptionNode() | Assignment / annotation | Updates node from OpenCVPerceptionNode(). | Evaluated in main; state changes may affect later calls. | node |
| 150 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 151 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 152 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 153 | rclpy.spin(node) | API call | Invokes rclpy.spin with the resolved arguments. | node. Runs in main. | rclpy.spin |
| 154 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 155 | except KeyboardInterrupt: | Statement / continuation | Contributes except KeyboardInterrupt: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 156 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 157 | pass | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 158 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 159 | finally: | Statement / continuation | Contributes finally: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 160 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 161 | node.destroy_node() | Function or method call | Applies node.destroy_node to the configured arguments. | Runs when main reaches the expression. | node.destroy_node |
| 162 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 163 | if rclpy.ok(): | Conditional | Checks rclpy.ok(). | Only the matching branch executes in main. | Branch body |
| 164 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 165 | rclpy.shutdown() | Function or method call | Applies rclpy.shutdown to the configured arguments. | Runs when main reaches the expression. | rclpy.shutdown |
| 166 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 167 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 168 | if __name__ == "__main__": | Conditional | Checks __name__ == '__main__'. | Only the matching branch executes in module / file scope. | Branch body |
| 169 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 170 | main() | Function or method call | Applies main to the configured arguments. | Runs when module / file scope reaches the expression. | main |

<a id="f-a4a34ea45a117d"></a>

#### 10.63 Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/paths.py

- Package and format booster_t2_perception · python · mode depends on caller. 48 lines.
- Role Default paths for local perception assets..
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by [Booster_T2/dashboard/backend/app/robots/booster_t2/adapter.py](part_037.md#f-77db621e027ce3), [Booster_T2/dashboard/backend/app/robots/unitree_r1/adapter.py](part_040.md#f-a3370c1f81bc17), [Booster_T2/dashboard/backend/app/robots/unitree_r1/lifecycle.py](part_040.md#f-1899c265c24887), [Booster_T2/dashboard/backend/app/robots/unitree_r1/runtime.py](part_040.md#f-283b9e3d572616), [Booster_T2/dashboard/backend/app/services/container.py](part_041.md#f-5bbb15d6c65fbe), [Booster_T2/dashboard/backend/app/services/health_service.py](part_041.md#f-9069ac61d04c86), [Booster_T2/dashboard/backend/app/services/robot_scope.py](part_042.md#f-d3f2db56d45a43), [Booster_T2/dashboard/backend/app/services/runtime_manager.py](part_043.md#f-4e82d6f0912cdd), [Booster_T2/dashboard/backend/app/services/telemetry_hub.py](part_043.md#f-6c8306be2be8bc), [Booster_T2/dashboard/backend/tests/test_adapter_framework.py](part_044.md#f-f44f6f78f595d2), [Booster_T2/dashboard/backend/tests/test_booster_integration.py](part_045.md#f-c5ee47a57be6d5), [Booster_T2/dashboard/backend/tests/test_runtime_manager.py](part_048.md#f-f899ae9bc4ab3b), [Booster_T2/dashboard/backend/tests/test_unitree_motion_path.py](part_049.md#f-1fb4642e4e0ae4), [Booster_T2/dashboard/backend/tests/test_unitree_r1_adapter.py](part_049.md#f-51439be2348cd7), [Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/debug_image_saver_node.py](part_001.md#f-10e7c4afe58e38), [Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/image_sequence_camera_node.py](#f-f57f23ecd4f5de), [Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/object_detection_node.py](#f-d27494d4341cea), [Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/objects_json_saver_node.py](#f-36c80c7fb15a24), [Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/ocr_engine.py](#f-2ce63f7374e6c6), [Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/perception_runtime_manager_node.py](part_003.md#f-32f3592de019ba), [Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/yolo_engine.py](part_003.md#f-3e15ff1afd850b), [Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/yolo_node.py](part_004.md#f-dfcc743343cd6b), [Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/yolo_segmentation_node.py](part_004.md#f-4a3ed70591d10b), [Booster_T2/ros2_ws/src/booster_t2_perception/launch/combined_perception.launch.py](part_004.md#f-f105af5b363658), [Booster_T2/ros2_ws/src/booster_t2_perception/launch/ocr_perception.launch.py](part_004.md#f-e0fccce118753b), [Booster_T2/ros2_ws/src/booster_t2_perception/launch/yolo_perception.launch.py](part_004.md#f-f834af64f6229a).
- Definitions package_share L7, perception_log_dir L13, simulation_root L22, fixture_image L35, yolo_model L39.

**Original source with line numbers**

```python
    1  """Default paths for local perception assets."""
    2  
    3  import os
    4  from pathlib import Path
    5  
    6  
    7  def package_share():
    8      from ament_index_python.packages import get_package_share_directory
    9  
   10      return Path(get_package_share_directory("booster_t2_perception"))
   11  
   12  
   13  def perception_log_dir():
   14      log_dir = os.environ.get("ROS_LOG_DIR")
   15      if log_dir:
   16          return Path(log_dir).expanduser() / "perception"
   17  
   18      ros_home = Path(os.environ.get("ROS_HOME") or Path.home() / ".ros")
   19      return ros_home.expanduser() / "log/perception"
   20  
   21  
   22  def simulation_root():
   23      """Find the offline project beside the robot stack."""
   24      configured_root = os.environ.get("BOOSTER_T2_SIM_ROOT")
   25      if configured_root:
   26          return Path(configured_root).expanduser().resolve()
   27  
   28      for parent in Path(__file__).resolve().parents:
   29          if parent.name == "ros2_ws" and (parent / "src/booster_t2_perception").is_dir():
   30              return parent.parents[1] / "booster_t2_sim"
   31  
   32      return Path.home() / "booster_t2_sim"
   33  
   34  
   35  def fixture_image(relative_path):
   36      return package_share() / "test_images" / relative_path
   37  
   38  
   39  def yolo_model():
   40      offline_model = simulation_root() / "02_offline/models/yolo/yolo11n.pt"
   41      if os.environ.get("BOOSTER_T2_SIM_ROOT") or offline_model.is_file():
   42          return offline_model
   43  
   44      source_model = Path(__file__).resolve().parents[1] / "offline_pkg/05_MODELS/yolov8n.pt"
   45      if source_model.is_file():
   46          return source_model
   47  
   48      return package_share() / "models/yolov8n.pt"
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Default paths for local perception assets.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | import os | Python import | import os | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | def package_share(): | Function definition | Binds package_share with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | package_share |
| 8 | from ament_index_python.packages import get_package_share_directory | Python import | from ament_index_python.packages import get_package_share_directory | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | return Path(get_package_share_directory("booster_t2_perception")) | Return | Exits with Path(get_package_share_directory('booster_t2_perception')). | Control and any result return to the caller. | Caller |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | def perception_log_dir(): | Function definition | Binds perception_log_dir with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | perception_log_dir |
| 14 | log_dir = os.environ.get("ROS_LOG_DIR") | Assignment / annotation | Updates log_dir from os.environ.get('ROS_LOG_DIR'). | Evaluated in perception_log_dir; state changes may affect later calls. | log_dir |
| 15 | if log_dir: | Conditional | Checks log_dir. | Only the matching branch executes in perception_log_dir. | Branch body |
| 16 | return Path(log_dir).expanduser() / "perception" | Return | Exits with Path(log_dir).expanduser() / 'perception'. | Control and any result return to the caller. | Caller |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | ros_home = Path(os.environ.get("ROS_HOME") or Path.home() / ".ros") | Assignment / annotation | Updates ros_home from Path(os.environ.get('ROS_HOME') or Path.home() / '.ros'). | Evaluated in perception_log_dir; state changes may affect later calls. | ros_home |
| 19 | return ros_home.expanduser() / "log/perception" | Return | Exits with ros_home.expanduser() / 'log/perception'. | Control and any result return to the caller. | Caller |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | def simulation_root(): | Function definition | Binds simulation_root with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | simulation_root |
| 23 | """Find the offline project beside the robot stack.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 24 | configured_root = os.environ.get("BOOSTER_T2_SIM_ROOT") | Assignment / annotation | Updates configured_root from os.environ.get('BOOSTER_T2_SIM_ROOT'). | Evaluated in simulation_root; state changes may affect later calls. | configured_root |
| 25 | if configured_root: | Conditional | Checks configured_root. | Only the matching branch executes in simulation_root. | Branch body |
| 26 | return Path(configured_root).expanduser().resolve() | Return | Exits with Path(configured_root).expanduser().resolve(). | Control and any result return to the caller. | Caller |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | for parent in Path(__file__).resolve().parents: | Iteration | Binds parent for members of Path(__file__).resolve().parents. | Repeats the enclosed operations in simulation_root. | Loop body |
| 29 | if parent.name == "ros2_ws" and (parent / "src/booster_t2_perception").is_dir(): | Conditional | Checks parent.name == 'ros2_ws' and (parent / 'src/booster_t2_perception').is_dir(). | Only the matching branch executes in simulation_root. | Branch body |
| 30 | return parent.parents[1] / "booster_t2_sim" | Return | Exits with parent.parents[1] / 'booster_t2_sim'. | Control and any result return to the caller. | Caller |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | return Path.home() / "booster_t2_sim" | Return | Exits with Path.home() / 'booster_t2_sim'. | Control and any result return to the caller. | Caller |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | def fixture_image(relative_path): | Function definition | Binds fixture_image with arguments relative_path . | Defines the callable during module or class initialization; body runs on invocation. | fixture_image |
| 36 | return package_share() / "test_images" / relative_path | Return | Exits with package_share() / 'test_images' / relative_path. | Control and any result return to the caller. | Caller |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | def yolo_model(): | Function definition | Binds yolo_model with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | yolo_model |
| 40 | offline_model = simulation_root() / "02_offline/models/yolo/yolo11n.pt" | Assignment / annotation | Updates offline_model from simulation_root() / '02_offline/models/yolo/yolo11n.pt'. | Evaluated in yolo_model; state changes may affect later calls. | offline_model |
| 41 | if os.environ.get("BOOSTER_T2_SIM_ROOT") or offline_model.is_file(): | Conditional | Checks os.environ.get('BOOSTER_T2_SIM_ROOT') or offline_model.is_file(). | Only the matching branch executes in yolo_model. | Branch body |
| 42 | return offline_model | Return | Exits with offline_model. | Control and any result return to the caller. | Caller |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | source_model = Path(__file__).resolve().parents[1] / "offline_pkg/05_MODELS/yolov8n.pt" | Assignment / annotation | Updates source_model from Path(__file__).resolve().parents[1] / 'offline_pkg/05_MODELS/yolov8n.pt'. | Evaluated in yolo_model; state changes may affect later calls. | source_model |
| 45 | if source_model.is_file(): | Conditional | Checks source_model.is_file(). | Only the matching branch executes in yolo_model. | Branch body |
| 46 | return source_model | Return | Exits with source_model. | Control and any result return to the caller. | Caller |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | return package_share() / "models/yolov8n.pt" | Return | Exits with package_share() / 'models/yolov8n.pt'. | Control and any result return to the caller. | Caller |

