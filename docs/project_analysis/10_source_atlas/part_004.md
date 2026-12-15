# Source atlas · Part 4

[Complete project analysis](../../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md) · [Section 10 index](../10_source_atlas.md) · [Previous part](part_003.md) · [Next part](part_005.md)

<a id="f-dfcc743343cd6b"></a>

#### 10.68 Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/yolo_node.py

- Package and format booster_t2_perception · python · mode depends on caller. 830 lines.
- Role Production ROS 2 YOLO object detection node..
- Entry Python import / console entry point if registered.
- References [Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/paths.py](part_002.md#f-a4a34ea45a117d), [Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/yolo_engine.py](part_003.md#f-3e15ff1afd850b).
- Referenced by No incoming static filename match.
- Definitions YOLONode L30, main L765, __init__ L33, parameter L224, validate_parameters L228, image_callback L330, worker_main L348, process_frame L473, statistics L667, log_statistics L698, stop L732.

**Original source with line numbers**

```python
    1  """Production ROS 2 YOLO object detection node."""
    2  
    3  import hashlib
    4  import json
    5  import math
    6  import threading
    7  import time
    8  
    9  from pathlib import Path
   10  
   11  import numpy as np
   12  import rclpy
   13  
   14  from cv_bridge import CvBridge
   15  from rclpy.executors import ExternalShutdownException
   16  from rclpy.node import Node
   17  from rclpy.qos import (
   18      QoSProfile,
   19      HistoryPolicy,
   20      ReliabilityPolicy,
   21      DurabilityPolicy,
   22  )
   23  from sensor_msgs.msg import Image
   24  from std_msgs.msg import String
   25  
   26  from booster_t2_perception.paths import yolo_model
   27  from booster_t2_perception.yolo_engine import YOLOEngine
   28  
   29  
   30  class YOLONode(Node):
   31      """Run YOLO inference using a latest-frame worker."""
   32  
   33      def __init__(self):
   34  
   35          super().__init__("yolo_node")
   36  
   37          default_model = str(yolo_model())
   38  
   39          defaults = {
   40              "image_topic": "/camera/image_raw",
   41              "result_topic": "/yolo/results",
   42              "annotated_image_topic": "/yolo/image",
   43              "model_path": default_model,
   44              "device": "cuda:0",
   45              "image_size": 640,
   46              "half_precision": True,
   47              "max_frame_age_ms": 150.0,
   48              "max_result_age_ms": 200.0,
   49              "future_stamp_tolerance_ms": 50.0,
   50              "min_confidence": 0.25,
   51              "iou_threshold": 0.45,
   52              "max_detections": 100,
   53              "max_processing_hz": 10.0,
   54              "publish_annotated_image": True,
   55              "skip_duplicates": False,
   56              "log_interval_seconds": 5.0,
   57          }
   58  
   59          for name, value in defaults.items():
   60  
   61              self.declare_parameter(name, value)
   62  
   63          self.image_topic = self.parameter(
   64              "image_topic"
   65          )
   66  
   67          self.result_topic = self.parameter(
   68              "result_topic"
   69          )
   70  
   71          self.annotated_image_topic = self.parameter(
   72              "annotated_image_topic"
   73          )
   74  
   75          self.model_path = self.parameter(
   76              "model_path"
   77          )
   78  
   79          self.device = self.parameter(
   80              "device"
   81          )
   82  
   83          self.image_size = self.parameter(
   84              "image_size"
   85          )
   86  
   87          self.min_confidence = self.parameter(
   88              "min_confidence"
   89          )
   90  
   91          self.iou_threshold = self.parameter(
   92              "iou_threshold"
   93          )
   94  
   95          self.max_detections = self.parameter(
   96              "max_detections"
   97          )
   98  
   99          self.max_processing_hz = self.parameter(
  100              "max_processing_hz"
  101          )
  102  
  103          self.publish_annotated_image = self.parameter(
  104              "publish_annotated_image"
  105          )
  106  
  107          self.skip_duplicates = self.parameter(
  108              "skip_duplicates"
  109          )
  110  
  111          self.log_interval_seconds = self.parameter(
  112              "log_interval_seconds"
  113          )
  114  
  115          self.half_precision = self.parameter(
  116              "half_precision"
  117          )
  118  
  119          self.max_frame_age_ms = self.parameter(
  120              "max_frame_age_ms"
  121          )
  122  
  123          self.max_result_age_ms = self.parameter(
  124              "max_result_age_ms"
  125          )
  126  
  127          self.future_stamp_tolerance_ms = self.parameter(
  128              "future_stamp_tolerance_ms"
  129          )
  130  
  131          self.validate_parameters()
  132  
  133          self.processing_period = (
  134              1.0 / self.max_processing_hz
  135          )
  136  
  137          self.bridge = CvBridge()
  138  
  139          self.condition = threading.Condition()
  140  
  141          self.latest_frame = None
  142  
  143          self.running = True
  144  
  145          self.worker_error = None
  146  
  147          self.last_frame_hash = None
  148  
  149          self.received_frames = 0
  150          self.replaced_frames = 0
  151          self.processed_frames = 0
  152          self.skipped_frames = 0
  153          self.failed_frames = 0
  154          self.annotation_failures = 0
  155          self.discarded_frames = 0
  156  
  157          self.stale_frames = 0
  158          self.stale_results = 0
  159          self.invalid_timestamps = 0
  160  
  161          self.total_processing_seconds = 0.0
  162  
  163          self.last_log_time = time.monotonic()
  164  
  165          sensor_qos = QoSProfile(
  166              history=HistoryPolicy.KEEP_LAST,
  167              depth=1,
  168              reliability=ReliabilityPolicy.BEST_EFFORT,
  169              durability=DurabilityPolicy.VOLATILE,
  170          )
  171  
  172          self.result_publisher = self.create_publisher(
  173              String,
  174              self.result_topic,
  175              10,
  176          )
  177  
  178          self.annotated_publisher = None
  179  
  180          if self.publish_annotated_image:
  181  
  182              self.annotated_publisher = (
  183                  self.create_publisher(
  184                      Image,
  185                      self.annotated_image_topic,
  186                      sensor_qos,
  187                  )
  188              )
  189  
  190          self.image_subscription = (
  191              self.create_subscription(
  192                  Image,
  193                  self.image_topic,
  194                  self.image_callback,
  195                  sensor_qos,
  196              )
  197          )
  198  
  199          self.worker = threading.Thread(
  200              target=self.worker_main,
  201              name="yolo_inference_worker",
  202              daemon=False,
  203          )
  204  
  205          self.get_logger().info(
  206              f"Camera topic: {self.image_topic}"
  207          )
  208  
  209          self.get_logger().info(
  210              f"Result topic: {self.result_topic}"
  211          )
  212  
  213          self.get_logger().info(
  214              f"Requested device: {self.device}"
  215          )
  216  
  217          self.get_logger().info(
  218              f"Maximum processing rate: "
  219              f"{self.max_processing_hz:.2f} Hz"
  220          )
  221  
  222          self.worker.start()
  223  
  224      def parameter(self, name):
  225  
  226          return self.get_parameter(name).value
  227  
  228      def validate_parameters(self):
  229  
  230          for value in (
  231              self.max_frame_age_ms,
  232              self.max_result_age_ms,
  233              self.future_stamp_tolerance_ms,
  234          ):
  235  
  236              if not math.isfinite(value) or value <= 0:
  237  
  238                  raise ValueError(
  239                      "Invalid timestamp limit"
  240                  )
  241  
  242          if self.max_result_age_ms < self.max_frame_age_ms:
  243  
  244              raise ValueError(
  245                  "Result age limit is too small"
  246              )
  247  
  248          topics = (
  249              self.image_topic,
  250              self.result_topic,
  251              self.annotated_image_topic,
  252          )
  253  
  254          if not all(
  255              isinstance(topic, str)
  256              and topic.startswith("/")
  257              for topic in topics
  258          ):
  259  
  260              raise ValueError(
  261                  "Expected absolute ROS topic names"
  262              )
  263  
  264          if len(set(topics)) != len(topics):
  265  
  266              raise ValueError(
  267                  "ROS topic names must be distinct"
  268              )
  269  
  270          if self.device not in ("cpu", "cuda:0"):
  271  
  272              raise ValueError(
  273                  "Supported devices: cpu, cuda:0"
  274              )
  275  
  276          if (
  277              self.image_size <= 0
  278              or self.image_size % 32 != 0
  279          ):
  280  
  281              raise ValueError(
  282                  "Image size must be positive "
  283                  "and divisible by 32"
  284              )
  285  
  286          if not 0.0 <= self.min_confidence <= 1.0:
  287  
  288              raise ValueError(
  289                  "Invalid confidence threshold"
  290              )
  291  
  292          if not 0.0 <= self.iou_threshold <= 1.0:
  293  
  294              raise ValueError(
  295                  "Invalid IoU threshold"
  296              )
  297  
  298          if self.max_detections <= 0:
  299  
  300              raise ValueError(
  301                  "Invalid maximum detections"
  302              )
  303  
  304          if (
  305              not math.isfinite(self.max_processing_hz)
  306              or self.max_processing_hz <= 0.0
  307          ):
  308  
  309              raise ValueError(
  310                  "Invalid maximum processing rate"
  311              )
  312  
  313          if (
  314              not math.isfinite(self.log_interval_seconds)
  315              or self.log_interval_seconds <= 0.0
  316          ):
  317  
  318              raise ValueError(
  319                  "Invalid logging interval"
  320              )
  321  
  322          if not Path(
  323              self.model_path
  324          ).expanduser().is_file():
  325  
  326              raise FileNotFoundError(
  327                  self.model_path
  328              )
  329  
  330      def image_callback(self, message):
  331          """Store only the newest waiting camera frame."""
  332  
  333          with self.condition:
  334  
  335              if not self.running:
  336                  return
  337  
  338              self.received_frames += 1
  339  
  340              if self.latest_frame is not None:
  341  
  342                  self.replaced_frames += 1
  343  
  344              self.latest_frame = message
  345  
  346              self.condition.notify()
  347  
  348      def worker_main(self):
  349          """Initialize the model and process camera frames."""
  350  
  351          try:
  352  
  353              self.get_logger().info(
  354                  "Initializing YOLO engine"
  355              )
  356  
  357              engine = YOLOEngine(
  358                  model_path=self.model_path,
  359                  device=self.device,
  360                  image_size=self.image_size,
  361                  min_confidence=self.min_confidence,
  362                  iou_threshold=self.iou_threshold,
  363                  max_detections=self.max_detections,
  364                  half_precision=self.half_precision,
  365              )
  366  
  367              warmup_image = np.zeros(
  368                  (480, 640, 3),
  369                  dtype=np.uint8,
  370              )
  371  
  372              for _ in range(3):
  373  
  374                  with self.condition:
  375  
  376                      if not self.running:
  377                          return
  378  
  379                  engine.detect(warmup_image)
  380  
  381              self.get_logger().info(
  382                  "YOLO engine ready"
  383              )
  384  
  385              self.get_logger().info(
  386                  "Inference precision: "
  387                  + (
  388                      "FP16"
  389                      if engine.half_precision
  390                      else "FP32"
  391                  )
  392              )
  393  
  394          except Exception as error:
  395  
  396              self.get_logger().error(
  397                  f"YOLO initialization failed: {error!r}"
  398              )
  399  
  400              with self.condition:
  401  
  402                  self.worker_error = error
  403  
  404                  self.running = False
  405  
  406                  self.condition.notify_all()
  407  
  408              return
  409  
  410          next_start = time.monotonic()
  411  
  412          while True:
  413  
  414              with self.condition:
  415  
  416                  while self.running:
  417  
  418                      if self.latest_frame is None:
  419  
  420                          self.condition.wait()
  421  
  422                          continue
  423  
  424                      remaining = (
  425                          next_start - time.monotonic()
  426                      )
  427  
  428                      if remaining > 0:
  429  
  430                          self.condition.wait(
  431                              timeout=remaining
  432                          )
  433  
  434                          continue
  435  
  436                      break
  437  
  438                  if not self.running:
  439                      break
  440  
  441                  message = self.latest_frame
  442  
  443                  self.latest_frame = None
  444  
  445              now = time.monotonic()
  446  
  447              next_start = max(
  448                  next_start + self.processing_period,
  449                  now + self.processing_period * 0.5,
  450              )
  451  
  452              try:
  453  
  454                  self.process_frame(
  455                      engine,
  456                      message,
  457                  )
  458  
  459              except Exception as error:
  460  
  461                  with self.condition:
  462  
  463                      self.failed_frames += 1
  464  
  465                  if rclpy.ok():
  466  
  467                      self.get_logger().error(
  468                          f"YOLO frame failed: {error!r}"
  469                      )
  470  
  471              self.log_statistics()
  472  
  473      def process_frame(self, engine, message):
  474          """Convert, detect and publish a single frame."""
  475  
  476          start = time.perf_counter()
  477  
  478          stamp_ns = (
  479              message.header.stamp.sec
  480              * 1_000_000_000
  481              + message.header.stamp.nanosec
  482          )
  483  
  484          frame_age = (
  485              self.get_clock().now().nanoseconds
  486              - stamp_ns
  487          ) / 1_000_000_000
  488  
  489          if (
  490              stamp_ns <= 0
  491              or not (
  492                  0 <= message.header.stamp.nanosec
  493                  < 1_000_000_000
  494              )
  495              or frame_age * 1000
  496              < -self.future_stamp_tolerance_ms
  497          ):
  498  
  499              with self.condition:
  500  
  501                  self.invalid_timestamps += 1
  502  
  503              return
  504  
  505          if frame_age * 1000 > self.max_frame_age_ms:
  506  
  507              with self.condition:
  508  
  509                  self.stale_frames += 1
  510  
  511              return
  512  
  513          frame_age = max(0.0, frame_age)
  514  
  515          image = self.bridge.imgmsg_to_cv2(
  516              message,
  517              desired_encoding="bgr8",
  518          )
  519  
  520          frame_hash = None
  521  
  522          if self.skip_duplicates:
  523  
  524              hasher = hashlib.blake2b(
  525                  digest_size=16
  526              )
  527  
  528              hasher.update(
  529                  str(image.shape).encode("ascii")
  530              )
  531  
  532              hasher.update(
  533                  image.tobytes()
  534              )
  535  
  536              frame_hash = hasher.digest()
  537  
  538              if frame_hash == self.last_frame_hash:
  539  
  540                  with self.condition:
  541  
  542                      self.skipped_frames += 1
  543  
  544                  return
  545  
  546          result, raw_result = engine.detect(image)
  547  
  548          processing_seconds = (
  549              time.perf_counter() - start
  550          )
  551  
  552          result_latency = (
  553              self.get_clock().now().nanoseconds
  554              - stamp_ns
  555          ) / 1_000_000_000
  556  
  557          if result_latency < 0:
  558  
  559              with self.condition:
  560  
  561                  self.invalid_timestamps += 1
  562  
  563              return
  564  
  565          if result_latency * 1000 > self.max_result_age_ms:
  566  
  567              with self.condition:
  568  
  569                  self.stale_results += 1
  570  
  571              return
  572  
  573          payload = {
  574              "frame_id": message.header.frame_id,
  575              "stamp": {
  576                  "sec": message.header.stamp.sec,
  577                  "nanosec": message.header.stamp.nanosec,
  578              },
  579              **result,
  580              "frame_age_seconds": frame_age,
  581              "processing_seconds": processing_seconds,
  582              "result_latency_seconds": result_latency,
  583          }
  584  
  585          output = String()
  586  
  587          output.data = json.dumps(
  588              payload,
  589              ensure_ascii=False,
  590              allow_nan=False,
  591          )
  592  
  593          with self.condition:
  594  
  595              if not self.running or not rclpy.ok():
  596  
  597                  self.discarded_frames += 1
  598  
  599                  return
  600  
  601              publication_age_ms = (
  602                  self.get_clock().now().nanoseconds
  603                  - stamp_ns
  604              ) / 1_000_000
  605  
  606              if publication_age_ms < 0:
  607  
  608                  self.invalid_timestamps += 1
  609  
  610                  return
  611  
  612              if publication_age_ms > self.max_result_age_ms:
  613  
  614                  self.stale_results += 1
  615  
  616                  return
  617  
  618              self.result_publisher.publish(output)
  619  
  620              self.last_frame_hash = frame_hash
  621  
  622              self.processed_frames += 1
  623  
  624              self.total_processing_seconds += (
  625                  processing_seconds
  626              )
  627  
  628          if self.annotated_publisher is not None:
  629  
  630              try:
  631  
  632                  annotated = engine.annotate(
  633                      raw_result
  634                  )
  635  
  636                  annotated_message = (
  637                      self.bridge.cv2_to_imgmsg(
  638                          annotated,
  639                          encoding="bgr8",
  640                      )
  641                  )
  642  
  643                  annotated_message.header = (
  644                      message.header
  645                  )
  646  
  647                  with self.condition:
  648  
  649                      if self.running and rclpy.ok():
  650  
  651                          self.annotated_publisher.publish(
  652                              annotated_message
  653                          )
  654  
  655              except Exception as error:
  656  
  657                  with self.condition:
  658  
  659                      self.annotation_failures += 1
  660  
  661                  if rclpy.ok():
  662  
  663                      self.get_logger().error(
  664                          f"Annotation failed: {error!r}"
  665                      )
  666  
  667      def statistics(self):
  668  
  669          with self.condition:
  670  
  671              processed = self.processed_frames
  672  
  673              average = (
  674                  self.total_processing_seconds
  675                  / processed
  676                  if processed
  677                  else 0.0
  678              )
  679  
  680              return {
  681                  "received": self.received_frames,
  682                  "replaced": self.replaced_frames,
  683                  "processed": processed,
  684                  "skipped": self.skipped_frames,
  685                  "failed": self.failed_frames,
  686                  "discarded": self.discarded_frames,
  687                  "stale_frames": self.stale_frames,
  688                  "stale_results": self.stale_results,
  689                  "invalid_timestamps": self.invalid_timestamps,
  690                  "annotation_failures": (
  691                      self.annotation_failures
  692                  ),
  693                  "average_processing_ms": (
  694                      average * 1000
  695                  ),
  696              }
  697  
  698      def log_statistics(self, force=False):
  699  
  700          now = time.monotonic()
  701  
  702          if (
  703              not force
  704              and now - self.last_log_time
  705              < self.log_interval_seconds
  706          ):
  707  
  708              return
  709  
  710          self.last_log_time = now
  711  
  712          stats = self.statistics()
  713  
  714          if rclpy.ok():
  715  
  716              self.get_logger().info(
  717                  f"Received={stats['received']} | "
  718                  f"Processed={stats['processed']} | "
  719                  f"Replaced={stats['replaced']} | "
  720                  f"Skipped={stats['skipped']} | "
  721                  f"Failed={stats['failed']} | "
  722                  f"Discarded={stats['discarded']} | "
  723                  f"Annotation failures="
  724                  f"{stats['annotation_failures']} | "
  725                  f"Stale frames={stats['stale_frames']} | "
  726                  f"Stale results={stats['stale_results']} | "
  727                  f"Invalid stamps={stats['invalid_timestamps']} | "
  728                  f"Average processing="
  729                  f"{stats['average_processing_ms']:.2f} ms"
  730              )
  731  
  732      def stop(self):
  733          """Stop accepting frames and join the worker."""
  734  
  735          with self.condition:
  736  
  737              self.running = False
  738  
  739              if self.latest_frame is not None:
  740  
  741                  self.discarded_frames += 1
  742  
  743                  self.latest_frame = None
  744  
  745              self.condition.notify_all()
  746  
  747          if self.worker.is_alive():
  748  
  749              self.worker.join()
  750  
  751          stats = self.statistics()
  752  
  753          print(
  754              "YOLO shutdown statistics: "
  755              + json.dumps(stats, allow_nan=False),
  756              flush=True,
  757          )
  758  
  759          print(
  760              "[PASS] YOLO worker stopped",
  761              flush=True,
  762          )
  763  
  764  
  765  def main(args=None):
  766  
  767      rclpy.init(args=args)
  768  
  769      node = None
  770  
  771      exit_code = 0
  772  
  773      try:
  774  
  775          node = YOLONode()
  776  
  777          while rclpy.ok():
  778  
  779              with node.condition:
  780  
  781                  worker_error = node.worker_error
  782  
  783              if worker_error is not None:
  784  
  785                  exit_code = 1
  786  
  787                  break
  788  
  789              rclpy.spin_once(
  790                  node,
  791                  timeout_sec=0.2,
  792              )
  793  
  794      except (
  795          KeyboardInterrupt,
  796          ExternalShutdownException,
  797      ):
  798  
  799          pass
  800  
  801      except Exception as error:
  802  
  803          print(
  804              f"[FAIL] YOLO node: {error!r}",
  805              flush=True,
  806          )
  807  
  808          exit_code = 1
  809  
  810      finally:
  811  
  812          if node is not None:
  813  
  814              node.stop()
  815  
  816              if node.worker_error is not None:
  817  
  818                  exit_code = 1
  819  
  820              node.destroy_node()
  821  
  822          if rclpy.ok():
  823  
  824              rclpy.shutdown()
  825  
  826      return exit_code
  827  
  828  
  829  if __name__ == "__main__":
  830      raise SystemExit(main())
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Production ROS 2 YOLO object detection node.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | import hashlib | Python import | import hashlib | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 | import json | Python import | import json | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 | import math | Python import | import math | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | import threading | Python import | import threading | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | import numpy as np | Python import | import numpy as np | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 | import rclpy | Python import | import rclpy | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | from cv_bridge import CvBridge | Python import | from cv_bridge import CvBridge | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 | from rclpy.executors import ExternalShutdownException | Python import | from rclpy.executors import ExternalShutdownException | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 | from rclpy.node import Node | Python import | from rclpy.node import Node | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 | from rclpy.qos import ( | Python import | from rclpy.qos import QoSProfile, HistoryPolicy, ReliabilityPolicy, DurabilityPolicy | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 | QoSProfile, | Statement / continuation | Contributes QoSProfile, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | HistoryPolicy, | Statement / continuation | Contributes HistoryPolicy, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | ReliabilityPolicy, | Statement / continuation | Contributes ReliabilityPolicy, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | DurabilityPolicy, | Statement / continuation | Contributes DurabilityPolicy, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 23 | from sensor_msgs.msg import Image | Python import | from sensor_msgs.msg import Image | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 24 | from std_msgs.msg import String | Python import | from std_msgs.msg import String | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | from booster_t2_perception.paths import yolo_model | Python import | from booster_t2_perception.paths import yolo_model | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 27 | from booster_t2_perception.yolo_engine import YOLOEngine | Python import | from booster_t2_perception.yolo_engine import YOLOEngine | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | class YOLONode(Node): | Class definition | Binds YOLONode with bases Node. | Class body is evaluated when the definition is reached. | YOLONode |
| 31 | """Run YOLO inference using a latest-frame worker.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | def __init__(self): | Function definition | Binds __init__ with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | super().__init__("yolo_node") | Function or method call | Applies super().__init__ to 'yolo_node'. | Runs when YOLONode.__init__ reaches the expression. | super().__init__ |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | default_model = str(yolo_model()) | Assignment / annotation | Updates default_model from str(yolo_model()). | Evaluated in YOLONode.__init__; state changes may affect later calls. | default_model |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | defaults = { | Assignment / annotation | Updates defaults from {'image_topic': '/camera/image_raw', 'result_topic': '/yolo/results', 'annotated_image_topic': '/yolo/image', 'model_path': default_model, 'device': 'cuda:0', …. | Evaluated in YOLONode.__init__; state changes may affect later calls. | defaults |
| 40 | "image_topic": "/camera/image_raw", | Statement / continuation | Contributes "image_topic": "/camera/image_raw", to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 41 | "result_topic": "/yolo/results", | Statement / continuation | Contributes "result_topic": "/yolo/results", to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 42 | "annotated_image_topic": "/yolo/image", | Statement / continuation | Contributes "annotated_image_topic": "/yolo/image", to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 43 | "model_path": default_model, | Statement / continuation | Contributes "model_path": default_model, to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 44 | "device": "cuda:0", | Statement / continuation | Contributes "device": "cuda:0", to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 45 | "image_size": 640, | Statement / continuation | Contributes "image_size": 640, to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 46 | "half_precision": True, | Statement / continuation | Contributes "half_precision": True, to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 47 | "max_frame_age_ms": 150.0, | Statement / continuation | Contributes "max_frame_age_ms": 150.0, to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 48 | "max_result_age_ms": 200.0, | Statement / continuation | Contributes "max_result_age_ms": 200.0, to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 49 | "future_stamp_tolerance_ms": 50.0, | Statement / continuation | Contributes "future_stamp_tolerance_ms": 50.0, to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 50 | "min_confidence": 0.25, | Statement / continuation | Contributes "min_confidence": 0.25, to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 51 | "iou_threshold": 0.45, | Statement / continuation | Contributes "iou_threshold": 0.45, to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 52 | "max_detections": 100, | Statement / continuation | Contributes "max_detections": 100, to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 53 | "max_processing_hz": 10.0, | Statement / continuation | Contributes "max_processing_hz": 10.0, to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 54 | "publish_annotated_image": True, | Statement / continuation | Contributes "publish_annotated_image": True, to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 55 | "skip_duplicates": False, | Statement / continuation | Contributes "skip_duplicates": False, to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 56 | "log_interval_seconds": 5.0, | Statement / continuation | Contributes "log_interval_seconds": 5.0, to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 57 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | for name, value in defaults.items(): | Iteration | Binds (name, value) for members of defaults.items(). | Repeats the enclosed operations in YOLONode.__init__. | Loop body |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | self.declare_parameter(name, value) | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | name, value. Runs in YOLONode.__init__. | self.declare_parameter |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 | self.image_topic = self.parameter( | Assignment / annotation | Updates self.image_topic from self.parameter('image_topic'). | Evaluated in YOLONode.__init__; state changes may affect later calls. | self.image_topic |
| 64 | "image_topic" | Statement / continuation | Contributes "image_topic" to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 65 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | self.result_topic = self.parameter( | Assignment / annotation | Updates self.result_topic from self.parameter('result_topic'). | Evaluated in YOLONode.__init__; state changes may affect later calls. | self.result_topic |
| 68 | "result_topic" | Statement / continuation | Contributes "result_topic" to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 69 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | self.annotated_image_topic = self.parameter( | Assignment / annotation | Updates self.annotated_image_topic from self.parameter('annotated_image_topic'). | Evaluated in YOLONode.__init__; state changes may affect later calls. | self.annotated_image_topic |
| 72 | "annotated_image_topic" | Statement / continuation | Contributes "annotated_image_topic" to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 73 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 | self.model_path = self.parameter( | Assignment / annotation | Updates self.model_path from self.parameter('model_path'). | Evaluated in YOLONode.__init__; state changes may affect later calls. | self.model_path |
| 76 | "model_path" | Statement / continuation | Contributes "model_path" to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 77 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | self.device = self.parameter( | Assignment / annotation | Updates self.device from self.parameter('device'). | Evaluated in YOLONode.__init__; state changes may affect later calls. | self.device |
| 80 | "device" | Statement / continuation | Contributes "device" to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 81 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 | self.image_size = self.parameter( | Assignment / annotation | Updates self.image_size from self.parameter('image_size'). | Evaluated in YOLONode.__init__; state changes may affect later calls. | self.image_size |
| 84 | "image_size" | Statement / continuation | Contributes "image_size" to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 85 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 | self.min_confidence = self.parameter( | Assignment / annotation | Updates self.min_confidence from self.parameter('min_confidence'). | Evaluated in YOLONode.__init__; state changes may affect later calls. | self.min_confidence |
| 88 | "min_confidence" | Statement / continuation | Contributes "min_confidence" to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 89 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 90 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 91 | self.iou_threshold = self.parameter( | Assignment / annotation | Updates self.iou_threshold from self.parameter('iou_threshold'). | Evaluated in YOLONode.__init__; state changes may affect later calls. | self.iou_threshold |
| 92 | "iou_threshold" | Statement / continuation | Contributes "iou_threshold" to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 93 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 94 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 95 | self.max_detections = self.parameter( | Assignment / annotation | Updates self.max_detections from self.parameter('max_detections'). | Evaluated in YOLONode.__init__; state changes may affect later calls. | self.max_detections |
| 96 | "max_detections" | Statement / continuation | Contributes "max_detections" to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 97 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 98 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 99 | self.max_processing_hz = self.parameter( | Assignment / annotation | Updates self.max_processing_hz from self.parameter('max_processing_hz'). | Evaluated in YOLONode.__init__; state changes may affect later calls. | self.max_processing_hz |
| 100 | "max_processing_hz" | Statement / continuation | Contributes "max_processing_hz" to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 101 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 102 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 103 | self.publish_annotated_image = self.parameter( | Assignment / annotation | Updates self.publish_annotated_image from self.parameter('publish_annotated_image'). | Evaluated in YOLONode.__init__; state changes may affect later calls. | self.publish_annotated_image |
| 104 | "publish_annotated_image" | Statement / continuation | Contributes "publish_annotated_image" to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 105 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 106 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 107 | self.skip_duplicates = self.parameter( | Assignment / annotation | Updates self.skip_duplicates from self.parameter('skip_duplicates'). | Evaluated in YOLONode.__init__; state changes may affect later calls. | self.skip_duplicates |
| 108 | "skip_duplicates" | Statement / continuation | Contributes "skip_duplicates" to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 109 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 110 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 111 | self.log_interval_seconds = self.parameter( | Assignment / annotation | Updates self.log_interval_seconds from self.parameter('log_interval_seconds'). | Evaluated in YOLONode.__init__; state changes may affect later calls. | self.log_interval_seconds |
| 112 | "log_interval_seconds" | Statement / continuation | Contributes "log_interval_seconds" to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 113 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 114 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 115 | self.half_precision = self.parameter( | Assignment / annotation | Updates self.half_precision from self.parameter('half_precision'). | Evaluated in YOLONode.__init__; state changes may affect later calls. | self.half_precision |
| 116 | "half_precision" | Statement / continuation | Contributes "half_precision" to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 117 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 118 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 119 | self.max_frame_age_ms = self.parameter( | Assignment / annotation | Updates self.max_frame_age_ms from self.parameter('max_frame_age_ms'). | Evaluated in YOLONode.__init__; state changes may affect later calls. | self.max_frame_age_ms |
| 120 | "max_frame_age_ms" | Statement / continuation | Contributes "max_frame_age_ms" to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 121 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 122 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 123 | self.max_result_age_ms = self.parameter( | Assignment / annotation | Updates self.max_result_age_ms from self.parameter('max_result_age_ms'). | Evaluated in YOLONode.__init__; state changes may affect later calls. | self.max_result_age_ms |
| 124 | "max_result_age_ms" | Statement / continuation | Contributes "max_result_age_ms" to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 125 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 126 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 127 | self.future_stamp_tolerance_ms = self.parameter( | Assignment / annotation | Updates self.future_stamp_tolerance_ms from self.parameter('future_stamp_tolerance_ms'). | Evaluated in YOLONode.__init__; state changes may affect later calls. | self.future_stamp_tolerance_ms |
| 128 | "future_stamp_tolerance_ms" | Statement / continuation | Contributes "future_stamp_tolerance_ms" to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 129 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 130 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 131 | self.validate_parameters() | Function or method call | Applies self.validate_parameters to the configured arguments. | Runs when YOLONode.__init__ reaches the expression. | self.validate_parameters |
| 132 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 133 | self.processing_period = ( | Assignment / annotation | Updates self.processing_period from 1.0 / self.max_processing_hz. | Evaluated in YOLONode.__init__; state changes may affect later calls. | self.processing_period |
| 134 | 1.0 / self.max_processing_hz | Statement / continuation | Contributes 1.0 / self.max_processing_hz to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 135 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 136 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 137 | self.bridge = CvBridge() | Assignment / annotation | Updates self.bridge from CvBridge(). | Evaluated in YOLONode.__init__; state changes may affect later calls. | self.bridge |
| 138 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 139 | self.condition = threading.Condition() | Assignment / annotation | Updates self.condition from threading.Condition(). | Evaluated in YOLONode.__init__; state changes may affect later calls. | self.condition |
| 140 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 141 | self.latest_frame = None | Assignment / annotation | Updates self.latest_frame from None. | Evaluated in YOLONode.__init__; state changes may affect later calls. | self.latest_frame |
| 142 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 143 | self.running = True | Assignment / annotation | Updates self.running from True. | Evaluated in YOLONode.__init__; state changes may affect later calls. | self.running |
| 144 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 145 | self.worker_error = None | Assignment / annotation | Updates self.worker_error from None. | Evaluated in YOLONode.__init__; state changes may affect later calls. | self.worker_error |
| 146 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 147 | self.last_frame_hash = None | Assignment / annotation | Updates self.last_frame_hash from None. | Evaluated in YOLONode.__init__; state changes may affect later calls. | self.last_frame_hash |
| 148 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 149 | self.received_frames = 0 | Assignment / annotation | Updates self.received_frames from 0. | Evaluated in YOLONode.__init__; state changes may affect later calls. | self.received_frames |
| 150 | self.replaced_frames = 0 | Assignment / annotation | Updates self.replaced_frames from 0. | Evaluated in YOLONode.__init__; state changes may affect later calls. | self.replaced_frames |
| 151 | self.processed_frames = 0 | Assignment / annotation | Updates self.processed_frames from 0. | Evaluated in YOLONode.__init__; state changes may affect later calls. | self.processed_frames |
| 152 | self.skipped_frames = 0 | Assignment / annotation | Updates self.skipped_frames from 0. | Evaluated in YOLONode.__init__; state changes may affect later calls. | self.skipped_frames |
| 153 | self.failed_frames = 0 | Assignment / annotation | Updates self.failed_frames from 0. | Evaluated in YOLONode.__init__; state changes may affect later calls. | self.failed_frames |
| 154 | self.annotation_failures = 0 | Assignment / annotation | Updates self.annotation_failures from 0. | Evaluated in YOLONode.__init__; state changes may affect later calls. | self.annotation_failures |
| 155 | self.discarded_frames = 0 | Assignment / annotation | Updates self.discarded_frames from 0. | Evaluated in YOLONode.__init__; state changes may affect later calls. | self.discarded_frames |
| 156 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 157 | self.stale_frames = 0 | Assignment / annotation | Updates self.stale_frames from 0. | Evaluated in YOLONode.__init__; state changes may affect later calls. | self.stale_frames |
| 158 | self.stale_results = 0 | Assignment / annotation | Updates self.stale_results from 0. | Evaluated in YOLONode.__init__; state changes may affect later calls. | self.stale_results |
| 159 | self.invalid_timestamps = 0 | Assignment / annotation | Updates self.invalid_timestamps from 0. | Evaluated in YOLONode.__init__; state changes may affect later calls. | self.invalid_timestamps |
| 160 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 161 | self.total_processing_seconds = 0.0 | Assignment / annotation | Updates self.total_processing_seconds from 0.0. | Evaluated in YOLONode.__init__; state changes may affect later calls. | self.total_processing_seconds |
| 162 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 163 | self.last_log_time = time.monotonic() | Assignment / annotation | Updates self.last_log_time from time.monotonic(). | Evaluated in YOLONode.__init__; state changes may affect later calls. | self.last_log_time |
| 164 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 165 | sensor_qos = QoSProfile( | Assignment / annotation | Updates sensor_qos from QoSProfile(history=HistoryPolicy.KEEP_LAST, depth=1, reliability=ReliabilityPolicy.BEST_EFFORT, durability=DurabilityPolicy.VOLATILE). | Evaluated in YOLONode.__init__; state changes may affect later calls. | sensor_qos |
| 166 | history=HistoryPolicy.KEEP_LAST, | Statement / continuation | Contributes history=HistoryPolicy.KEEP_LAST, to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 167 | depth=1, | Statement / continuation | Contributes depth=1, to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 168 | reliability=ReliabilityPolicy.BEST_EFFORT, | Statement / continuation | Contributes reliability=ReliabilityPolicy.BEST_EFFORT, to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 169 | durability=DurabilityPolicy.VOLATILE, | Statement / continuation | Contributes durability=DurabilityPolicy.VOLATILE, to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 170 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 171 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 172 | self.result_publisher = self.create_publisher( | Publisher registration | Registers a writer with the selected message type, topic and QoS. Messages are sent by a separate publish call. | String, self.result_topic, 10. Runs in YOLONode.__init__. | self.create_publisher |
| 173 | String, | Statement / continuation | Contributes String, to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 174 | self.result_topic, | Statement / continuation | Contributes self.result_topic, to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 175 | 10, | Statement / continuation | Contributes 10, to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 176 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 177 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 178 | self.annotated_publisher = None | Assignment / annotation | Updates self.annotated_publisher from None. | Evaluated in YOLONode.__init__; state changes may affect later calls. | self.annotated_publisher |
| 179 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 180 | if self.publish_annotated_image: | Conditional | Checks self.publish_annotated_image. | Only the matching branch executes in YOLONode.__init__. | Branch body |
| 181 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 182 | self.annotated_publisher = ( | Assignment / annotation | Updates self.annotated_publisher from self.create_publisher(Image, self.annotated_image_topic, sensor_qos). | Evaluated in YOLONode.__init__; state changes may affect later calls. | self.annotated_publisher |
| 183 | self.create_publisher( | Publisher registration | Registers a writer with the selected message type, topic and QoS. Messages are sent by a separate publish call. | Image, self.annotated_image_topic, sensor_qos. Runs in YOLONode.__init__. | self.create_publisher |
| 184 | Image, | Statement / continuation | Contributes Image, to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 185 | self.annotated_image_topic, | Statement / continuation | Contributes self.annotated_image_topic, to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 186 | sensor_qos, | Statement / continuation | Contributes sensor_qos, to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 187 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 188 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 189 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 190 | self.image_subscription = ( | Assignment / annotation | Updates self.image_subscription from self.create_subscription(Image, self.image_topic, self.image_callback, sensor_qos). | Evaluated in YOLONode.__init__; state changes may affect later calls. | self.image_subscription |
| 191 | self.create_subscription( | Subscription registration | Registers a reader and hands compatible received messages to the configured callback. | Image, self.image_topic, self.image_callback, sensor_qos. Runs in YOLONode.__init__. | self.create_subscription |
| 192 | Image, | Statement / continuation | Contributes Image, to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 193 | self.image_topic, | Statement / continuation | Contributes self.image_topic, to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 194 | self.image_callback, | Statement / continuation | Contributes self.image_callback, to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 195 | sensor_qos, | Statement / continuation | Contributes sensor_qos, to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 196 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 197 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 198 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 199 | self.worker = threading.Thread( | Assignment / annotation | Updates self.worker from threading.Thread(target=self.worker_main, name='yolo_inference_worker', daemon=False). | Evaluated in YOLONode.__init__; state changes may affect later calls. | self.worker |
| 200 | target=self.worker_main, | Statement / continuation | Contributes target=self.worker_main, to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 201 | name="yolo_inference_worker", | Statement / continuation | Contributes name="yolo_inference_worker", to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 202 | daemon=False, | Statement / continuation | Contributes daemon=False, to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 203 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 204 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 205 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to f'Camera topic: {self.image_topic}'. | Runs when YOLONode.__init__ reaches the expression. | self.get_logger().info |
| 206 | f"Camera topic: {self.image_topic}" | Statement / continuation | Contributes f"Camera topic: {self.image_topic}" to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 207 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 208 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 209 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to f'Result topic: {self.result_topic}'. | Runs when YOLONode.__init__ reaches the expression. | self.get_logger().info |
| 210 | f"Result topic: {self.result_topic}" | Statement / continuation | Contributes f"Result topic: {self.result_topic}" to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 211 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 212 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 213 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to f'Requested device: {self.device}'. | Runs when YOLONode.__init__ reaches the expression. | self.get_logger().info |
| 214 | f"Requested device: {self.device}" | Statement / continuation | Contributes f"Requested device: {self.device}" to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 215 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 216 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 217 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to f'Maximum processing rate: {self.max_processing_hz:.2f} Hz'. | Runs when YOLONode.__init__ reaches the expression. | self.get_logger().info |
| 218 | f"Maximum processing rate: " | Statement / continuation | Contributes f"Maximum processing rate: " to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 219 | f"{self.max_processing_hz:.2f} Hz" | Statement / continuation | Contributes f"{self.max_processing_hz:.2f} Hz" to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 220 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 221 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 222 | self.worker.start() | Function or method call | Applies self.worker.start to the configured arguments. | Runs when YOLONode.__init__ reaches the expression. | self.worker.start |
| 223 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 224 | def parameter(self, name): | Function definition | Binds parameter with arguments self, name . | Defines the callable during module or class initialization; body runs on invocation. | parameter |
| 225 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 226 | return self.get_parameter(name).value | ROS parameter lookup | Reads the current configured value. | name. Runs in YOLONode.parameter. | self.get_parameter |
| 227 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 228 | def validate_parameters(self): | Function definition | Binds validate_parameters with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | validate_parameters |
| 229 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 230 | for value in ( | Iteration | Binds value for members of (self.max_frame_age_ms, self.max_result_age_ms, self.future_stamp_tolerance_ms). | Repeats the enclosed operations in YOLONode.validate_parameters. | Loop body |
| 231 | self.max_frame_age_ms, | Statement / continuation | Contributes self.max_frame_age_ms, to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.validate_parameters; effects depend on adjacent lines. | Enclosing construct |
| 232 | self.max_result_age_ms, | Statement / continuation | Contributes self.max_result_age_ms, to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.validate_parameters; effects depend on adjacent lines. | Enclosing construct |
| 233 | self.future_stamp_tolerance_ms, | Statement / continuation | Contributes self.future_stamp_tolerance_ms, to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.validate_parameters; effects depend on adjacent lines. | Enclosing construct |
| 234 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.validate_parameters; effects depend on adjacent lines. | Enclosing construct |
| 235 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 236 | if not math.isfinite(value) or value &lt;= 0: | Conditional | Checks not math.isfinite(value) or value &lt;= 0. | Only the matching branch executes in YOLONode.validate_parameters. | Branch body |
| 237 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 238 | raise ValueError( | Exception | Raises ValueError('Invalid timestamp limit'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 239 | "Invalid timestamp limit" | Statement / continuation | Contributes "Invalid timestamp limit" to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.validate_parameters; effects depend on adjacent lines. | Enclosing construct |
| 240 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 241 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 242 | if self.max_result_age_ms &lt; self.max_frame_age_ms: | Conditional | Checks self.max_result_age_ms &lt; self.max_frame_age_ms. | Only the matching branch executes in YOLONode.validate_parameters. | Branch body |
| 243 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 244 | raise ValueError( | Exception | Raises ValueError('Result age limit is too small'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 245 | "Result age limit is too small" | Statement / continuation | Contributes "Result age limit is too small" to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.validate_parameters; effects depend on adjacent lines. | Enclosing construct |
| 246 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 247 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 248 | topics = ( | Assignment / annotation | Updates topics from (self.image_topic, self.result_topic, self.annotated_image_topic). | Evaluated in YOLONode.validate_parameters; state changes may affect later calls. | topics |
| 249 | self.image_topic, | Statement / continuation | Contributes self.image_topic, to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.validate_parameters; effects depend on adjacent lines. | Enclosing construct |
| 250 | self.result_topic, | Statement / continuation | Contributes self.result_topic, to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.validate_parameters; effects depend on adjacent lines. | Enclosing construct |
| 251 | self.annotated_image_topic, | Statement / continuation | Contributes self.annotated_image_topic, to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.validate_parameters; effects depend on adjacent lines. | Enclosing construct |
| 252 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 253 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 254 | if not all( | Conditional | Checks not all((isinstance(topic, str) and topic.startswith('/') for topic in topics)). | Only the matching branch executes in YOLONode.validate_parameters. | Branch body |
| 255 | isinstance(topic, str) | Function or method call | Applies isinstance to topic, str. | Runs when YOLONode.validate_parameters reaches the expression. | isinstance |
| 256 | and topic.startswith("/") | Function or method call | Applies topic.startswith to '/'. | Runs when YOLONode.validate_parameters reaches the expression. | topic.startswith |
| 257 | for topic in topics | Statement / continuation | Contributes for topic in topics to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.validate_parameters; effects depend on adjacent lines. | Enclosing construct |
| 258 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.validate_parameters; effects depend on adjacent lines. | Enclosing construct |
| 259 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 260 | raise ValueError( | Exception | Raises ValueError('Expected absolute ROS topic names'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 261 | "Expected absolute ROS topic names" | Statement / continuation | Contributes "Expected absolute ROS topic names" to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.validate_parameters; effects depend on adjacent lines. | Enclosing construct |
| 262 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 263 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 264 | if len(set(topics)) != len(topics): | Conditional | Checks len(set(topics)) != len(topics). | Only the matching branch executes in YOLONode.validate_parameters. | Branch body |
| 265 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 266 | raise ValueError( | Exception | Raises ValueError('ROS topic names must be distinct'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 267 | "ROS topic names must be distinct" | Statement / continuation | Contributes "ROS topic names must be distinct" to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.validate_parameters; effects depend on adjacent lines. | Enclosing construct |
| 268 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 269 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 270 | if self.device not in ("cpu", "cuda:0"): | Conditional | Checks self.device not in ('cpu', 'cuda:0'). | Only the matching branch executes in YOLONode.validate_parameters. | Branch body |
| 271 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 272 | raise ValueError( | Exception | Raises ValueError('Supported devices: cpu, cuda:0'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 273 | "Supported devices: cpu, cuda:0" | Statement / continuation | Contributes "Supported devices: cpu, cuda:0" to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.validate_parameters; effects depend on adjacent lines. | Enclosing construct |
| 274 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 275 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 276 | if ( | Conditional | Checks self.image_size &lt;= 0 or self.image_size % 32 != 0. | Only the matching branch executes in YOLONode.validate_parameters. | Branch body |
| 277 | self.image_size &lt;= 0 | Statement / continuation | Contributes self.image_size &lt;= 0 to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.validate_parameters; effects depend on adjacent lines. | Enclosing construct |
| 278 | or self.image_size % 32 != 0 | Statement / continuation | Contributes or self.image_size % 32 != 0 to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.validate_parameters; effects depend on adjacent lines. | Enclosing construct |
| 279 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.validate_parameters; effects depend on adjacent lines. | Enclosing construct |
| 280 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 281 | raise ValueError( | Exception | Raises ValueError('Image size must be positive and divisible by 32'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 282 | "Image size must be positive " | Statement / continuation | Contributes "Image size must be positive " to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.validate_parameters; effects depend on adjacent lines. | Enclosing construct |
| 283 | "and divisible by 32" | Statement / continuation | Contributes "and divisible by 32" to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.validate_parameters; effects depend on adjacent lines. | Enclosing construct |
| 284 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 285 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 286 | if not 0.0 &lt;= self.min_confidence &lt;= 1.0: | Conditional | Checks not 0.0 &lt;= self.min_confidence &lt;= 1.0. | Only the matching branch executes in YOLONode.validate_parameters. | Branch body |
| 287 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 288 | raise ValueError( | Exception | Raises ValueError('Invalid confidence threshold'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 289 | "Invalid confidence threshold" | Statement / continuation | Contributes "Invalid confidence threshold" to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.validate_parameters; effects depend on adjacent lines. | Enclosing construct |
| 290 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 291 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 292 | if not 0.0 &lt;= self.iou_threshold &lt;= 1.0: | Conditional | Checks not 0.0 &lt;= self.iou_threshold &lt;= 1.0. | Only the matching branch executes in YOLONode.validate_parameters. | Branch body |
| 293 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 294 | raise ValueError( | Exception | Raises ValueError('Invalid IoU threshold'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 295 | "Invalid IoU threshold" | Statement / continuation | Contributes "Invalid IoU threshold" to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.validate_parameters; effects depend on adjacent lines. | Enclosing construct |
| 296 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 297 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 298 | if self.max_detections &lt;= 0: | Conditional | Checks self.max_detections &lt;= 0. | Only the matching branch executes in YOLONode.validate_parameters. | Branch body |
| 299 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 300 | raise ValueError( | Exception | Raises ValueError('Invalid maximum detections'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 301 | "Invalid maximum detections" | Statement / continuation | Contributes "Invalid maximum detections" to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.validate_parameters; effects depend on adjacent lines. | Enclosing construct |
| 302 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 303 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 304 | if ( | Conditional | Checks not math.isfinite(self.max_processing_hz) or self.max_processing_hz &lt;= 0.0. | Only the matching branch executes in YOLONode.validate_parameters. | Branch body |
| 305 | not math.isfinite(self.max_processing_hz) | Function or method call | Applies math.isfinite to self.max_processing_hz. | Runs when YOLONode.validate_parameters reaches the expression. | math.isfinite |
| 306 | or self.max_processing_hz &lt;= 0.0 | Statement / continuation | Contributes or self.max_processing_hz &lt;= 0.0 to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.validate_parameters; effects depend on adjacent lines. | Enclosing construct |
| 307 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.validate_parameters; effects depend on adjacent lines. | Enclosing construct |
| 308 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 309 | raise ValueError( | Exception | Raises ValueError('Invalid maximum processing rate'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 310 | "Invalid maximum processing rate" | Statement / continuation | Contributes "Invalid maximum processing rate" to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.validate_parameters; effects depend on adjacent lines. | Enclosing construct |
| 311 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 312 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 313 | if ( | Conditional | Checks not math.isfinite(self.log_interval_seconds) or self.log_interval_seconds &lt;= 0.0. | Only the matching branch executes in YOLONode.validate_parameters. | Branch body |
| 314 | not math.isfinite(self.log_interval_seconds) | Function or method call | Applies math.isfinite to self.log_interval_seconds. | Runs when YOLONode.validate_parameters reaches the expression. | math.isfinite |
| 315 | or self.log_interval_seconds &lt;= 0.0 | Statement / continuation | Contributes or self.log_interval_seconds &lt;= 0.0 to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.validate_parameters; effects depend on adjacent lines. | Enclosing construct |
| 316 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.validate_parameters; effects depend on adjacent lines. | Enclosing construct |
| 317 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 318 | raise ValueError( | Exception | Raises ValueError('Invalid logging interval'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 319 | "Invalid logging interval" | Statement / continuation | Contributes "Invalid logging interval" to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.validate_parameters; effects depend on adjacent lines. | Enclosing construct |
| 320 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 321 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 322 | if not Path( | Conditional | Checks not Path(self.model_path).expanduser().is_file(). | Only the matching branch executes in YOLONode.validate_parameters. | Branch body |
| 323 | self.model_path | Statement / continuation | Contributes self.model_path to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.validate_parameters; effects depend on adjacent lines. | Enclosing construct |
| 324 | ).expanduser().is_file(): | Statement / continuation | Contributes ).expanduser().is_file(): to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.validate_parameters; effects depend on adjacent lines. | Enclosing construct |
| 325 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 326 | raise FileNotFoundError( | Exception | Raises FileNotFoundError(self.model_path). | Unwinds until a compatible handler catches it. | Exception handlers |
| 327 | self.model_path | Statement / continuation | Contributes self.model_path to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.validate_parameters; effects depend on adjacent lines. | Enclosing construct |
| 328 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 329 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 330 | def image_callback(self, message): | Function definition | Binds image_callback with arguments self, message . | Defines the callable during module or class initialization; body runs on invocation. | image_callback |
| 331 | """Store only the newest waiting camera frame.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 332 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 333 | with self.condition: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 334 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 335 | if not self.running: | Conditional | Checks not self.running. | Only the matching branch executes in YOLONode.image_callback. | Branch body |
| 336 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 337 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 338 | self.received_frames += 1 | Assignment / annotation | Updates self.received_frames from 1. | Evaluated in YOLONode.image_callback; state changes may affect later calls. | self.received_frames |
| 339 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 340 | if self.latest_frame is not None: | Conditional | Checks self.latest_frame is not None. | Only the matching branch executes in YOLONode.image_callback. | Branch body |
| 341 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 342 | self.replaced_frames += 1 | Assignment / annotation | Updates self.replaced_frames from 1. | Evaluated in YOLONode.image_callback; state changes may affect later calls. | self.replaced_frames |
| 343 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 344 | self.latest_frame = message | Assignment / annotation | Updates self.latest_frame from message. | Evaluated in YOLONode.image_callback; state changes may affect later calls. | self.latest_frame |
| 345 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 346 | self.condition.notify() | Function or method call | Applies self.condition.notify to the configured arguments. | Runs when YOLONode.image_callback reaches the expression. | self.condition.notify |
| 347 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 348 | def worker_main(self): | Function definition | Binds worker_main with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | worker_main |
| 349 | """Initialize the model and process camera frames.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 350 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 351 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.worker_main; effects depend on adjacent lines. | Enclosing construct |
| 352 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 353 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to 'Initializing YOLO engine'. | Runs when YOLONode.worker_main reaches the expression. | self.get_logger().info |
| 354 | "Initializing YOLO engine" | Statement / continuation | Contributes "Initializing YOLO engine" to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.worker_main; effects depend on adjacent lines. | Enclosing construct |
| 355 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 356 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 357 | engine = YOLOEngine( | Assignment / annotation | Updates engine from YOLOEngine(model_path=self.model_path, device=self.device, image_size=self.image_size, min_confidence=self.min_confidence, iou_threshold=self.iou_threshold, ma…. | Evaluated in YOLONode.worker_main; state changes may affect later calls. | engine |
| 358 | model_path=self.model_path, | Statement / continuation | Contributes model_path=self.model_path, to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.worker_main; effects depend on adjacent lines. | Enclosing construct |
| 359 | device=self.device, | Statement / continuation | Contributes device=self.device, to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.worker_main; effects depend on adjacent lines. | Enclosing construct |
| 360 | image_size=self.image_size, | Statement / continuation | Contributes image_size=self.image_size, to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.worker_main; effects depend on adjacent lines. | Enclosing construct |
| 361 | min_confidence=self.min_confidence, | Statement / continuation | Contributes min_confidence=self.min_confidence, to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.worker_main; effects depend on adjacent lines. | Enclosing construct |
| 362 | iou_threshold=self.iou_threshold, | Statement / continuation | Contributes iou_threshold=self.iou_threshold, to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.worker_main; effects depend on adjacent lines. | Enclosing construct |
| 363 | max_detections=self.max_detections, | Statement / continuation | Contributes max_detections=self.max_detections, to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.worker_main; effects depend on adjacent lines. | Enclosing construct |
| 364 | half_precision=self.half_precision, | Statement / continuation | Contributes half_precision=self.half_precision, to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.worker_main; effects depend on adjacent lines. | Enclosing construct |
| 365 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 366 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 367 | warmup_image = np.zeros( | Assignment / annotation | Updates warmup_image from np.zeros((480, 640, 3), dtype=np.uint8). | Evaluated in YOLONode.worker_main; state changes may affect later calls. | warmup_image |
| 368 | (480, 640, 3), | Statement / continuation | Contributes (480, 640, 3), to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.worker_main; effects depend on adjacent lines. | Enclosing construct |
| 369 | dtype=np.uint8, | Statement / continuation | Contributes dtype=np.uint8, to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.worker_main; effects depend on adjacent lines. | Enclosing construct |
| 370 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 371 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 372 | for _ in range(3): | Iteration | Binds _ for members of range(3). | Repeats the enclosed operations in YOLONode.worker_main. | Loop body |
| 373 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 374 | with self.condition: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 375 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 376 | if not self.running: | Conditional | Checks not self.running. | Only the matching branch executes in YOLONode.worker_main. | Branch body |
| 377 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 378 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 379 | engine.detect(warmup_image) | Function or method call | Applies engine.detect to warmup_image. | Runs when YOLONode.worker_main reaches the expression. | engine.detect |
| 380 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 381 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to 'YOLO engine ready'. | Runs when YOLONode.worker_main reaches the expression. | self.get_logger().info |
| 382 | "YOLO engine ready" | Statement / continuation | Contributes "YOLO engine ready" to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.worker_main; effects depend on adjacent lines. | Enclosing construct |
| 383 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 384 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 385 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to 'Inference precision: ' + ('FP16' if engine.half_precision else 'FP32'). | Runs when YOLONode.worker_main reaches the expression. | self.get_logger().info |
| 386 | "Inference precision: " | Statement / continuation | Contributes "Inference precision: " to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.worker_main; effects depend on adjacent lines. | Enclosing construct |
| 387 | + ( | Statement / continuation | Contributes + ( to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.worker_main; effects depend on adjacent lines. | Enclosing construct |
| 388 | "FP16" | Statement / continuation | Contributes "FP16" to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.worker_main; effects depend on adjacent lines. | Enclosing construct |
| 389 | if engine.half_precision | Statement / continuation | Contributes if engine.half_precision to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.worker_main; effects depend on adjacent lines. | Enclosing construct |
| 390 | else "FP32" | Statement / continuation | Contributes else "FP32" to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.worker_main; effects depend on adjacent lines. | Enclosing construct |
| 391 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 392 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 393 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 394 | except Exception as error: | Statement / continuation | Contributes except Exception as error: to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.worker_main; effects depend on adjacent lines. | Enclosing construct |
| 395 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 396 | self.get_logger().error( | Function or method call | Applies self.get_logger().error to f'YOLO initialization failed: {error!r}'. | Runs when YOLONode.worker_main reaches the expression. | self.get_logger().error |
| 397 | f"YOLO initialization failed: {error!r}" | Statement / continuation | Contributes f"YOLO initialization failed: {error!r}" to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.worker_main; effects depend on adjacent lines. | Enclosing construct |
| 398 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 399 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 400 | with self.condition: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 401 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 402 | self.worker_error = error | Assignment / annotation | Updates self.worker_error from error. | Evaluated in YOLONode.worker_main; state changes may affect later calls. | self.worker_error |
| 403 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 404 | self.running = False | Assignment / annotation | Updates self.running from False. | Evaluated in YOLONode.worker_main; state changes may affect later calls. | self.running |
| 405 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 406 | self.condition.notify_all() | Function or method call | Applies self.condition.notify_all to the configured arguments. | Runs when YOLONode.worker_main reaches the expression. | self.condition.notify_all |
| 407 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 408 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 409 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 410 | next_start = time.monotonic() | Assignment / annotation | Updates next_start from time.monotonic(). | Evaluated in YOLONode.worker_main; state changes may affect later calls. | next_start |
| 411 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 412 | while True: | Conditional loop | Repeats while True is true. | Runs until the guard changes or control exits. | Loop body |
| 413 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 414 | with self.condition: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 415 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 416 | while self.running: | Conditional loop | Repeats while self.running is true. | Runs until the guard changes or control exits. | Loop body |
| 417 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 418 | if self.latest_frame is None: | Conditional | Checks self.latest_frame is None. | Only the matching branch executes in YOLONode.worker_main. | Branch body |
| 419 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 420 | self.condition.wait() | Function or method call | Applies self.condition.wait to the configured arguments. | Runs when YOLONode.worker_main reaches the expression. | self.condition.wait |
| 421 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 422 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.worker_main; effects depend on adjacent lines. | Enclosing construct |
| 423 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 424 | remaining = ( | Assignment / annotation | Updates remaining from next_start - time.monotonic(). | Evaluated in YOLONode.worker_main; state changes may affect later calls. | remaining |
| 425 | next_start - time.monotonic() | Function or method call | Applies time.monotonic to the configured arguments. | Runs when YOLONode.worker_main reaches the expression. | time.monotonic |
| 426 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 427 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 428 | if remaining &gt; 0: | Conditional | Checks remaining &gt; 0. | Only the matching branch executes in YOLONode.worker_main. | Branch body |
| 429 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 430 | self.condition.wait( | Function or method call | Applies self.condition.wait to the configured arguments. | Runs when YOLONode.worker_main reaches the expression. | self.condition.wait |
| 431 | timeout=remaining | Statement / continuation | Contributes timeout=remaining to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.worker_main; effects depend on adjacent lines. | Enclosing construct |
| 432 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 433 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 434 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.worker_main; effects depend on adjacent lines. | Enclosing construct |
| 435 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 436 | break | Statement / continuation | Contributes break to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.worker_main; effects depend on adjacent lines. | Enclosing construct |
| 437 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 438 | if not self.running: | Conditional | Checks not self.running. | Only the matching branch executes in YOLONode.worker_main. | Branch body |
| 439 | break | Statement / continuation | Contributes break to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.worker_main; effects depend on adjacent lines. | Enclosing construct |
| 440 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 441 | message = self.latest_frame | Assignment / annotation | Updates message from self.latest_frame. | Evaluated in YOLONode.worker_main; state changes may affect later calls. | message |
| 442 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 443 | self.latest_frame = None | Assignment / annotation | Updates self.latest_frame from None. | Evaluated in YOLONode.worker_main; state changes may affect later calls. | self.latest_frame |
| 444 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 445 | now = time.monotonic() | Assignment / annotation | Updates now from time.monotonic(). | Evaluated in YOLONode.worker_main; state changes may affect later calls. | now |
| 446 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 447 | next_start = max( | Assignment / annotation | Updates next_start from max(next_start + self.processing_period, now + self.processing_period * 0.5). | Evaluated in YOLONode.worker_main; state changes may affect later calls. | next_start |
| 448 | next_start + self.processing_period, | Statement / continuation | Contributes next_start + self.processing_period, to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.worker_main; effects depend on adjacent lines. | Enclosing construct |
| 449 | now + self.processing_period * 0.5, | Statement / continuation | Contributes now + self.processing_period * 0.5, to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.worker_main; effects depend on adjacent lines. | Enclosing construct |
| 450 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 451 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 452 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.worker_main; effects depend on adjacent lines. | Enclosing construct |
| 453 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 454 | self.process_frame( | Function or method call | Applies self.process_frame to engine, message. | Runs when YOLONode.worker_main reaches the expression. | self.process_frame |
| 455 | engine, | Statement / continuation | Contributes engine, to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.worker_main; effects depend on adjacent lines. | Enclosing construct |
| 456 | message, | Statement / continuation | Contributes message, to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.worker_main; effects depend on adjacent lines. | Enclosing construct |
| 457 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 458 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 459 | except Exception as error: | Statement / continuation | Contributes except Exception as error: to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.worker_main; effects depend on adjacent lines. | Enclosing construct |
| 460 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 461 | with self.condition: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 462 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 463 | self.failed_frames += 1 | Assignment / annotation | Updates self.failed_frames from 1. | Evaluated in YOLONode.worker_main; state changes may affect later calls. | self.failed_frames |
| 464 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 465 | if rclpy.ok(): | Conditional | Checks rclpy.ok(). | Only the matching branch executes in YOLONode.worker_main. | Branch body |
| 466 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 467 | self.get_logger().error( | Function or method call | Applies self.get_logger().error to f'YOLO frame failed: {error!r}'. | Runs when YOLONode.worker_main reaches the expression. | self.get_logger().error |
| 468 | f"YOLO frame failed: {error!r}" | Statement / continuation | Contributes f"YOLO frame failed: {error!r}" to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.worker_main; effects depend on adjacent lines. | Enclosing construct |
| 469 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 470 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 471 | self.log_statistics() | Function or method call | Applies self.log_statistics to the configured arguments. | Runs when YOLONode.worker_main reaches the expression. | self.log_statistics |
| 472 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 473 | def process_frame(self, engine, message): | Function definition | Binds process_frame with arguments self, engine, message . | Defines the callable during module or class initialization; body runs on invocation. | process_frame |
| 474 | """Convert, detect and publish a single frame.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 475 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 476 | start = time.perf_counter() | Assignment / annotation | Updates start from time.perf_counter(). | Evaluated in YOLONode.process_frame; state changes may affect later calls. | start |
| 477 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 478 | stamp_ns = ( | Assignment / annotation | Updates stamp_ns from message.header.stamp.sec * 1000000000 + message.header.stamp.nanosec. | Evaluated in YOLONode.process_frame; state changes may affect later calls. | stamp_ns |
| 479 | message.header.stamp.sec | Statement / continuation | Contributes message.header.stamp.sec to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 480 | * 1_000_000_000 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 481 | + message.header.stamp.nanosec | Statement / continuation | Contributes + message.header.stamp.nanosec to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 482 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 483 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 484 | frame_age = ( | Assignment / annotation | Updates frame_age from (self.get_clock().now().nanoseconds - stamp_ns) / 1000000000. | Evaluated in YOLONode.process_frame; state changes may affect later calls. | frame_age |
| 485 | self.get_clock().now().nanoseconds | Function or method call | Applies self.get_clock().now to the configured arguments. | Runs when YOLONode.process_frame reaches the expression. | self.get_clock().now |
| 486 | - stamp_ns | Statement / continuation | Contributes - stamp_ns to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 487 | ) / 1_000_000_000 | Statement / continuation | Contributes ) / 1_000_000_000 to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 488 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 489 | if ( | Conditional | Checks stamp_ns &lt;= 0 or not 0 &lt;= message.header.stamp.nanosec &lt; 1000000000 or frame_age * 1000 &lt; -self.future_stamp_tolerance_ms. | Only the matching branch executes in YOLONode.process_frame. | Branch body |
| 490 | stamp_ns &lt;= 0 | Statement / continuation | Contributes stamp_ns &lt;= 0 to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 491 | or not ( | Statement / continuation | Contributes or not ( to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 492 | 0 &lt;= message.header.stamp.nanosec | Statement / continuation | Contributes 0 &lt;= message.header.stamp.nanosec to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 493 | &lt; 1_000_000_000 | Statement / continuation | Contributes &lt; 1_000_000_000 to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 494 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 495 | or frame_age * 1000 | Statement / continuation | Contributes or frame_age * 1000 to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 496 | &lt; -self.future_stamp_tolerance_ms | Statement / continuation | Contributes &lt; -self.future_stamp_tolerance_ms to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 497 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 498 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 499 | with self.condition: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 500 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 501 | self.invalid_timestamps += 1 | Assignment / annotation | Updates self.invalid_timestamps from 1. | Evaluated in YOLONode.process_frame; state changes may affect later calls. | self.invalid_timestamps |
| 502 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 503 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 504 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 505 | if frame_age * 1000 &gt; self.max_frame_age_ms: | Conditional | Checks frame_age * 1000 &gt; self.max_frame_age_ms. | Only the matching branch executes in YOLONode.process_frame. | Branch body |
| 506 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 507 | with self.condition: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 508 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 509 | self.stale_frames += 1 | Assignment / annotation | Updates self.stale_frames from 1. | Evaluated in YOLONode.process_frame; state changes may affect later calls. | self.stale_frames |
| 510 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 511 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 512 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 513 | frame_age = max(0.0, frame_age) | Assignment / annotation | Updates frame_age from max(0.0, frame_age). | Evaluated in YOLONode.process_frame; state changes may affect later calls. | frame_age |
| 514 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 515 | image = self.bridge.imgmsg_to_cv2( | Assignment / annotation | Updates image from self.bridge.imgmsg_to_cv2(message, desired_encoding='bgr8'). | Evaluated in YOLONode.process_frame; state changes may affect later calls. | image |
| 516 | message, | Statement / continuation | Contributes message, to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 517 | desired_encoding="bgr8", | Statement / continuation | Contributes desired_encoding="bgr8", to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 518 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 519 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 520 | frame_hash = None | Assignment / annotation | Updates frame_hash from None. | Evaluated in YOLONode.process_frame; state changes may affect later calls. | frame_hash |
| 521 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 522 | if self.skip_duplicates: | Conditional | Checks self.skip_duplicates. | Only the matching branch executes in YOLONode.process_frame. | Branch body |
| 523 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 524 | hasher = hashlib.blake2b( | Assignment / annotation | Updates hasher from hashlib.blake2b(digest_size=16). | Evaluated in YOLONode.process_frame; state changes may affect later calls. | hasher |
| 525 | digest_size=16 | Statement / continuation | Contributes digest_size=16 to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 526 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 527 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 528 | hasher.update( | Function or method call | Applies hasher.update to str(image.shape).encode('ascii'). | Runs when YOLONode.process_frame reaches the expression. | hasher.update |
| 529 | str(image.shape).encode("ascii") | Function or method call | Applies str(image.shape).encode to 'ascii'. | Runs when YOLONode.process_frame reaches the expression. | str(image.shape).encode |
| 530 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 531 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 532 | hasher.update( | Function or method call | Applies hasher.update to image.tobytes(). | Runs when YOLONode.process_frame reaches the expression. | hasher.update |
| 533 | image.tobytes() | Function or method call | Applies image.tobytes to the configured arguments. | Runs when YOLONode.process_frame reaches the expression. | image.tobytes |
| 534 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 535 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 536 | frame_hash = hasher.digest() | Assignment / annotation | Updates frame_hash from hasher.digest(). | Evaluated in YOLONode.process_frame; state changes may affect later calls. | frame_hash |
| 537 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 538 | if frame_hash == self.last_frame_hash: | Conditional | Checks frame_hash == self.last_frame_hash. | Only the matching branch executes in YOLONode.process_frame. | Branch body |
| 539 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 540 | with self.condition: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 541 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 542 | self.skipped_frames += 1 | Assignment / annotation | Updates self.skipped_frames from 1. | Evaluated in YOLONode.process_frame; state changes may affect later calls. | self.skipped_frames |
| 543 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 544 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 545 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 546 | result, raw_result = engine.detect(image) | Assignment / annotation | Updates (result, raw_result) from engine.detect(image). | Evaluated in YOLONode.process_frame; state changes may affect later calls. | (result, raw_result) |
| 547 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 548 | processing_seconds = ( | Assignment / annotation | Updates processing_seconds from time.perf_counter() - start. | Evaluated in YOLONode.process_frame; state changes may affect later calls. | processing_seconds |
| 549 | time.perf_counter() - start | Function or method call | Applies time.perf_counter to the configured arguments. | Runs when YOLONode.process_frame reaches the expression. | time.perf_counter |
| 550 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 551 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 552 | result_latency = ( | Assignment / annotation | Updates result_latency from (self.get_clock().now().nanoseconds - stamp_ns) / 1000000000. | Evaluated in YOLONode.process_frame; state changes may affect later calls. | result_latency |
| 553 | self.get_clock().now().nanoseconds | Function or method call | Applies self.get_clock().now to the configured arguments. | Runs when YOLONode.process_frame reaches the expression. | self.get_clock().now |
| 554 | - stamp_ns | Statement / continuation | Contributes - stamp_ns to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 555 | ) / 1_000_000_000 | Statement / continuation | Contributes ) / 1_000_000_000 to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 556 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 557 | if result_latency &lt; 0: | Conditional | Checks result_latency &lt; 0. | Only the matching branch executes in YOLONode.process_frame. | Branch body |
| 558 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 559 | with self.condition: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 560 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 561 | self.invalid_timestamps += 1 | Assignment / annotation | Updates self.invalid_timestamps from 1. | Evaluated in YOLONode.process_frame; state changes may affect later calls. | self.invalid_timestamps |
| 562 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 563 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 564 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 565 | if result_latency * 1000 &gt; self.max_result_age_ms: | Conditional | Checks result_latency * 1000 &gt; self.max_result_age_ms. | Only the matching branch executes in YOLONode.process_frame. | Branch body |
| 566 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 567 | with self.condition: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 568 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 569 | self.stale_results += 1 | Assignment / annotation | Updates self.stale_results from 1. | Evaluated in YOLONode.process_frame; state changes may affect later calls. | self.stale_results |
| 570 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 571 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 572 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 573 | payload = { | Assignment / annotation | Updates payload from {'frame_id': message.header.frame_id, 'stamp': {'sec': message.header.stamp.sec, 'nanosec': message.header.stamp.nanosec}, **result, 'frame_age_seconds': frame…. | Evaluated in YOLONode.process_frame; state changes may affect later calls. | payload |
| 574 | "frame_id": message.header.frame_id, | Statement / continuation | Contributes "frame_id": message.header.frame_id, to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 575 | "stamp": { | Statement / continuation | Contributes "stamp": { to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 576 | "sec": message.header.stamp.sec, | Statement / continuation | Contributes "sec": message.header.stamp.sec, to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 577 | "nanosec": message.header.stamp.nanosec, | Statement / continuation | Contributes "nanosec": message.header.stamp.nanosec, to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 578 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 579 | **result, | Statement / continuation | Contributes **result, to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 580 | "frame_age_seconds": frame_age, | Statement / continuation | Contributes "frame_age_seconds": frame_age, to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 581 | "processing_seconds": processing_seconds, | Statement / continuation | Contributes "processing_seconds": processing_seconds, to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 582 | "result_latency_seconds": result_latency, | Statement / continuation | Contributes "result_latency_seconds": result_latency, to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 583 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 584 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 585 | output = String() | Assignment / annotation | Updates output from String(). | Evaluated in YOLONode.process_frame; state changes may affect later calls. | output |
| 586 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 587 | output.data = json.dumps( | Assignment / annotation | Updates output.data from json.dumps(payload, ensure_ascii=False, allow_nan=False). | Evaluated in YOLONode.process_frame; state changes may affect later calls. | output.data |
| 588 | payload, | Statement / continuation | Contributes payload, to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 589 | ensure_ascii=False, | Statement / continuation | Contributes ensure_ascii=False, to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 590 | allow_nan=False, | Statement / continuation | Contributes allow_nan=False, to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 591 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 592 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 593 | with self.condition: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 594 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 595 | if not self.running or not rclpy.ok(): | Conditional | Checks not self.running or not rclpy.ok(). | Only the matching branch executes in YOLONode.process_frame. | Branch body |
| 596 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 597 | self.discarded_frames += 1 | Assignment / annotation | Updates self.discarded_frames from 1. | Evaluated in YOLONode.process_frame; state changes may affect later calls. | self.discarded_frames |
| 598 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 599 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 600 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 601 | publication_age_ms = ( | Assignment / annotation | Updates publication_age_ms from (self.get_clock().now().nanoseconds - stamp_ns) / 1000000. | Evaluated in YOLONode.process_frame; state changes may affect later calls. | publication_age_ms |
| 602 | self.get_clock().now().nanoseconds | Function or method call | Applies self.get_clock().now to the configured arguments. | Runs when YOLONode.process_frame reaches the expression. | self.get_clock().now |
| 603 | - stamp_ns | Statement / continuation | Contributes - stamp_ns to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 604 | ) / 1_000_000 | Statement / continuation | Contributes ) / 1_000_000 to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 605 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 606 | if publication_age_ms &lt; 0: | Conditional | Checks publication_age_ms &lt; 0. | Only the matching branch executes in YOLONode.process_frame. | Branch body |
| 607 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 608 | self.invalid_timestamps += 1 | Assignment / annotation | Updates self.invalid_timestamps from 1. | Evaluated in YOLONode.process_frame; state changes may affect later calls. | self.invalid_timestamps |
| 609 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 610 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 611 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 612 | if publication_age_ms &gt; self.max_result_age_ms: | Conditional | Checks publication_age_ms &gt; self.max_result_age_ms. | Only the matching branch executes in YOLONode.process_frame. | Branch body |
| 613 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 614 | self.stale_results += 1 | Assignment / annotation | Updates self.stale_results from 1. | Evaluated in YOLONode.process_frame; state changes may affect later calls. | self.stale_results |
| 615 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 616 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 617 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 618 | self.result_publisher.publish(output) | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | output. Runs in YOLONode.process_frame. | self.result_publisher.publish |
| 619 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 620 | self.last_frame_hash = frame_hash | Assignment / annotation | Updates self.last_frame_hash from frame_hash. | Evaluated in YOLONode.process_frame; state changes may affect later calls. | self.last_frame_hash |
| 621 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 622 | self.processed_frames += 1 | Assignment / annotation | Updates self.processed_frames from 1. | Evaluated in YOLONode.process_frame; state changes may affect later calls. | self.processed_frames |
| 623 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 624 | self.total_processing_seconds += ( | Assignment / annotation | Updates self.total_processing_seconds from processing_seconds. | Evaluated in YOLONode.process_frame; state changes may affect later calls. | self.total_processing_seconds |
| 625 | processing_seconds | Statement / continuation | Contributes processing_seconds to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 626 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 627 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 628 | if self.annotated_publisher is not None: | Conditional | Checks self.annotated_publisher is not None. | Only the matching branch executes in YOLONode.process_frame. | Branch body |
| 629 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 630 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 631 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 632 | annotated = engine.annotate( | Assignment / annotation | Updates annotated from engine.annotate(raw_result). | Evaluated in YOLONode.process_frame; state changes may affect later calls. | annotated |
| 633 | raw_result | Statement / continuation | Contributes raw_result to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 634 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 635 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 636 | annotated_message = ( | Assignment / annotation | Updates annotated_message from self.bridge.cv2_to_imgmsg(annotated, encoding='bgr8'). | Evaluated in YOLONode.process_frame; state changes may affect later calls. | annotated_message |
| 637 | self.bridge.cv2_to_imgmsg( | Function or method call | Applies self.bridge.cv2_to_imgmsg to annotated. | Runs when YOLONode.process_frame reaches the expression. | self.bridge.cv2_to_imgmsg |
| 638 | annotated, | Statement / continuation | Contributes annotated, to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 639 | encoding="bgr8", | Statement / continuation | Contributes encoding="bgr8", to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 640 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 641 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 642 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 643 | annotated_message.header = ( | Assignment / annotation | Updates annotated_message.header from message.header. | Evaluated in YOLONode.process_frame; state changes may affect later calls. | annotated_message.header |
| 644 | message.header | Statement / continuation | Contributes message.header to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 645 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 646 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 647 | with self.condition: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 648 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 649 | if self.running and rclpy.ok(): | Conditional | Checks self.running and rclpy.ok(). | Only the matching branch executes in YOLONode.process_frame. | Branch body |
| 650 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 651 | self.annotated_publisher.publish( | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | annotated_message. Runs in YOLONode.process_frame. | self.annotated_publisher.publish |
| 652 | annotated_message | Statement / continuation | Contributes annotated_message to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 653 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 654 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 655 | except Exception as error: | Statement / continuation | Contributes except Exception as error: to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 656 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 657 | with self.condition: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 658 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 659 | self.annotation_failures += 1 | Assignment / annotation | Updates self.annotation_failures from 1. | Evaluated in YOLONode.process_frame; state changes may affect later calls. | self.annotation_failures |
| 660 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 661 | if rclpy.ok(): | Conditional | Checks rclpy.ok(). | Only the matching branch executes in YOLONode.process_frame. | Branch body |
| 662 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 663 | self.get_logger().error( | Function or method call | Applies self.get_logger().error to f'Annotation failed: {error!r}'. | Runs when YOLONode.process_frame reaches the expression. | self.get_logger().error |
| 664 | f"Annotation failed: {error!r}" | Statement / continuation | Contributes f"Annotation failed: {error!r}" to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.process_frame; effects depend on adjacent lines. | Enclosing construct |
| 665 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 666 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 667 | def statistics(self): | Function definition | Binds statistics with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | statistics |
| 668 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 669 | with self.condition: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 670 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 671 | processed = self.processed_frames | Assignment / annotation | Updates processed from self.processed_frames. | Evaluated in YOLONode.statistics; state changes may affect later calls. | processed |
| 672 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 673 | average = ( | Assignment / annotation | Updates average from self.total_processing_seconds / processed if processed else 0.0. | Evaluated in YOLONode.statistics; state changes may affect later calls. | average |
| 674 | self.total_processing_seconds | Statement / continuation | Contributes self.total_processing_seconds to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.statistics; effects depend on adjacent lines. | Enclosing construct |
| 675 | / processed | Statement / continuation | Contributes / processed to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.statistics; effects depend on adjacent lines. | Enclosing construct |
| 676 | if processed | Statement / continuation | Contributes if processed to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.statistics; effects depend on adjacent lines. | Enclosing construct |
| 677 | else 0.0 | Statement / continuation | Contributes else 0.0 to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.statistics; effects depend on adjacent lines. | Enclosing construct |
| 678 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 679 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 680 | return { | Return | Exits with {'received': self.received_frames, 'replaced': self.replaced_frames, 'processed': processed, 'skipped': self.skipped_frames, 'failed': self.fail…. | Control and any result return to the caller. | Caller |
| 681 | "received": self.received_frames, | Statement / continuation | Contributes "received": self.received_frames, to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.statistics; effects depend on adjacent lines. | Enclosing construct |
| 682 | "replaced": self.replaced_frames, | Statement / continuation | Contributes "replaced": self.replaced_frames, to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.statistics; effects depend on adjacent lines. | Enclosing construct |
| 683 | "processed": processed, | Statement / continuation | Contributes "processed": processed, to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.statistics; effects depend on adjacent lines. | Enclosing construct |
| 684 | "skipped": self.skipped_frames, | Statement / continuation | Contributes "skipped": self.skipped_frames, to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.statistics; effects depend on adjacent lines. | Enclosing construct |
| 685 | "failed": self.failed_frames, | Statement / continuation | Contributes "failed": self.failed_frames, to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.statistics; effects depend on adjacent lines. | Enclosing construct |
| 686 | "discarded": self.discarded_frames, | Statement / continuation | Contributes "discarded": self.discarded_frames, to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.statistics; effects depend on adjacent lines. | Enclosing construct |
| 687 | "stale_frames": self.stale_frames, | Statement / continuation | Contributes "stale_frames": self.stale_frames, to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.statistics; effects depend on adjacent lines. | Enclosing construct |
| 688 | "stale_results": self.stale_results, | Statement / continuation | Contributes "stale_results": self.stale_results, to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.statistics; effects depend on adjacent lines. | Enclosing construct |
| 689 | "invalid_timestamps": self.invalid_timestamps, | Statement / continuation | Contributes "invalid_timestamps": self.invalid_timestamps, to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.statistics; effects depend on adjacent lines. | Enclosing construct |
| 690 | "annotation_failures": ( | Statement / continuation | Contributes "annotation_failures": ( to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.statistics; effects depend on adjacent lines. | Enclosing construct |
| 691 | self.annotation_failures | Statement / continuation | Contributes self.annotation_failures to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.statistics; effects depend on adjacent lines. | Enclosing construct |
| 692 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 693 | "average_processing_ms": ( | Statement / continuation | Contributes "average_processing_ms": ( to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.statistics; effects depend on adjacent lines. | Enclosing construct |
| 694 | average * 1000 | Statement / continuation | Contributes average * 1000 to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.statistics; effects depend on adjacent lines. | Enclosing construct |
| 695 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 696 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 697 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 698 | def log_statistics(self, force=False): | Function definition | Binds log_statistics with arguments self, force=False . | Defines the callable during module or class initialization; body runs on invocation. | log_statistics |
| 699 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 700 | now = time.monotonic() | Assignment / annotation | Updates now from time.monotonic(). | Evaluated in YOLONode.log_statistics; state changes may affect later calls. | now |
| 701 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 702 | if ( | Conditional | Checks not force and now - self.last_log_time &lt; self.log_interval_seconds. | Only the matching branch executes in YOLONode.log_statistics. | Branch body |
| 703 | not force | Statement / continuation | Contributes not force to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.log_statistics; effects depend on adjacent lines. | Enclosing construct |
| 704 | and now - self.last_log_time | Statement / continuation | Contributes and now - self.last_log_time to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.log_statistics; effects depend on adjacent lines. | Enclosing construct |
| 705 | &lt; self.log_interval_seconds | Statement / continuation | Contributes &lt; self.log_interval_seconds to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.log_statistics; effects depend on adjacent lines. | Enclosing construct |
| 706 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.log_statistics; effects depend on adjacent lines. | Enclosing construct |
| 707 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 708 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 709 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 710 | self.last_log_time = now | Assignment / annotation | Updates self.last_log_time from now. | Evaluated in YOLONode.log_statistics; state changes may affect later calls. | self.last_log_time |
| 711 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 712 | stats = self.statistics() | Assignment / annotation | Updates stats from self.statistics(). | Evaluated in YOLONode.log_statistics; state changes may affect later calls. | stats |
| 713 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 714 | if rclpy.ok(): | Conditional | Checks rclpy.ok(). | Only the matching branch executes in YOLONode.log_statistics. | Branch body |
| 715 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 716 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to f'Received={stats['received']} \| Processed={stats['processed']} \| Replaced={stats['replaced']} \| Skipped={stats['skipped']} \| Failed={stats['fai…. | Runs when YOLONode.log_statistics reaches the expression. | self.get_logger().info |
| 717 | f"Received={stats['received']} \| " | Statement / continuation | Contributes f"Received={stats['received']} \| " to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.log_statistics; effects depend on adjacent lines. | Enclosing construct |
| 718 | f"Processed={stats['processed']} \| " | Statement / continuation | Contributes f"Processed={stats['processed']} \| " to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.log_statistics; effects depend on adjacent lines. | Enclosing construct |
| 719 | f"Replaced={stats['replaced']} \| " | Statement / continuation | Contributes f"Replaced={stats['replaced']} \| " to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.log_statistics; effects depend on adjacent lines. | Enclosing construct |
| 720 | f"Skipped={stats['skipped']} \| " | Statement / continuation | Contributes f"Skipped={stats['skipped']} \| " to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.log_statistics; effects depend on adjacent lines. | Enclosing construct |
| 721 | f"Failed={stats['failed']} \| " | Statement / continuation | Contributes f"Failed={stats['failed']} \| " to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.log_statistics; effects depend on adjacent lines. | Enclosing construct |
| 722 | f"Discarded={stats['discarded']} \| " | Statement / continuation | Contributes f"Discarded={stats['discarded']} \| " to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.log_statistics; effects depend on adjacent lines. | Enclosing construct |
| 723 | f"Annotation failures=" | Statement / continuation | Contributes f"Annotation failures=" to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.log_statistics; effects depend on adjacent lines. | Enclosing construct |
| 724 | f"{stats['annotation_failures']} \| " | Statement / continuation | Contributes f"{stats['annotation_failures']} \| " to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.log_statistics; effects depend on adjacent lines. | Enclosing construct |
| 725 | f"Stale frames={stats['stale_frames']} \| " | Statement / continuation | Contributes f"Stale frames={stats['stale_frames']} \| " to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.log_statistics; effects depend on adjacent lines. | Enclosing construct |
| 726 | f"Stale results={stats['stale_results']} \| " | Statement / continuation | Contributes f"Stale results={stats['stale_results']} \| " to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.log_statistics; effects depend on adjacent lines. | Enclosing construct |
| 727 | f"Invalid stamps={stats['invalid_timestamps']} \| " | Statement / continuation | Contributes f"Invalid stamps={stats['invalid_timestamps']} \| " to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.log_statistics; effects depend on adjacent lines. | Enclosing construct |
| 728 | f"Average processing=" | Statement / continuation | Contributes f"Average processing=" to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.log_statistics; effects depend on adjacent lines. | Enclosing construct |
| 729 | f"{stats['average_processing_ms']:.2f} ms" | Statement / continuation | Contributes f"{stats['average_processing_ms']:.2f} ms" to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.log_statistics; effects depend on adjacent lines. | Enclosing construct |
| 730 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 731 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 732 | def stop(self): | Function definition | Binds stop with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | stop |
| 733 | """Stop accepting frames and join the worker.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 734 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 735 | with self.condition: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 736 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 737 | self.running = False | Assignment / annotation | Updates self.running from False. | Evaluated in YOLONode.stop; state changes may affect later calls. | self.running |
| 738 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 739 | if self.latest_frame is not None: | Conditional | Checks self.latest_frame is not None. | Only the matching branch executes in YOLONode.stop. | Branch body |
| 740 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 741 | self.discarded_frames += 1 | Assignment / annotation | Updates self.discarded_frames from 1. | Evaluated in YOLONode.stop; state changes may affect later calls. | self.discarded_frames |
| 742 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 743 | self.latest_frame = None | Assignment / annotation | Updates self.latest_frame from None. | Evaluated in YOLONode.stop; state changes may affect later calls. | self.latest_frame |
| 744 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 745 | self.condition.notify_all() | Function or method call | Applies self.condition.notify_all to the configured arguments. | Runs when YOLONode.stop reaches the expression. | self.condition.notify_all |
| 746 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 747 | if self.worker.is_alive(): | Conditional | Checks self.worker.is_alive(). | Only the matching branch executes in YOLONode.stop. | Branch body |
| 748 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 749 | self.worker.join() | Function or method call | Applies self.worker.join to the configured arguments. | Runs when YOLONode.stop reaches the expression. | self.worker.join |
| 750 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 751 | stats = self.statistics() | Assignment / annotation | Updates stats from self.statistics(). | Evaluated in YOLONode.stop; state changes may affect later calls. | stats |
| 752 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 753 | print( | Function or method call | Applies print to 'YOLO shutdown statistics: ' + json.dumps(stats, allow_nan=False). | Runs when YOLONode.stop reaches the expression. | print |
| 754 | "YOLO shutdown statistics: " | Statement / continuation | Contributes "YOLO shutdown statistics: " to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.stop; effects depend on adjacent lines. | Enclosing construct |
| 755 | + json.dumps(stats, allow_nan=False), | Function or method call | Applies json.dumps to stats. | Runs when YOLONode.stop reaches the expression. | json.dumps |
| 756 | flush=True, | Statement / continuation | Contributes flush=True, to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.stop; effects depend on adjacent lines. | Enclosing construct |
| 757 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 758 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 759 | print( | Function or method call | Applies print to '[PASS] YOLO worker stopped'. | Runs when YOLONode.stop reaches the expression. | print |
| 760 | "[PASS] YOLO worker stopped", | Statement / continuation | Contributes "[PASS] YOLO worker stopped", to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.stop; effects depend on adjacent lines. | Enclosing construct |
| 761 | flush=True, | Statement / continuation | Contributes flush=True, to the surrounding expression, declaration or configuration. | Interpreted in YOLONode.stop; effects depend on adjacent lines. | Enclosing construct |
| 762 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 763 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 764 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 765 | def main(args=None): | Function definition | Binds main with arguments args=None . | Defines the callable during module or class initialization; body runs on invocation. | main |
| 766 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 767 | rclpy.init(args=args) | Function or method call | Applies rclpy.init to the configured arguments. | Runs when main reaches the expression. | rclpy.init |
| 768 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 769 | node = None | Assignment / annotation | Updates node from None. | Evaluated in main; state changes may affect later calls. | node |
| 770 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 771 | exit_code = 0 | Assignment / annotation | Updates exit_code from 0. | Evaluated in main; state changes may affect later calls. | exit_code |
| 772 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 773 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 774 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 775 | node = YOLONode() | Assignment / annotation | Updates node from YOLONode(). | Evaluated in main; state changes may affect later calls. | node |
| 776 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 777 | while rclpy.ok(): | Conditional loop | Repeats while rclpy.ok() is true. | Runs until the guard changes or control exits. | Loop body |
| 778 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 779 | with node.condition: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 780 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 781 | worker_error = node.worker_error | Assignment / annotation | Updates worker_error from node.worker_error. | Evaluated in main; state changes may affect later calls. | worker_error |
| 782 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 783 | if worker_error is not None: | Conditional | Checks worker_error is not None. | Only the matching branch executes in main. | Branch body |
| 784 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 785 | exit_code = 1 | Assignment / annotation | Updates exit_code from 1. | Evaluated in main; state changes may affect later calls. | exit_code |
| 786 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 787 | break | Statement / continuation | Contributes break to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 788 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 789 | rclpy.spin_once( | API call | Invokes rclpy.spin_once with the resolved arguments. | node, timeout_sec=0.2. Runs in main. | rclpy.spin_once |
| 790 | node, | Statement / continuation | Contributes node, to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 791 | timeout_sec=0.2, | Statement / continuation | Contributes timeout_sec=0.2, to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 792 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 793 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 794 | except ( | Statement / continuation | Contributes except ( to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 795 | KeyboardInterrupt, | Statement / continuation | Contributes KeyboardInterrupt, to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 796 | ExternalShutdownException, | Statement / continuation | Contributes ExternalShutdownException, to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 797 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 798 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 799 | pass | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 800 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 801 | except Exception as error: | Statement / continuation | Contributes except Exception as error: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 802 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 803 | print( | Function or method call | Applies print to f'[FAIL] YOLO node: {error!r}'. | Runs when main reaches the expression. | print |
| 804 | f"[FAIL] YOLO node: {error!r}", | Statement / continuation | Contributes f"[FAIL] YOLO node: {error!r}", to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 805 | flush=True, | Statement / continuation | Contributes flush=True, to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 806 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 807 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 808 | exit_code = 1 | Assignment / annotation | Updates exit_code from 1. | Evaluated in main; state changes may affect later calls. | exit_code |
| 809 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 810 | finally: | Statement / continuation | Contributes finally: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 811 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 812 | if node is not None: | Conditional | Checks node is not None. | Only the matching branch executes in main. | Branch body |
| 813 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 814 | node.stop() | Function or method call | Applies node.stop to the configured arguments. | Runs when main reaches the expression. | node.stop |
| 815 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 816 | if node.worker_error is not None: | Conditional | Checks node.worker_error is not None. | Only the matching branch executes in main. | Branch body |
| 817 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 818 | exit_code = 1 | Assignment / annotation | Updates exit_code from 1. | Evaluated in main; state changes may affect later calls. | exit_code |
| 819 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 820 | node.destroy_node() | Function or method call | Applies node.destroy_node to the configured arguments. | Runs when main reaches the expression. | node.destroy_node |
| 821 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 822 | if rclpy.ok(): | Conditional | Checks rclpy.ok(). | Only the matching branch executes in main. | Branch body |
| 823 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 824 | rclpy.shutdown() | Function or method call | Applies rclpy.shutdown to the configured arguments. | Runs when main reaches the expression. | rclpy.shutdown |
| 825 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 826 | return exit_code | Return | Exits with exit_code. | Control and any result return to the caller. | Caller |
| 827 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 828 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 829 | if __name__ == "__main__": | Conditional | Checks __name__ == '__main__'. | Only the matching branch executes in module / file scope. | Branch body |
| 830 | raise SystemExit(main()) | Exception | Raises SystemExit(main()). | Unwinds until a compatible handler catches it. | Exception handlers |

<a id="f-4a3ed70591d10b"></a>

#### 10.69 Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/yolo_segmentation_node.py

- Package and format booster_t2_perception · python · mode depends on caller. 410 lines.
- Role yolo segmentation node — ROS 2 node, interface, configuration or launch support.
- Entry Python import / console entry point if registered.
- References [Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/paths.py](part_002.md#f-a4a34ea45a117d).
- Referenced by No incoming static filename match.
- Definitions YoloSegmentationNode L20, main L396, __init__ L21, image_callback L150, publish_outputs L353.

**Original source with line numbers**

```python
    1  #!/usr/bin/env python3
    2  
    3  import json
    4  import time
    5  
    6  import cv2
    7  import numpy as np
    8  
    9  import rclpy
   10  from rclpy.node import Node
   11  
   12  from sensor_msgs.msg import Image
   13  from std_msgs.msg import String
   14  from cv_bridge import CvBridge
   15  
   16  from ultralytics import YOLO
   17  
   18  from booster_t2_perception.paths import package_share
   19  
   20  class YoloSegmentationNode(Node):
   21      def __init__(self):
   22          super().__init__("yolo_segmentation_node")
   23  
   24          # ------------------------------------------------------------
   25          # Parameters
   26          # ------------------------------------------------------------
   27          self.declare_parameter(
   28              "image_topic",
   29              "/camera/color/image_raw"
   30          )
   31  
   32          self.declare_parameter(
   33              "model_path",
   34              str(package_share() / "models/yolov8n-seg.pt")
   35          )
   36  
   37          self.declare_parameter("confidence_threshold", 0.40)
   38          self.declare_parameter("mask_threshold", 0.50)
   39          self.declare_parameter("image_size", 640)
   40          self.declare_parameter("device", "cpu")
   41          self.declare_parameter("max_fps", 2.0)
   42  
   43          self.image_topic = self.get_parameter(
   44              "image_topic"
   45          ).get_parameter_value().string_value
   46  
   47          self.model_path = self.get_parameter(
   48              "model_path"
   49          ).get_parameter_value().string_value
   50  
   51          self.confidence_threshold = self.get_parameter(
   52              "confidence_threshold"
   53          ).get_parameter_value().double_value
   54  
   55          self.mask_threshold = self.get_parameter(
   56              "mask_threshold"
   57          ).get_parameter_value().double_value
   58  
   59          self.image_size = self.get_parameter(
   60              "image_size"
   61          ).get_parameter_value().integer_value
   62  
   63          self.device = self.get_parameter(
   64              "device"
   65          ).get_parameter_value().string_value
   66  
   67          self.max_fps = self.get_parameter(
   68              "max_fps"
   69          ).get_parameter_value().double_value
   70  
   71          # ------------------------------------------------------------
   72          # ROS/OpenCV bridge
   73          # ------------------------------------------------------------
   74          self.bridge = CvBridge()
   75  
   76          # ------------------------------------------------------------
   77          # Subscriber
   78          # ------------------------------------------------------------
   79          self.image_sub = self.create_subscription(
   80              Image,
   81              self.image_topic,
   82              self.image_callback,
   83              10
   84          )
   85  
   86          # ------------------------------------------------------------
   87          # Publishers
   88          # ------------------------------------------------------------
   89          self.mask_pub = self.create_publisher(
   90              Image,
   91              "/perception/segmentation/mask_image",
   92              10
   93          )
   94  
   95          self.declare_parameter(
   96              "process_every_n_frames",
   97              5,
   98          )
   99  
  100          self.process_every_n_frames = int(
  101              self.get_parameter(
  102                  "process_every_n_frames"
  103              ).value
  104          )
  105  
  106          if self.process_every_n_frames < 1:
  107              self.process_every_n_frames = 1
  108  
  109          self.frame_count = 0
  110  
  111          self.debug_pub = self.create_publisher(
  112              Image,
  113              "/perception/segmentation/debug_image",
  114              10
  115          )
  116  
  117          self.result_pub = self.create_publisher(
  118              String,
  119              "/perception/segmentation/result_json",
  120              10
  121          )
  122  
  123          # ------------------------------------------------------------
  124          # Load YOLO segmentation model
  125          # ------------------------------------------------------------
  126          self.get_logger().info(
  127              f"Loading YOLO segmentation model: {self.model_path}"
  128          )
  129  
  130          self.model = YOLO(self.model_path)
  131  
  132          # ------------------------------------------------------------
  133          # Runtime control
  134          # ------------------------------------------------------------
  135          self.last_inference_time = 0.0
  136          self.busy = False
  137  
  138          self.get_logger().info("yolo_segmentation_node started")
  139          self.get_logger().info(f"Subscribed image topic: {self.image_topic}")
  140          self.get_logger().info(f"Model path: {self.model_path}")
  141          self.get_logger().info(f"Device: {self.device}")
  142          self.get_logger().info(f"Max FPS: {self.max_fps}")
  143          self.get_logger().info(
  144              f"Confidence threshold: {self.confidence_threshold}"
  145          )
  146          self.get_logger().info(
  147              f"Mask threshold: {self.mask_threshold}"
  148          )
  149  
  150      def image_callback(self, msg):
  151          # ------------------------------------------------------------
  152          # Limit inference FPS
  153          # ------------------------------------------------------------
  154          self.frame_count += 1
  155  
  156          if (
  157              self.frame_count
  158              % self.process_every_n_frames
  159              != 0
  160          ):
  161              return
  162  
  163          now = time.time()
  164  
  165          if self.max_fps > 0.0:
  166              min_interval = 1.0 / self.max_fps
  167          else:
  168              min_interval = 0.0
  169  
  170          if now - self.last_inference_time < min_interval:
  171              return
  172  
  173          # ------------------------------------------------------------
  174          # Avoid overlapping inference calls
  175          # ------------------------------------------------------------
  176          if self.busy:
  177              return
  178  
  179          self.busy = True
  180          self.last_inference_time = now
  181  
  182          try:
  183              # --------------------------------------------------------
  184              # Convert ROS Image to OpenCV BGR image
  185              # --------------------------------------------------------
  186              frame = self.bridge.imgmsg_to_cv2(
  187                  msg,
  188                  desired_encoding="bgr8"
  189              )
  190  
  191              height, width = frame.shape[:2]
  192  
  193              # --------------------------------------------------------
  194              # Run YOLO segmentation
  195              # --------------------------------------------------------
  196              results = self.model.predict(
  197                  source=frame,
  198                  imgsz=self.image_size,
  199                  conf=self.confidence_threshold,
  200                  device=self.device,
  201                  verbose=False
  202              )
  203  
  204              result = results[0]
  205  
  206              # --------------------------------------------------------
  207              # Prepare output images/data
  208              # --------------------------------------------------------
  209              combined_mask = np.zeros(
  210                  (height, width),
  211                  dtype=np.uint8
  212              )
  213  
  214              debug_image = frame.copy()
  215              detections = []
  216  
  217              # --------------------------------------------------------
  218              # If no masks or boxes are detected
  219              # --------------------------------------------------------
  220              if result.masks is None or result.boxes is None:
  221                  self.publish_outputs(
  222                      msg.header,
  223                      combined_mask,
  224                      debug_image,
  225                      detections
  226                  )
  227  
  228                  return
  229  
  230              masks = result.masks.data.cpu().numpy()
  231              boxes = result.boxes
  232  
  233              # --------------------------------------------------------
  234              # Process each detected instance
  235              # --------------------------------------------------------
  236              for i in range(len(masks)):
  237                  cls_id = int(boxes.cls[i].item())
  238                  confidence = float(boxes.conf[i].item())
  239  
  240                  class_name = self.model.names.get(
  241                      cls_id,
  242                      str(cls_id)
  243                  )
  244  
  245                  x1, y1, x2, y2 = boxes.xyxy[i].cpu().numpy().astype(int)
  246  
  247                  raw_mask = masks[i]
  248  
  249                  # ----------------------------------------------------
  250                  # Resize YOLO mask to original camera image size
  251                  # ----------------------------------------------------
  252                  if raw_mask.shape[0] != height or raw_mask.shape[1] != width:
  253                      raw_mask = cv2.resize(
  254                          raw_mask,
  255                          (width, height),
  256                          interpolation=cv2.INTER_NEAREST
  257                      )
  258  
  259                  # ----------------------------------------------------
  260                  # Convert probability mask to binary mask
  261                  # ----------------------------------------------------
  262                  binary_mask = (
  263                      raw_mask > self.mask_threshold
  264                  ).astype(np.uint8) * 255
  265  
  266                  # ----------------------------------------------------
  267                  # Add this instance mask to the combined mask
  268                  # ----------------------------------------------------
  269                  combined_mask = np.maximum(
  270                      combined_mask,
  271                      binary_mask
  272                  )
  273  
  274                  mask_area = int(np.count_nonzero(binary_mask))
  275  
  276                  # ----------------------------------------------------
  277                  # Draw mask contour on debug image
  278                  # ----------------------------------------------------
  279                  contours, _ = cv2.findContours(
  280                      binary_mask,
  281                      cv2.RETR_EXTERNAL,
  282                      cv2.CHAIN_APPROX_SIMPLE
  283                  )
  284  
  285                  cv2.drawContours(
  286                      debug_image,
  287                      contours,
  288                      -1,
  289                      (0, 255, 0),
  290                      2
  291                  )
  292  
  293                  # ----------------------------------------------------
  294                  # Draw bounding box
  295                  # ----------------------------------------------------
  296                  cv2.rectangle(
  297                      debug_image,
  298                      (x1, y1),
  299                      (x2, y2),
  300                      (0, 255, 0),
  301                      2
  302                  )
  303  
  304                  # ----------------------------------------------------
  305                  # Draw label text
  306                  # ----------------------------------------------------
  307                  label = f"{class_name} {confidence:.2f}"
  308  
  309                  cv2.putText(
  310                      debug_image,
  311                      label,
  312                      (x1, max(y1 - 10, 20)),
  313                      cv2.FONT_HERSHEY_SIMPLEX,
  314                      0.6,
  315                      (0, 255, 0),
  316                      2
  317                  )
  318  
  319                  # ----------------------------------------------------
  320                  # Store machine-readable result
  321                  # ----------------------------------------------------
  322                  detections.append({
  323                      "class_id": cls_id,
  324                      "class_name": class_name,
  325                      "confidence": confidence,
  326                      "box_xyxy": [
  327                          int(x1),
  328                          int(y1),
  329                          int(x2),
  330                          int(y2)
  331                      ],
  332                      "mask_area_pixel": mask_area
  333                  })
  334  
  335              # --------------------------------------------------------
  336              # Publish all output topics
  337              # --------------------------------------------------------
  338              self.publish_outputs(
  339                  msg.header,
  340                  combined_mask,
  341                  debug_image,
  342                  detections
  343              )
  344  
  345          except Exception as e:
  346              self.get_logger().error(
  347                  f"YOLO segmentation error: {str(e)}"
  348              )
  349  
  350          finally:
  351              self.busy = False
  352  
  353      def publish_outputs(
  354          self,
  355          header,
  356          mask_image,
  357          debug_image,
  358          detections
  359      ):
  360          # ------------------------------------------------------------
  361          # Publish mask image
  362          # ------------------------------------------------------------
  363          mask_msg = self.bridge.cv2_to_imgmsg(
  364              mask_image,
  365              encoding="mono8"
  366          )
  367  
  368          mask_msg.header = header
  369          self.mask_pub.publish(mask_msg)
  370  
  371          # ------------------------------------------------------------
  372          # Publish debug image
  373          # ------------------------------------------------------------
  374          debug_msg = self.bridge.cv2_to_imgmsg(
  375              debug_image,
  376              encoding="bgr8"
  377          )
  378  
  379          debug_msg.header = header
  380          self.debug_pub.publish(debug_msg)
  381  
  382          # ------------------------------------------------------------
  383          # Publish JSON result
  384          # ------------------------------------------------------------
  385          json_msg = String()
  386          json_msg.data = json.dumps({
  387              "stamp": {
  388                  "sec": int(header.stamp.sec),
  389                  "nanosec": int(header.stamp.nanosec)
  390              },
  391              "detections": detections
  392          })
  393  
  394          self.result_pub.publish(json_msg)
  395  
  396  def main(args=None):
  397      rclpy.init(args=args)
  398  
  399      node = YoloSegmentationNode()
  400  
  401      try:
  402          rclpy.spin(node)
  403      except KeyboardInterrupt:
  404          pass
  405  
  406      node.destroy_node()
  407      rclpy.shutdown()
  408  
  409  if __name__ == "__main__":
  410      main()
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #!/usr/bin/env python3 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | import json | Python import | import json | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | import cv2 | Python import | import cv2 | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 | import numpy as np | Python import | import numpy as np | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | import rclpy | Python import | import rclpy | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 | from rclpy.node import Node | Python import | from rclpy.node import Node | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | from sensor_msgs.msg import Image | Python import | from sensor_msgs.msg import Image | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 | from std_msgs.msg import String | Python import | from std_msgs.msg import String | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 | from cv_bridge import CvBridge | Python import | from cv_bridge import CvBridge | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | from ultralytics import YOLO | Python import | from ultralytics import YOLO | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | from booster_t2_perception.paths import package_share | Python import | from booster_t2_perception.paths import package_share | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | class YoloSegmentationNode(Node): | Class definition | Binds YoloSegmentationNode with bases Node. | Class body is evaluated when the definition is reached. | YoloSegmentationNode |
| 21 | def __init__(self): | Function definition | Binds __init__ with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 22 | super().__init__("yolo_segmentation_node") | Function or method call | Applies super().__init__ to 'yolo_segmentation_node'. | Runs when YoloSegmentationNode.__init__ reaches the expression. | super().__init__ |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | # ------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 25 | # Parameters | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 26 | # ------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 27 | self.declare_parameter( | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'image_topic', '/camera/color/image_raw'. Runs in YoloSegmentationNode.__init__. | self.declare_parameter |
| 28 | "image_topic", | Statement / continuation | Contributes "image_topic", to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 29 | "/camera/color/image_raw" | Statement / continuation | Contributes "/camera/color/image_raw" to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 30 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | self.declare_parameter( | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'model_path', str(package_share() / 'models/yolov8n-seg.pt'). Runs in YoloSegmentationNode.__init__. | self.declare_parameter |
| 33 | "model_path", | Statement / continuation | Contributes "model_path", to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 34 | str(package_share() / "models/yolov8n-seg.pt") | Function or method call | Applies str to package_share() / 'models/yolov8n-seg.pt'. | Runs when YoloSegmentationNode.__init__ reaches the expression. | str |
| 35 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | self.declare_parameter("confidence_threshold", 0.40) | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'confidence_threshold', 0.4. Runs in YoloSegmentationNode.__init__. | self.declare_parameter |
| 38 | self.declare_parameter("mask_threshold", 0.50) | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'mask_threshold', 0.5. Runs in YoloSegmentationNode.__init__. | self.declare_parameter |
| 39 | self.declare_parameter("image_size", 640) | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'image_size', 640. Runs in YoloSegmentationNode.__init__. | self.declare_parameter |
| 40 | self.declare_parameter("device", "cpu") | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'device', 'cpu'. Runs in YoloSegmentationNode.__init__. | self.declare_parameter |
| 41 | self.declare_parameter("max_fps", 2.0) | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'max_fps', 2.0. Runs in YoloSegmentationNode.__init__. | self.declare_parameter |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | self.image_topic = self.get_parameter( | ROS parameter lookup | Reads the current configured value. | 'image_topic'. Runs in YoloSegmentationNode.__init__. | self.get_parameter |
| 44 | "image_topic" | Statement / continuation | Contributes "image_topic" to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 45 | ).get_parameter_value().string_value | Statement / continuation | Contributes ).get_parameter_value().string_value to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | self.model_path = self.get_parameter( | ROS parameter lookup | Reads the current configured value. | 'model_path'. Runs in YoloSegmentationNode.__init__. | self.get_parameter |
| 48 | "model_path" | Statement / continuation | Contributes "model_path" to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 49 | ).get_parameter_value().string_value | Statement / continuation | Contributes ).get_parameter_value().string_value to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | self.confidence_threshold = self.get_parameter( | ROS parameter lookup | Reads the current configured value. | 'confidence_threshold'. Runs in YoloSegmentationNode.__init__. | self.get_parameter |
| 52 | "confidence_threshold" | Statement / continuation | Contributes "confidence_threshold" to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 53 | ).get_parameter_value().double_value | Statement / continuation | Contributes ).get_parameter_value().double_value to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | self.mask_threshold = self.get_parameter( | ROS parameter lookup | Reads the current configured value. | 'mask_threshold'. Runs in YoloSegmentationNode.__init__. | self.get_parameter |
| 56 | "mask_threshold" | Statement / continuation | Contributes "mask_threshold" to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 57 | ).get_parameter_value().double_value | Statement / continuation | Contributes ).get_parameter_value().double_value to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | self.image_size = self.get_parameter( | ROS parameter lookup | Reads the current configured value. | 'image_size'. Runs in YoloSegmentationNode.__init__. | self.get_parameter |
| 60 | "image_size" | Statement / continuation | Contributes "image_size" to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 61 | ).get_parameter_value().integer_value | Statement / continuation | Contributes ).get_parameter_value().integer_value to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 | self.device = self.get_parameter( | ROS parameter lookup | Reads the current configured value. | 'device'. Runs in YoloSegmentationNode.__init__. | self.get_parameter |
| 64 | "device" | Statement / continuation | Contributes "device" to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 65 | ).get_parameter_value().string_value | Statement / continuation | Contributes ).get_parameter_value().string_value to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | self.max_fps = self.get_parameter( | ROS parameter lookup | Reads the current configured value. | 'max_fps'. Runs in YoloSegmentationNode.__init__. | self.get_parameter |
| 68 | "max_fps" | Statement / continuation | Contributes "max_fps" to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 69 | ).get_parameter_value().double_value | Statement / continuation | Contributes ).get_parameter_value().double_value to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | # ------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 72 | # ROS/OpenCV bridge | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 73 | # ------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 74 | self.bridge = CvBridge() | Assignment / annotation | Updates self.bridge from CvBridge(). | Evaluated in YoloSegmentationNode.__init__; state changes may affect later calls. | self.bridge |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 | # ------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 77 | # Subscriber | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 78 | # ------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 79 | self.image_sub = self.create_subscription( | Subscription registration | Registers a reader and hands compatible received messages to the configured callback. | Image, self.image_topic, self.image_callback, 10. Runs in YoloSegmentationNode.__init__. | self.create_subscription |
| 80 | Image, | Statement / continuation | Contributes Image, to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 81 | self.image_topic, | Statement / continuation | Contributes self.image_topic, to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 82 | self.image_callback, | Statement / continuation | Contributes self.image_callback, to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 83 | 10 | Statement / continuation | Contributes 10 to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 84 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 | # ------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 87 | # Publishers | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 88 | # ------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 89 | self.mask_pub = self.create_publisher( | Publisher registration | Registers a writer with the selected message type, topic and QoS. Messages are sent by a separate publish call. | Image, '/perception/segmentation/mask_image', 10. Runs in YoloSegmentationNode.__init__. | self.create_publisher |
| 90 | Image, | Statement / continuation | Contributes Image, to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 91 | "/perception/segmentation/mask_image", | Statement / continuation | Contributes "/perception/segmentation/mask_image", to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 92 | 10 | Statement / continuation | Contributes 10 to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 93 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 94 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 95 | self.declare_parameter( | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'process_every_n_frames', 5. Runs in YoloSegmentationNode.__init__. | self.declare_parameter |
| 96 | "process_every_n_frames", | Statement / continuation | Contributes "process_every_n_frames", to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 97 | 5, | Statement / continuation | Contributes 5, to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 98 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 99 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 100 | self.process_every_n_frames = int( | Assignment / annotation | Updates self.process_every_n_frames from int(self.get_parameter('process_every_n_frames').value). | Evaluated in YoloSegmentationNode.__init__; state changes may affect later calls. | self.process_every_n_frames |
| 101 | self.get_parameter( | ROS parameter lookup | Reads the current configured value. | 'process_every_n_frames'. Runs in YoloSegmentationNode.__init__. | self.get_parameter |
| 102 | "process_every_n_frames" | Statement / continuation | Contributes "process_every_n_frames" to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 103 | ).value | Statement / continuation | Contributes ).value to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 104 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 105 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 106 | if self.process_every_n_frames &lt; 1: | Conditional | Checks self.process_every_n_frames &lt; 1. | Only the matching branch executes in YoloSegmentationNode.__init__. | Branch body |
| 107 | self.process_every_n_frames = 1 | Assignment / annotation | Updates self.process_every_n_frames from 1. | Evaluated in YoloSegmentationNode.__init__; state changes may affect later calls. | self.process_every_n_frames |
| 108 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 109 | self.frame_count = 0 | Assignment / annotation | Updates self.frame_count from 0. | Evaluated in YoloSegmentationNode.__init__; state changes may affect later calls. | self.frame_count |
| 110 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 111 | self.debug_pub = self.create_publisher( | Publisher registration | Registers a writer with the selected message type, topic and QoS. Messages are sent by a separate publish call. | Image, '/perception/segmentation/debug_image', 10. Runs in YoloSegmentationNode.__init__. | self.create_publisher |
| 112 | Image, | Statement / continuation | Contributes Image, to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 113 | "/perception/segmentation/debug_image", | Statement / continuation | Contributes "/perception/segmentation/debug_image", to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 114 | 10 | Statement / continuation | Contributes 10 to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 115 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 116 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 117 | self.result_pub = self.create_publisher( | Publisher registration | Registers a writer with the selected message type, topic and QoS. Messages are sent by a separate publish call. | String, '/perception/segmentation/result_json', 10. Runs in YoloSegmentationNode.__init__. | self.create_publisher |
| 118 | String, | Statement / continuation | Contributes String, to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 119 | "/perception/segmentation/result_json", | Statement / continuation | Contributes "/perception/segmentation/result_json", to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 120 | 10 | Statement / continuation | Contributes 10 to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 121 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 122 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 123 | # ------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 124 | # Load YOLO segmentation model | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 125 | # ------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 126 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to f'Loading YOLO segmentation model: {self.model_path}'. | Runs when YoloSegmentationNode.__init__ reaches the expression. | self.get_logger().info |
| 127 | f"Loading YOLO segmentation model: {self.model_path}" | Statement / continuation | Contributes f"Loading YOLO segmentation model: {self.model_path}" to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 128 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 129 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 130 | self.model = YOLO(self.model_path) | Assignment / annotation | Updates self.model from YOLO(self.model_path). | Evaluated in YoloSegmentationNode.__init__; state changes may affect later calls. | self.model |
| 131 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 132 | # ------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 133 | # Runtime control | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 134 | # ------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 135 | self.last_inference_time = 0.0 | Assignment / annotation | Updates self.last_inference_time from 0.0. | Evaluated in YoloSegmentationNode.__init__; state changes may affect later calls. | self.last_inference_time |
| 136 | self.busy = False | Assignment / annotation | Updates self.busy from False. | Evaluated in YoloSegmentationNode.__init__; state changes may affect later calls. | self.busy |
| 137 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 138 | self.get_logger().info("yolo_segmentation_node started") | Function or method call | Applies self.get_logger().info to 'yolo_segmentation_node started'. | Runs when YoloSegmentationNode.__init__ reaches the expression. | self.get_logger().info |
| 139 | self.get_logger().info(f"Subscribed image topic: {self.image_topic}") | Function or method call | Applies self.get_logger().info to f'Subscribed image topic: {self.image_topic}'. | Runs when YoloSegmentationNode.__init__ reaches the expression. | self.get_logger().info |
| 140 | self.get_logger().info(f"Model path: {self.model_path}") | Function or method call | Applies self.get_logger().info to f'Model path: {self.model_path}'. | Runs when YoloSegmentationNode.__init__ reaches the expression. | self.get_logger().info |
| 141 | self.get_logger().info(f"Device: {self.device}") | Function or method call | Applies self.get_logger().info to f'Device: {self.device}'. | Runs when YoloSegmentationNode.__init__ reaches the expression. | self.get_logger().info |
| 142 | self.get_logger().info(f"Max FPS: {self.max_fps}") | Function or method call | Applies self.get_logger().info to f'Max FPS: {self.max_fps}'. | Runs when YoloSegmentationNode.__init__ reaches the expression. | self.get_logger().info |
| 143 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to f'Confidence threshold: {self.confidence_threshold}'. | Runs when YoloSegmentationNode.__init__ reaches the expression. | self.get_logger().info |
| 144 | f"Confidence threshold: {self.confidence_threshold}" | Statement / continuation | Contributes f"Confidence threshold: {self.confidence_threshold}" to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 145 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 146 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to f'Mask threshold: {self.mask_threshold}'. | Runs when YoloSegmentationNode.__init__ reaches the expression. | self.get_logger().info |
| 147 | f"Mask threshold: {self.mask_threshold}" | Statement / continuation | Contributes f"Mask threshold: {self.mask_threshold}" to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 148 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 149 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 150 | def image_callback(self, msg): | Function definition | Binds image_callback with arguments self, msg . | Defines the callable during module or class initialization; body runs on invocation. | image_callback |
| 151 | # ------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 152 | # Limit inference FPS | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 153 | # ------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 154 | self.frame_count += 1 | Assignment / annotation | Updates self.frame_count from 1. | Evaluated in YoloSegmentationNode.image_callback; state changes may affect later calls. | self.frame_count |
| 155 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 156 | if ( | Conditional | Checks self.frame_count % self.process_every_n_frames != 0. | Only the matching branch executes in YoloSegmentationNode.image_callback. | Branch body |
| 157 | self.frame_count | Statement / continuation | Contributes self.frame_count to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 158 | % self.process_every_n_frames | Statement / continuation | Contributes % self.process_every_n_frames to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 159 | != 0 | Statement / continuation | Contributes != 0 to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 160 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 161 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 162 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 163 | now = time.time() | Assignment / annotation | Updates now from time.time(). | Evaluated in YoloSegmentationNode.image_callback; state changes may affect later calls. | now |
| 164 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 165 | if self.max_fps &gt; 0.0: | Conditional | Checks self.max_fps &gt; 0.0. | Only the matching branch executes in YoloSegmentationNode.image_callback. | Branch body |
| 166 | min_interval = 1.0 / self.max_fps | Assignment / annotation | Updates min_interval from 1.0 / self.max_fps. | Evaluated in YoloSegmentationNode.image_callback; state changes may affect later calls. | min_interval |
| 167 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 168 | min_interval = 0.0 | Assignment / annotation | Updates min_interval from 0.0. | Evaluated in YoloSegmentationNode.image_callback; state changes may affect later calls. | min_interval |
| 169 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 170 | if now - self.last_inference_time &lt; min_interval: | Conditional | Checks now - self.last_inference_time &lt; min_interval. | Only the matching branch executes in YoloSegmentationNode.image_callback. | Branch body |
| 171 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 172 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 173 | # ------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 174 | # Avoid overlapping inference calls | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 175 | # ------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 176 | if self.busy: | Conditional | Checks self.busy. | Only the matching branch executes in YoloSegmentationNode.image_callback. | Branch body |
| 177 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 178 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 179 | self.busy = True | Assignment / annotation | Updates self.busy from True. | Evaluated in YoloSegmentationNode.image_callback; state changes may affect later calls. | self.busy |
| 180 | self.last_inference_time = now | Assignment / annotation | Updates self.last_inference_time from now. | Evaluated in YoloSegmentationNode.image_callback; state changes may affect later calls. | self.last_inference_time |
| 181 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 182 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 183 | # -------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 184 | # Convert ROS Image to OpenCV BGR image | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 185 | # -------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 186 | frame = self.bridge.imgmsg_to_cv2( | Assignment / annotation | Updates frame from self.bridge.imgmsg_to_cv2(msg, desired_encoding='bgr8'). | Evaluated in YoloSegmentationNode.image_callback; state changes may affect later calls. | frame |
| 187 | msg, | Statement / continuation | Contributes msg, to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 188 | desired_encoding="bgr8" | Statement / continuation | Contributes desired_encoding="bgr8" to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 189 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 190 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 191 | height, width = frame.shape[:2] | Assignment / annotation | Updates (height, width) from frame.shape[:2]. | Evaluated in YoloSegmentationNode.image_callback; state changes may affect later calls. | (height, width) |
| 192 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 193 | # -------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 194 | # Run YOLO segmentation | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 195 | # -------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 196 | results = self.model.predict( | Assignment / annotation | Updates results from self.model.predict(source=frame, imgsz=self.image_size, conf=self.confidence_threshold, device=self.device, verbose=False). | Evaluated in YoloSegmentationNode.image_callback; state changes may affect later calls. | results |
| 197 | source=frame, | Statement / continuation | Contributes source=frame, to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 198 | imgsz=self.image_size, | Statement / continuation | Contributes imgsz=self.image_size, to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 199 | conf=self.confidence_threshold, | Statement / continuation | Contributes conf=self.confidence_threshold, to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 200 | device=self.device, | Statement / continuation | Contributes device=self.device, to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 201 | verbose=False | Statement / continuation | Contributes verbose=False to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 202 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 203 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 204 | result = results[0] | Assignment / annotation | Updates result from results[0]. | Evaluated in YoloSegmentationNode.image_callback; state changes may affect later calls. | result |
| 205 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 206 | # -------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 207 | # Prepare output images/data | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 208 | # -------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 209 | combined_mask = np.zeros( | Assignment / annotation | Updates combined_mask from np.zeros((height, width), dtype=np.uint8). | Evaluated in YoloSegmentationNode.image_callback; state changes may affect later calls. | combined_mask |
| 210 | (height, width), | Statement / continuation | Contributes (height, width), to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 211 | dtype=np.uint8 | Statement / continuation | Contributes dtype=np.uint8 to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 212 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 213 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 214 | debug_image = frame.copy() | Assignment / annotation | Updates debug_image from frame.copy(). | Evaluated in YoloSegmentationNode.image_callback; state changes may affect later calls. | debug_image |
| 215 | detections = [] | Assignment / annotation | Updates detections from []. | Evaluated in YoloSegmentationNode.image_callback; state changes may affect later calls. | detections |
| 216 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 217 | # -------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 218 | # If no masks or boxes are detected | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 219 | # -------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 220 | if result.masks is None or result.boxes is None: | Conditional | Checks result.masks is None or result.boxes is None. | Only the matching branch executes in YoloSegmentationNode.image_callback. | Branch body |
| 221 | self.publish_outputs( | Function or method call | Applies self.publish_outputs to msg.header, combined_mask, debug_image, detections. | Runs when YoloSegmentationNode.image_callback reaches the expression. | self.publish_outputs |
| 222 | msg.header, | Statement / continuation | Contributes msg.header, to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 223 | combined_mask, | Statement / continuation | Contributes combined_mask, to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 224 | debug_image, | Statement / continuation | Contributes debug_image, to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 225 | detections | Statement / continuation | Contributes detections to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 226 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 227 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 228 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 229 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 230 | masks = result.masks.data.cpu().numpy() | Assignment / annotation | Updates masks from result.masks.data.cpu().numpy(). | Evaluated in YoloSegmentationNode.image_callback; state changes may affect later calls. | masks |
| 231 | boxes = result.boxes | Assignment / annotation | Updates boxes from result.boxes. | Evaluated in YoloSegmentationNode.image_callback; state changes may affect later calls. | boxes |
| 232 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 233 | # -------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 234 | # Process each detected instance | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 235 | # -------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 236 | for i in range(len(masks)): | Iteration | Binds i for members of range(len(masks)). | Repeats the enclosed operations in YoloSegmentationNode.image_callback. | Loop body |
| 237 | cls_id = int(boxes.cls[i].item()) | Assignment / annotation | Updates cls_id from int(boxes.cls[i].item()). | Evaluated in YoloSegmentationNode.image_callback; state changes may affect later calls. | cls_id |
| 238 | confidence = float(boxes.conf[i].item()) | Assignment / annotation | Updates confidence from float(boxes.conf[i].item()). | Evaluated in YoloSegmentationNode.image_callback; state changes may affect later calls. | confidence |
| 239 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 240 | class_name = self.model.names.get( | Assignment / annotation | Updates class_name from self.model.names.get(cls_id, str(cls_id)). | Evaluated in YoloSegmentationNode.image_callback; state changes may affect later calls. | class_name |
| 241 | cls_id, | Statement / continuation | Contributes cls_id, to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 242 | str(cls_id) | Function or method call | Applies str to cls_id. | Runs when YoloSegmentationNode.image_callback reaches the expression. | str |
| 243 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 244 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 245 | x1, y1, x2, y2 = boxes.xyxy[i].cpu().numpy().astype(int) | Assignment / annotation | Updates (x1, y1, x2, y2) from boxes.xyxy[i].cpu().numpy().astype(int). | Evaluated in YoloSegmentationNode.image_callback; state changes may affect later calls. | (x1, y1, x2, y2) |
| 246 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 247 | raw_mask = masks[i] | Assignment / annotation | Updates raw_mask from masks[i]. | Evaluated in YoloSegmentationNode.image_callback; state changes may affect later calls. | raw_mask |
| 248 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 249 | # ---------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 250 | # Resize YOLO mask to original camera image size | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 251 | # ---------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 252 | if raw_mask.shape[0] != height or raw_mask.shape[1] != width: | Conditional | Checks raw_mask.shape[0] != height or raw_mask.shape[1] != width. | Only the matching branch executes in YoloSegmentationNode.image_callback. | Branch body |
| 253 | raw_mask = cv2.resize( | Assignment / annotation | Updates raw_mask from cv2.resize(raw_mask, (width, height), interpolation=cv2.INTER_NEAREST). | Evaluated in YoloSegmentationNode.image_callback; state changes may affect later calls. | raw_mask |
| 254 | raw_mask, | Statement / continuation | Contributes raw_mask, to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 255 | (width, height), | Statement / continuation | Contributes (width, height), to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 256 | interpolation=cv2.INTER_NEAREST | Statement / continuation | Contributes interpolation=cv2.INTER_NEAREST to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 257 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 258 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 259 | # ---------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 260 | # Convert probability mask to binary mask | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 261 | # ---------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 262 | binary_mask = ( | Assignment / annotation | Updates binary_mask from (raw_mask &gt; self.mask_threshold).astype(np.uint8) * 255. | Evaluated in YoloSegmentationNode.image_callback; state changes may affect later calls. | binary_mask |
| 263 | raw_mask &gt; self.mask_threshold | Statement / continuation | Contributes raw_mask &gt; self.mask_threshold to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 264 | ).astype(np.uint8) * 255 | Statement / continuation | Contributes ).astype(np.uint8) * 255 to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 265 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 266 | # ---------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 267 | # Add this instance mask to the combined mask | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 268 | # ---------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 269 | combined_mask = np.maximum( | Assignment / annotation | Updates combined_mask from np.maximum(combined_mask, binary_mask). | Evaluated in YoloSegmentationNode.image_callback; state changes may affect later calls. | combined_mask |
| 270 | combined_mask, | Statement / continuation | Contributes combined_mask, to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 271 | binary_mask | Statement / continuation | Contributes binary_mask to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 272 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 273 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 274 | mask_area = int(np.count_nonzero(binary_mask)) | Assignment / annotation | Updates mask_area from int(np.count_nonzero(binary_mask)). | Evaluated in YoloSegmentationNode.image_callback; state changes may affect later calls. | mask_area |
| 275 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 276 | # ---------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 277 | # Draw mask contour on debug image | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 278 | # ---------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 279 | contours, _ = cv2.findContours( | Assignment / annotation | Updates (contours, _) from cv2.findContours(binary_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE). | Evaluated in YoloSegmentationNode.image_callback; state changes may affect later calls. | (contours, _) |
| 280 | binary_mask, | Statement / continuation | Contributes binary_mask, to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 281 | cv2.RETR_EXTERNAL, | Statement / continuation | Contributes cv2.RETR_EXTERNAL, to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 282 | cv2.CHAIN_APPROX_SIMPLE | Statement / continuation | Contributes cv2.CHAIN_APPROX_SIMPLE to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 283 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 284 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 285 | cv2.drawContours( | Function or method call | Applies cv2.drawContours to debug_image, contours, -1, (0, 255, 0), 2. | Runs when YoloSegmentationNode.image_callback reaches the expression. | cv2.drawContours |
| 286 | debug_image, | Statement / continuation | Contributes debug_image, to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 287 | contours, | Statement / continuation | Contributes contours, to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 288 | -1, | Statement / continuation | Contributes -1, to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 289 | (0, 255, 0), | Statement / continuation | Contributes (0, 255, 0), to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 290 | 2 | Statement / continuation | Contributes 2 to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 291 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 292 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 293 | # ---------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 294 | # Draw bounding box | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 295 | # ---------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 296 | cv2.rectangle( | Function or method call | Applies cv2.rectangle to debug_image, (x1, y1), (x2, y2), (0, 255, 0), 2. | Runs when YoloSegmentationNode.image_callback reaches the expression. | cv2.rectangle |
| 297 | debug_image, | Statement / continuation | Contributes debug_image, to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 298 | (x1, y1), | Statement / continuation | Contributes (x1, y1), to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 299 | (x2, y2), | Statement / continuation | Contributes (x2, y2), to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 300 | (0, 255, 0), | Statement / continuation | Contributes (0, 255, 0), to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 301 | 2 | Statement / continuation | Contributes 2 to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 302 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 303 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 304 | # ---------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 305 | # Draw label text | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 306 | # ---------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 307 | label = f"{class_name} {confidence:.2f}" | Assignment / annotation | Updates label from f'{class_name} {confidence:.2f}'. | Evaluated in YoloSegmentationNode.image_callback; state changes may affect later calls. | label |
| 308 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 309 | cv2.putText( | Function or method call | Applies cv2.putText to debug_image, label, (x1, max(y1 - 10, 20)), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2. | Runs when YoloSegmentationNode.image_callback reaches the expression. | cv2.putText |
| 310 | debug_image, | Statement / continuation | Contributes debug_image, to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 311 | label, | Statement / continuation | Contributes label, to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 312 | (x1, max(y1 - 10, 20)), | Function or method call | Applies max to y1 - 10, 20. | Runs when YoloSegmentationNode.image_callback reaches the expression. | max |
| 313 | cv2.FONT_HERSHEY_SIMPLEX, | Statement / continuation | Contributes cv2.FONT_HERSHEY_SIMPLEX, to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 314 | 0.6, | Statement / continuation | Contributes 0.6, to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 315 | (0, 255, 0), | Statement / continuation | Contributes (0, 255, 0), to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 316 | 2 | Statement / continuation | Contributes 2 to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 317 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 318 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 319 | # ---------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 320 | # Store machine-readable result | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 321 | # ---------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 322 | detections.append({ | Function or method call | Applies detections.append to {'class_id': cls_id, 'class_name': class_name, 'confidence': confidence, 'box_xyxy': [int(x1), int(y1), int(x2), int(y2)], 'mask_area_pixel': ma…. | Runs when YoloSegmentationNode.image_callback reaches the expression. | detections.append |
| 323 | "class_id": cls_id, | Statement / continuation | Contributes "class_id": cls_id, to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 324 | "class_name": class_name, | Statement / continuation | Contributes "class_name": class_name, to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 325 | "confidence": confidence, | Statement / continuation | Contributes "confidence": confidence, to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 326 | "box_xyxy": [ | Statement / continuation | Contributes "box_xyxy": [ to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 327 | int(x1), | Function or method call | Applies int to x1. | Runs when YoloSegmentationNode.image_callback reaches the expression. | int |
| 328 | int(y1), | Function or method call | Applies int to y1. | Runs when YoloSegmentationNode.image_callback reaches the expression. | int |
| 329 | int(x2), | Function or method call | Applies int to x2. | Runs when YoloSegmentationNode.image_callback reaches the expression. | int |
| 330 | int(y2) | Function or method call | Applies int to y2. | Runs when YoloSegmentationNode.image_callback reaches the expression. | int |
| 331 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 332 | "mask_area_pixel": mask_area | Statement / continuation | Contributes "mask_area_pixel": mask_area to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 333 | }) | Statement / continuation | Contributes }) to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 334 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 335 | # -------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 336 | # Publish all output topics | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 337 | # -------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 338 | self.publish_outputs( | Function or method call | Applies self.publish_outputs to msg.header, combined_mask, debug_image, detections. | Runs when YoloSegmentationNode.image_callback reaches the expression. | self.publish_outputs |
| 339 | msg.header, | Statement / continuation | Contributes msg.header, to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 340 | combined_mask, | Statement / continuation | Contributes combined_mask, to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 341 | debug_image, | Statement / continuation | Contributes debug_image, to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 342 | detections | Statement / continuation | Contributes detections to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 343 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 344 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 345 | except Exception as e: | Statement / continuation | Contributes except Exception as e: to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 346 | self.get_logger().error( | Function or method call | Applies self.get_logger().error to f'YOLO segmentation error: {str(e)}'. | Runs when YoloSegmentationNode.image_callback reaches the expression. | self.get_logger().error |
| 347 | f"YOLO segmentation error: {str(e)}" | Function or method call | Applies str to e. | Runs when YoloSegmentationNode.image_callback reaches the expression. | str |
| 348 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 349 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 350 | finally: | Statement / continuation | Contributes finally: to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 351 | self.busy = False | Assignment / annotation | Updates self.busy from False. | Evaluated in YoloSegmentationNode.image_callback; state changes may affect later calls. | self.busy |
| 352 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 353 | def publish_outputs( | Function definition | Binds publish_outputs with arguments self, header, mask_image, debug_image, detections . | Defines the callable during module or class initialization; body runs on invocation. | publish_outputs |
| 354 | self, | Statement / continuation | Contributes self, to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.publish_outputs; effects depend on adjacent lines. | Enclosing construct |
| 355 | header, | Statement / continuation | Contributes header, to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.publish_outputs; effects depend on adjacent lines. | Enclosing construct |
| 356 | mask_image, | Statement / continuation | Contributes mask_image, to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.publish_outputs; effects depend on adjacent lines. | Enclosing construct |
| 357 | debug_image, | Statement / continuation | Contributes debug_image, to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.publish_outputs; effects depend on adjacent lines. | Enclosing construct |
| 358 | detections | Statement / continuation | Contributes detections to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.publish_outputs; effects depend on adjacent lines. | Enclosing construct |
| 359 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.publish_outputs; effects depend on adjacent lines. | Enclosing construct |
| 360 | # ------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 361 | # Publish mask image | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 362 | # ------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 363 | mask_msg = self.bridge.cv2_to_imgmsg( | Assignment / annotation | Updates mask_msg from self.bridge.cv2_to_imgmsg(mask_image, encoding='mono8'). | Evaluated in YoloSegmentationNode.publish_outputs; state changes may affect later calls. | mask_msg |
| 364 | mask_image, | Statement / continuation | Contributes mask_image, to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.publish_outputs; effects depend on adjacent lines. | Enclosing construct |
| 365 | encoding="mono8" | Statement / continuation | Contributes encoding="mono8" to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.publish_outputs; effects depend on adjacent lines. | Enclosing construct |
| 366 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 367 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 368 | mask_msg.header = header | Assignment / annotation | Updates mask_msg.header from header. | Evaluated in YoloSegmentationNode.publish_outputs; state changes may affect later calls. | mask_msg.header |
| 369 | self.mask_pub.publish(mask_msg) | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | mask_msg. Runs in YoloSegmentationNode.publish_outputs. | self.mask_pub.publish |
| 370 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 371 | # ------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 372 | # Publish debug image | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 373 | # ------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 374 | debug_msg = self.bridge.cv2_to_imgmsg( | Assignment / annotation | Updates debug_msg from self.bridge.cv2_to_imgmsg(debug_image, encoding='bgr8'). | Evaluated in YoloSegmentationNode.publish_outputs; state changes may affect later calls. | debug_msg |
| 375 | debug_image, | Statement / continuation | Contributes debug_image, to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.publish_outputs; effects depend on adjacent lines. | Enclosing construct |
| 376 | encoding="bgr8" | Statement / continuation | Contributes encoding="bgr8" to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.publish_outputs; effects depend on adjacent lines. | Enclosing construct |
| 377 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 378 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 379 | debug_msg.header = header | Assignment / annotation | Updates debug_msg.header from header. | Evaluated in YoloSegmentationNode.publish_outputs; state changes may affect later calls. | debug_msg.header |
| 380 | self.debug_pub.publish(debug_msg) | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | debug_msg. Runs in YoloSegmentationNode.publish_outputs. | self.debug_pub.publish |
| 381 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 382 | # ------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 383 | # Publish JSON result | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 384 | # ------------------------------------------------------------ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 385 | json_msg = String() | Assignment / annotation | Updates json_msg from String(). | Evaluated in YoloSegmentationNode.publish_outputs; state changes may affect later calls. | json_msg |
| 386 | json_msg.data = json.dumps({ | Assignment / annotation | Updates json_msg.data from json.dumps({'stamp': {'sec': int(header.stamp.sec), 'nanosec': int(header.stamp.nanosec)}, 'detections': detections}). | Evaluated in YoloSegmentationNode.publish_outputs; state changes may affect later calls. | json_msg.data |
| 387 | "stamp": { | Statement / continuation | Contributes "stamp": { to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.publish_outputs; effects depend on adjacent lines. | Enclosing construct |
| 388 | "sec": int(header.stamp.sec), | Function or method call | Applies int to header.stamp.sec. | Runs when YoloSegmentationNode.publish_outputs reaches the expression. | int |
| 389 | "nanosec": int(header.stamp.nanosec) | Function or method call | Applies int to header.stamp.nanosec. | Runs when YoloSegmentationNode.publish_outputs reaches the expression. | int |
| 390 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 391 | "detections": detections | Statement / continuation | Contributes "detections": detections to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.publish_outputs; effects depend on adjacent lines. | Enclosing construct |
| 392 | }) | Statement / continuation | Contributes }) to the surrounding expression, declaration or configuration. | Interpreted in YoloSegmentationNode.publish_outputs; effects depend on adjacent lines. | Enclosing construct |
| 393 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 394 | self.result_pub.publish(json_msg) | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | json_msg. Runs in YoloSegmentationNode.publish_outputs. | self.result_pub.publish |
| 395 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 396 | def main(args=None): | Function definition | Binds main with arguments args=None . | Defines the callable during module or class initialization; body runs on invocation. | main |
| 397 | rclpy.init(args=args) | Function or method call | Applies rclpy.init to the configured arguments. | Runs when main reaches the expression. | rclpy.init |
| 398 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 399 | node = YoloSegmentationNode() | Assignment / annotation | Updates node from YoloSegmentationNode(). | Evaluated in main; state changes may affect later calls. | node |
| 400 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 401 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 402 | rclpy.spin(node) | API call | Invokes rclpy.spin with the resolved arguments. | node. Runs in main. | rclpy.spin |
| 403 | except KeyboardInterrupt: | Statement / continuation | Contributes except KeyboardInterrupt: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 404 | pass | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 405 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 406 | node.destroy_node() | Function or method call | Applies node.destroy_node to the configured arguments. | Runs when main reaches the expression. | node.destroy_node |
| 407 | rclpy.shutdown() | Function or method call | Applies rclpy.shutdown to the configured arguments. | Runs when main reaches the expression. | rclpy.shutdown |
| 408 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 409 | if __name__ == "__main__": | Conditional | Checks __name__ == '__main__'. | Only the matching branch executes in module / file scope. | Branch body |
| 410 | main() | Function or method call | Applies main to the configured arguments. | Runs when module / file scope reaches the expression. | main |

<a id="f-b3c88a5ec7a0ed"></a>

#### 10.70 Booster_T2/ros2_ws/src/booster_t2_perception/config/camera.yaml

- Package and format booster_t2_perception · yaml · mode depends on caller. 13 lines.
- Role camera — ROS 2 node, interface, configuration or launch support.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by [Booster_T2/ros2_ws/src/booster_t2_perception/launch/combined_perception.launch.py](#f-f105af5b363658), [Booster_T2/ros2_ws/src/booster_t2_perception/launch/yolo_perception.launch.py](#f-f834af64f6229a).

**Original source with line numbers**

```yaml
    1  fake_camera_node:
    2    ros__parameters:
    3  
    4      mode: "image"
    5  
    6      width: 640
    7      height: 480
    8  
    9      fps: 10.0
   10  
   11      sequence_interval: 3.0
   12  
   13      source: ""
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | fake_camera_node: | Configuration field | Sets fake_camera_node to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2 | ros__parameters: | Configuration field | Sets ros__parameters to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | mode: "image" | Configuration field | Sets mode to "image". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | width: 640 | Configuration field | Sets width to 640. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 7 | height: 480 | Configuration field | Sets height to 480. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | fps: 10.0 | Configuration field | Sets fps to 10.0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | sequence_interval: 3.0 | Configuration field | Sets sequence_interval to 3.0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | source: "" | Configuration field | Sets source to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |

<a id="f-ef84bb336b7d19"></a>

#### 10.71 Booster_T2/ros2_ws/src/booster_t2_perception/config/face_detector.yaml

- Package and format booster_t2_perception · yaml · mode depends on caller. 36 lines.
- Role face detector — ROS 2 node, interface, configuration or launch support.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```yaml
    1  face_detector_node:
    2    ros__parameters:
    3  
    4      # ----------------------------------------------------------
    5      # Camera
    6      # ----------------------------------------------------------
    7  
    8      camera_topic: "/camera/color/image_raw"
    9  
   10      # ----------------------------------------------------------
   11      # Outputs
   12      # ----------------------------------------------------------
   13  
   14      faces_topic: "/humanoid/perception/faces"
   15  
   16      debug_image_topic: "/humanoid/perception/face_detection/image"
   17  
   18      # ----------------------------------------------------------
   19      # InsightFace
   20      # ----------------------------------------------------------
   21  
   22      model_root: ""
   23  
   24      model_name: "buffalo_l"
   25  
   26      det_size: 640
   27  
   28      detection_threshold: 0.50
   29  
   30      # ----------------------------------------------------------
   31      # Runtime
   32      # ----------------------------------------------------------
   33  
   34      publish_debug_image: true
   35  
   36      process_every_n_frames: 1
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | face_detector_node: | Configuration field | Sets face_detector_node to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2 | ros__parameters: | Configuration field | Sets ros__parameters to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | # ---------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 5 | # Camera | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 6 | # ---------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | camera_topic: "/camera/color/image_raw" | Configuration field | Sets camera_topic to "/camera/color/image_raw". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | # ---------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 11 | # Outputs | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 12 | # ---------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | faces_topic: "/humanoid/perception/faces" | Configuration field | Sets faces_topic to "/humanoid/perception/faces". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | debug_image_topic: "/humanoid/perception/face_detection/image" | Configuration field | Sets debug_image_topic to "/humanoid/perception/face_detection/image". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | # ---------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 19 | # InsightFace | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 20 | # ---------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | model_root: "" | Configuration field | Sets model_root to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | model_name: "buffalo_l" | Configuration field | Sets model_name to "buffalo_l". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | det_size: 640 | Configuration field | Sets det_size to 640. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | detection_threshold: 0.50 | Configuration field | Sets detection_threshold to 0.50. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | # ---------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 31 | # Runtime | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 32 | # ---------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | publish_debug_image: true | Configuration field | Sets publish_debug_image to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | process_every_n_frames: 1 | Configuration field | Sets process_every_n_frames to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |

<a id="f-67ad67e922681f"></a>

#### 10.72 Booster_T2/ros2_ws/src/booster_t2_perception/config/fake_camera.yaml

- Package and format booster_t2_perception · yaml · mode depends on caller. 10 lines.
- Role fake camera — ROS 2 node, interface, configuration or launch support.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```yaml
    1  fake_camera_node:
    2    ros__parameters:
    3  
    4      image_hold_sec: 3.0
    5  
    6      publish_rate_hz: 10.0
    7  
    8      output_topic: "/camera/waist/color/image_raw"
    9  
   10      frame_id: "camera_color_optical_frame"
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | fake_camera_node: | Configuration field | Sets fake_camera_node to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2 | ros__parameters: | Configuration field | Sets ros__parameters to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | image_hold_sec: 3.0 | Configuration field | Sets image_hold_sec to 3.0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | publish_rate_hz: 10.0 | Configuration field | Sets publish_rate_hz to 10.0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | output_topic: "/camera/waist/color/image_raw" | Configuration field | Sets output_topic to "/camera/waist/color/image_raw". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | frame_id: "camera_color_optical_frame" | Configuration field | Sets frame_id to "camera_color_optical_frame". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |

<a id="f-786a4bf6cc53a4"></a>

#### 10.73 Booster_T2/ros2_ws/src/booster_t2_perception/config/image_debug.yaml

- Package and format booster_t2_perception · yaml · mode depends on caller. 4 lines.
- Role image debug — ROS 2 node, interface, configuration or launch support.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```yaml
    1  image_debug_node:
    2    ros__parameters:
    3      input_topic: "/camera/color/image_raw"
    4      debug_image_topic: "/perception/debug_image"
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | image_debug_node: | Configuration field | Sets image_debug_node to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2 | ros__parameters: | Configuration field | Sets ros__parameters to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3 | input_topic: "/camera/color/image_raw" | Configuration field | Sets input_topic to "/camera/color/image_raw". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 4 | debug_image_topic: "/perception/debug_image" | Configuration field | Sets debug_image_topic to "/perception/debug_image". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |

<a id="f-6bbe703ef689fb"></a>

#### 10.74 Booster_T2/ros2_ws/src/booster_t2_perception/config/object_detection.yaml

- Package and format booster_t2_perception · yaml · mode depends on caller. 21 lines.
- Role object detection — ROS 2 node, interface, configuration or launch support.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```yaml
    1  object_detection_node:
    2    ros__parameters:
    3  
    4      # --------------------------------------------------------
    5      # ROS topics
    6      # --------------------------------------------------------
    7      input_image_topic: "/camera/color/image_raw"
    8      objects_topic: "/perception/objects"
    9      debug_image_topic: "/perception/debug_image"
   10  
   11      # --------------------------------------------------------
   12      # YOLO inference
   13      # --------------------------------------------------------
   14      confidence_threshold: 0.60
   15      image_size: 640
   16      process_every_n_frames: 1
   17  
   18      # --------------------------------------------------------
   19      # Debug
   20      # --------------------------------------------------------
   21      publish_debug_image: true
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | object_detection_node: | Configuration field | Sets object_detection_node to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2 | ros__parameters: | Configuration field | Sets ros__parameters to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | # -------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 5 | # ROS topics | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 6 | # -------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 7 | input_image_topic: "/camera/color/image_raw" | Configuration field | Sets input_image_topic to "/camera/color/image_raw". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 8 | objects_topic: "/perception/objects" | Configuration field | Sets objects_topic to "/perception/objects". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 9 | debug_image_topic: "/perception/debug_image" | Configuration field | Sets debug_image_topic to "/perception/debug_image". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | # -------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 12 | # YOLO inference | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 13 | # -------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 14 | confidence_threshold: 0.60 | Configuration field | Sets confidence_threshold to 0.60. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 15 | image_size: 640 | Configuration field | Sets image_size to 640. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 16 | process_every_n_frames: 1 | Configuration field | Sets process_every_n_frames to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | # -------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 19 | # Debug | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 20 | # -------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 21 | publish_debug_image: true | Configuration field | Sets publish_debug_image to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |

<a id="f-f146850ffad36c"></a>

#### 10.75 Booster_T2/ros2_ws/src/booster_t2_perception/config/ocr.yaml

- Package and format booster_t2_perception · yaml · mode depends on caller. 25 lines.
- Role ocr — ROS 2 node, interface, configuration or launch support.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by [Booster_T2/ros2_ws/src/booster_t2_perception/launch/combined_perception.launch.py](#f-f105af5b363658).

**Original source with line numbers**

```yaml
    1  ocr_node:
    2    ros__parameters:
    3  
    4      # 01. ROS 2 topics
    5  
    6      image_topic: "/camera/image_raw"
    7      result_topic: "/ocr/results"
    8      annotated_image_topic: "/ocr/image"
    9  
   10      # 02. OCR inference
   11  
   12      ocr_width: 480
   13      ocr_height: 360
   14      min_confidence: 0.70
   15  
   16      # 03. Continuous processing
   17  
   18      max_processing_hz: 2.0
   19      skip_duplicates: false
   20  
   21      # 04. Visualization
   22  
   23      publish_annotated_image: true
   24      font_path: ""
   25      font_size: 18
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | ocr_node: | Configuration field | Sets ocr_node to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2 | ros__parameters: | Configuration field | Sets ros__parameters to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | # 01. ROS 2 topics | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | image_topic: "/camera/image_raw" | Configuration field | Sets image_topic to "/camera/image_raw". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 7 | result_topic: "/ocr/results" | Configuration field | Sets result_topic to "/ocr/results". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 8 | annotated_image_topic: "/ocr/image" | Configuration field | Sets annotated_image_topic to "/ocr/image". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | # 02. OCR inference | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | ocr_width: 480 | Configuration field | Sets ocr_width to 480. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 13 | ocr_height: 360 | Configuration field | Sets ocr_height to 360. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 14 | min_confidence: 0.70 | Configuration field | Sets min_confidence to 0.70. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | # 03. Continuous processing | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | max_processing_hz: 2.0 | Configuration field | Sets max_processing_hz to 2.0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 19 | skip_duplicates: false | Configuration field | Sets skip_duplicates to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | # 04. Visualization | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | publish_annotated_image: true | Configuration field | Sets publish_annotated_image to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 24 | font_path: "" | Configuration field | Sets font_path to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 25 | font_size: 18 | Configuration field | Sets font_size to 18. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |

<a id="f-457371df28088c"></a>

#### 10.76 Booster_T2/ros2_ws/src/booster_t2_perception/config/yolo.yaml

- Package and format booster_t2_perception · yaml · mode depends on caller. 18 lines.
- Role yolo — ROS 2 node, interface, configuration or launch support.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by [Booster_T2/ros2_ws/src/booster_t2_perception/launch/combined_perception.launch.py](#f-f105af5b363658), [Booster_T2/ros2_ws/src/booster_t2_perception/launch/yolo_perception.launch.py](#f-f834af64f6229a).

**Original source with line numbers**

```yaml
    1  yolo_node:
    2    ros__parameters:
    3      image_topic: /camera/image_raw
    4      result_topic: /yolo/results
    5      annotated_image_topic: /yolo/image
    6      device: cuda:0
    7      image_size: 640
    8      min_confidence: 0.25
    9      iou_threshold: 0.45
   10      max_detections: 100
   11      max_processing_hz: 10.0
   12      publish_annotated_image: true
   13      skip_duplicates: false
   14      log_interval_seconds: 5.0
   15      half_precision: true
   16      max_frame_age_ms: 150.0
   17      max_result_age_ms: 200.0
   18      future_stamp_tolerance_ms: 50.0
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | yolo_node: | Configuration field | Sets yolo_node to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2 | ros__parameters: | Configuration field | Sets ros__parameters to the nested value below. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3 | image_topic: /camera/image_raw | Configuration field | Sets image_topic to /camera/image_raw. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 4 | result_topic: /yolo/results | Configuration field | Sets result_topic to /yolo/results. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 5 | annotated_image_topic: /yolo/image | Configuration field | Sets annotated_image_topic to /yolo/image. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 6 | device: cuda:0 | Configuration field | Sets device to cuda:0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 7 | image_size: 640 | Configuration field | Sets image_size to 640. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 8 | min_confidence: 0.25 | Configuration field | Sets min_confidence to 0.25. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 9 | iou_threshold: 0.45 | Configuration field | Sets iou_threshold to 0.45. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 10 | max_detections: 100 | Configuration field | Sets max_detections to 100. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 11 | max_processing_hz: 10.0 | Configuration field | Sets max_processing_hz to 10.0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 12 | publish_annotated_image: true | Configuration field | Sets publish_annotated_image to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 13 | skip_duplicates: false | Configuration field | Sets skip_duplicates to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 14 | log_interval_seconds: 5.0 | Configuration field | Sets log_interval_seconds to 5.0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 15 | half_precision: true | Configuration field | Sets half_precision to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 16 | max_frame_age_ms: 150.0 | Configuration field | Sets max_frame_age_ms to 150.0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 17 | max_result_age_ms: 200.0 | Configuration field | Sets max_result_age_ms to 200.0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 18 | future_stamp_tolerance_ms: 50.0 | Configuration field | Sets future_stamp_tolerance_ms to 50.0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |

<a id="f-f105af5b363658"></a>

#### 10.77 Booster_T2/ros2_ws/src/booster_t2_perception/launch/combined_perception.launch.py

- Package and format booster_t2_perception · python · mode depends on caller. 139 lines.
- Role ROS launch graph for combined perception.
- Entry ROS launch action.
- References [Booster_T2/dashboard/backend/app/robots/booster_t2/actions.py](part_037.md#f-c0bcadef58d2cf), [Booster_T2/dashboard/backend/app/robots/paths.py](part_039.md#f-6654ac10ffde0b), [Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/paths.py](part_002.md#f-a4a34ea45a117d), [Booster_T2/ros2_ws/src/booster_t2_perception/config/camera.yaml](#f-b3c88a5ec7a0ed), [Booster_T2/ros2_ws/src/booster_t2_perception/config/ocr.yaml](#f-f146850ffad36c), [Booster_T2/ros2_ws/src/booster_t2_perception/config/yolo.yaml](#f-457371df28088c).
- Referenced by No incoming static filename match.
- Definitions generate_launch_description L18.

**Original source with line numbers**

```python
    1  """Launch independent OCR and YOLO nodes with one camera."""
    2  
    3  from pathlib import Path
    4  
    5  from ament_index_python.packages import (
    6      get_package_share_directory,
    7  )
    8  from launch import LaunchDescription
    9  from launch.actions import DeclareLaunchArgument
   10  from launch.conditions import IfCondition
   11  from launch.substitutions import LaunchConfiguration
   12  from launch_ros.actions import Node
   13  from launch_ros.parameter_descriptions import ParameterValue
   14  
   15  from booster_t2_perception.paths import fixture_image, yolo_model
   16  
   17  
   18  def generate_launch_description():
   19  
   20      share = Path(
   21          get_package_share_directory(
   22              "booster_t2_perception"
   23          )
   24      )
   25  
   26      default_source = fixture_image("ocr/ocr_02_bilingual.jpg")
   27      default_model = yolo_model()
   28  
   29      arguments = [
   30          DeclareLaunchArgument(
   31              "use_fake_camera",
   32              default_value="true",
   33          ),
   34          DeclareLaunchArgument(
   35              "enable_ocr",
   36              default_value="true",
   37          ),
   38          DeclareLaunchArgument(
   39              "enable_yolo",
   40              default_value="true",
   41          ),
   42          DeclareLaunchArgument(
   43              "camera_mode",
   44              default_value="image",
   45          ),
   46          DeclareLaunchArgument(
   47              "camera_source",
   48              default_value=str(default_source),
   49          ),
   50          DeclareLaunchArgument(
   51              "camera_config",
   52              default_value=str(
   53                  share / "config/camera.yaml"
   54              ),
   55          ),
   56          DeclareLaunchArgument(
   57              "ocr_config",
   58              default_value=str(
   59                  share / "config/ocr.yaml"
   60              ),
   61          ),
   62          DeclareLaunchArgument(
   63              "yolo_config",
   64              default_value=str(
   65                  share / "config/yolo.yaml"
   66              ),
   67          ),
   68          DeclareLaunchArgument(
   69              "model_path",
   70              default_value=str(default_model),
   71          ),
   72          DeclareLaunchArgument(
   73              "device",
   74              default_value="cuda:0",
   75          ),
   76      ]
   77  
   78      camera = Node(
   79          package="booster_t2_perception",
   80          executable="extended_camera_node",
   81          name="fake_camera_node",
   82          output="screen",
   83          condition=IfCondition(
   84              LaunchConfiguration("use_fake_camera")
   85          ),
   86          parameters=[
   87              LaunchConfiguration("camera_config"),
   88              {
   89                  "mode": ParameterValue(
   90                      LaunchConfiguration("camera_mode"),
   91                      value_type=str,
   92                  ),
   93                  "source": ParameterValue(
   94                      LaunchConfiguration("camera_source"),
   95                      value_type=str,
   96                  ),
   97              },
   98          ],
   99      )
  100  
  101      ocr = Node(
  102          package="booster_t2_perception",
  103          executable="ocr_node",
  104          name="ocr_node",
  105          output="screen",
  106          condition=IfCondition(
  107              LaunchConfiguration("enable_ocr")
  108          ),
  109          parameters=[
  110              LaunchConfiguration("ocr_config"),
  111          ],
  112      )
  113  
  114      yolo = Node(
  115          package="booster_t2_perception",
  116          executable="yolo_node",
  117          name="yolo_node",
  118          output="screen",
  119          condition=IfCondition(
  120              LaunchConfiguration("enable_yolo")
  121          ),
  122          parameters=[
  123              LaunchConfiguration("yolo_config"),
  124              {
  125                  "model_path": ParameterValue(
  126                      LaunchConfiguration("model_path"),
  127                      value_type=str,
  128                  ),
  129                  "device": ParameterValue(
  130                      LaunchConfiguration("device"),
  131                      value_type=str,
  132                  ),
  133              },
  134          ],
  135      )
  136  
  137      return LaunchDescription(
  138          arguments + [camera, ocr, yolo]
  139      )
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Launch independent OCR and YOLO nodes with one camera.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | from ament_index_python.packages import ( | Python import | from ament_index_python.packages import get_package_share_directory | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | get_package_share_directory, | Statement / continuation | Contributes get_package_share_directory, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 8 | from launch import LaunchDescription | Python import | from launch import LaunchDescription | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 | from launch.actions import DeclareLaunchArgument | Python import | from launch.actions import DeclareLaunchArgument | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 | from launch.conditions import IfCondition | Python import | from launch.conditions import IfCondition | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 | from launch.substitutions import LaunchConfiguration | Python import | from launch.substitutions import LaunchConfiguration | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 | from launch_ros.actions import Node | Python import | from launch_ros.actions import Node | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 | from launch_ros.parameter_descriptions import ParameterValue | Python import | from launch_ros.parameter_descriptions import ParameterValue | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | from booster_t2_perception.paths import fixture_image, yolo_model | Python import | from booster_t2_perception.paths import fixture_image, yolo_model | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | def generate_launch_description(): | Function definition | Binds generate_launch_description with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | generate_launch_description |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | share = Path( | Assignment / annotation | Updates share from Path(get_package_share_directory('booster_t2_perception')). | Evaluated in generate_launch_description; state changes may affect later calls. | share |
| 21 | get_package_share_directory( | Function or method call | Applies get_package_share_directory to 'booster_t2_perception'. | Runs when generate_launch_description reaches the expression. | get_package_share_directory |
| 22 | "booster_t2_perception" | Statement / continuation | Contributes "booster_t2_perception" to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 23 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 24 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | default_source = fixture_image("ocr/ocr_02_bilingual.jpg") | Assignment / annotation | Updates default_source from fixture_image('ocr/ocr_02_bilingual.jpg'). | Evaluated in generate_launch_description; state changes may affect later calls. | default_source |
| 27 | default_model = yolo_model() | Assignment / annotation | Updates default_model from yolo_model(). | Evaluated in generate_launch_description; state changes may affect later calls. | default_model |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | arguments = [ | Assignment / annotation | Updates arguments from [DeclareLaunchArgument('use_fake_camera', default_value='true'), DeclareLaunchArgument('enable_ocr', default_value='true'), DeclareLaunchArgument('enable_yolo'…. | Evaluated in generate_launch_description; state changes may affect later calls. | arguments |
| 30 | DeclareLaunchArgument( | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'use_fake_camera', default_value='true'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 31 | "use_fake_camera", | Statement / continuation | Contributes "use_fake_camera", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 32 | default_value="true", | Statement / continuation | Contributes default_value="true", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 33 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 34 | DeclareLaunchArgument( | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'enable_ocr', default_value='true'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 35 | "enable_ocr", | Statement / continuation | Contributes "enable_ocr", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 36 | default_value="true", | Statement / continuation | Contributes default_value="true", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 37 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 38 | DeclareLaunchArgument( | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'enable_yolo', default_value='true'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 39 | "enable_yolo", | Statement / continuation | Contributes "enable_yolo", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 40 | default_value="true", | Statement / continuation | Contributes default_value="true", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 41 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 | DeclareLaunchArgument( | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'camera_mode', default_value='image'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 43 | "camera_mode", | Statement / continuation | Contributes "camera_mode", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 44 | default_value="image", | Statement / continuation | Contributes default_value="image", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 45 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 46 | DeclareLaunchArgument( | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'camera_source', default_value=str(default_source). Runs in generate_launch_description. | DeclareLaunchArgument |
| 47 | "camera_source", | Statement / continuation | Contributes "camera_source", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 48 | default_value=str(default_source), | Function or method call | Applies str to default_source. | Runs when generate_launch_description reaches the expression. | str |
| 49 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 50 | DeclareLaunchArgument( | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'camera_config', default_value=str(share / 'config/camera.yaml'). Runs in generate_launch_description. | DeclareLaunchArgument |
| 51 | "camera_config", | Statement / continuation | Contributes "camera_config", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 52 | default_value=str( | Function or method call | Applies str to share / 'config/camera.yaml'. | Runs when generate_launch_description reaches the expression. | str |
| 53 | share / "config/camera.yaml" | Statement / continuation | Contributes share / "config/camera.yaml" to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 54 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 55 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 56 | DeclareLaunchArgument( | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'ocr_config', default_value=str(share / 'config/ocr.yaml'). Runs in generate_launch_description. | DeclareLaunchArgument |
| 57 | "ocr_config", | Statement / continuation | Contributes "ocr_config", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 58 | default_value=str( | Function or method call | Applies str to share / 'config/ocr.yaml'. | Runs when generate_launch_description reaches the expression. | str |
| 59 | share / "config/ocr.yaml" | Statement / continuation | Contributes share / "config/ocr.yaml" to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 60 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 61 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 62 | DeclareLaunchArgument( | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'yolo_config', default_value=str(share / 'config/yolo.yaml'). Runs in generate_launch_description. | DeclareLaunchArgument |
| 63 | "yolo_config", | Statement / continuation | Contributes "yolo_config", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 64 | default_value=str( | Function or method call | Applies str to share / 'config/yolo.yaml'. | Runs when generate_launch_description reaches the expression. | str |
| 65 | share / "config/yolo.yaml" | Statement / continuation | Contributes share / "config/yolo.yaml" to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 66 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 67 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 68 | DeclareLaunchArgument( | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'model_path', default_value=str(default_model). Runs in generate_launch_description. | DeclareLaunchArgument |
| 69 | "model_path", | Statement / continuation | Contributes "model_path", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 70 | default_value=str(default_model), | Function or method call | Applies str to default_model. | Runs when generate_launch_description reaches the expression. | str |
| 71 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 72 | DeclareLaunchArgument( | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'device', default_value='cuda:0'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 73 | "device", | Statement / continuation | Contributes "device", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 74 | default_value="cuda:0", | Statement / continuation | Contributes default_value="cuda:0", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 75 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 76 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 77 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 78 | camera = Node( | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | package='booster_t2_perception', executable='extended_camera_node', name='fake_camera_node', output='screen', condition=IfCondition(LaunchConfiguration('use_fake_camera')), p…. Runs in generate_launch_description. | Node |
| 79 | package="booster_t2_perception", | Statement / continuation | Contributes package="booster_t2_perception", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 80 | executable="extended_camera_node", | Statement / continuation | Contributes executable="extended_camera_node", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 81 | name="fake_camera_node", | Statement / continuation | Contributes name="fake_camera_node", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 82 | output="screen", | Statement / continuation | Contributes output="screen", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 83 | condition=IfCondition( | Function or method call | Applies IfCondition to LaunchConfiguration('use_fake_camera'). | Runs when generate_launch_description reaches the expression. | IfCondition |
| 84 | LaunchConfiguration("use_fake_camera") | Function or method call | Applies LaunchConfiguration to 'use_fake_camera'. | Runs when generate_launch_description reaches the expression. | LaunchConfiguration |
| 85 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 86 | parameters=[ | Statement / continuation | Contributes parameters=[ to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 87 | LaunchConfiguration("camera_config"), | Function or method call | Applies LaunchConfiguration to 'camera_config'. | Runs when generate_launch_description reaches the expression. | LaunchConfiguration |
| 88 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 89 | "mode": ParameterValue( | API call | Invokes ParameterValue with the resolved arguments. | LaunchConfiguration('camera_mode'), value_type=str. Runs in generate_launch_description. | ParameterValue |
| 90 | LaunchConfiguration("camera_mode"), | Function or method call | Applies LaunchConfiguration to 'camera_mode'. | Runs when generate_launch_description reaches the expression. | LaunchConfiguration |
| 91 | value_type=str, | Statement / continuation | Contributes value_type=str, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 92 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 93 | "source": ParameterValue( | API call | Invokes ParameterValue with the resolved arguments. | LaunchConfiguration('camera_source'), value_type=str. Runs in generate_launch_description. | ParameterValue |
| 94 | LaunchConfiguration("camera_source"), | Function or method call | Applies LaunchConfiguration to 'camera_source'. | Runs when generate_launch_description reaches the expression. | LaunchConfiguration |
| 95 | value_type=str, | Statement / continuation | Contributes value_type=str, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 96 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 97 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 98 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 99 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 | ocr = Node( | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | package='booster_t2_perception', executable='ocr_node', name='ocr_node', output='screen', condition=IfCondition(LaunchConfiguration('enable_ocr')), parameters=[LaunchConfigur…. Runs in generate_launch_description. | Node |
| 102 | package="booster_t2_perception", | Statement / continuation | Contributes package="booster_t2_perception", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 103 | executable="ocr_node", | Statement / continuation | Contributes executable="ocr_node", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 104 | name="ocr_node", | Statement / continuation | Contributes name="ocr_node", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 105 | output="screen", | Statement / continuation | Contributes output="screen", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 106 | condition=IfCondition( | Function or method call | Applies IfCondition to LaunchConfiguration('enable_ocr'). | Runs when generate_launch_description reaches the expression. | IfCondition |
| 107 | LaunchConfiguration("enable_ocr") | Function or method call | Applies LaunchConfiguration to 'enable_ocr'. | Runs when generate_launch_description reaches the expression. | LaunchConfiguration |
| 108 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 109 | parameters=[ | Statement / continuation | Contributes parameters=[ to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 110 | LaunchConfiguration("ocr_config"), | Function or method call | Applies LaunchConfiguration to 'ocr_config'. | Runs when generate_launch_description reaches the expression. | LaunchConfiguration |
| 111 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 112 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 113 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 114 | yolo = Node( | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | package='booster_t2_perception', executable='yolo_node', name='yolo_node', output='screen', condition=IfCondition(LaunchConfiguration('enable_yolo')), parameters=[LaunchConfi…. Runs in generate_launch_description. | Node |
| 115 | package="booster_t2_perception", | Statement / continuation | Contributes package="booster_t2_perception", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 116 | executable="yolo_node", | Statement / continuation | Contributes executable="yolo_node", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 117 | name="yolo_node", | Statement / continuation | Contributes name="yolo_node", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 118 | output="screen", | Statement / continuation | Contributes output="screen", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 119 | condition=IfCondition( | Function or method call | Applies IfCondition to LaunchConfiguration('enable_yolo'). | Runs when generate_launch_description reaches the expression. | IfCondition |
| 120 | LaunchConfiguration("enable_yolo") | Function or method call | Applies LaunchConfiguration to 'enable_yolo'. | Runs when generate_launch_description reaches the expression. | LaunchConfiguration |
| 121 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 122 | parameters=[ | Statement / continuation | Contributes parameters=[ to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 123 | LaunchConfiguration("yolo_config"), | Function or method call | Applies LaunchConfiguration to 'yolo_config'. | Runs when generate_launch_description reaches the expression. | LaunchConfiguration |
| 124 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 125 | "model_path": ParameterValue( | API call | Invokes ParameterValue with the resolved arguments. | LaunchConfiguration('model_path'), value_type=str. Runs in generate_launch_description. | ParameterValue |
| 126 | LaunchConfiguration("model_path"), | Function or method call | Applies LaunchConfiguration to 'model_path'. | Runs when generate_launch_description reaches the expression. | LaunchConfiguration |
| 127 | value_type=str, | Statement / continuation | Contributes value_type=str, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 128 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 129 | "device": ParameterValue( | API call | Invokes ParameterValue with the resolved arguments. | LaunchConfiguration('device'), value_type=str. Runs in generate_launch_description. | ParameterValue |
| 130 | LaunchConfiguration("device"), | Function or method call | Applies LaunchConfiguration to 'device'. | Runs when generate_launch_description reaches the expression. | LaunchConfiguration |
| 131 | value_type=str, | Statement / continuation | Contributes value_type=str, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 132 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 133 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 134 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 135 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 136 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 137 | return LaunchDescription( | Return | Exits with LaunchDescription(arguments + [camera, ocr, yolo]). | Control and any result return to the caller. | Caller |
| 138 | arguments + [camera, ocr, yolo] | Statement / continuation | Contributes arguments + [camera, ocr, yolo] to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 139 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-dae915a4421b2f"></a>

#### 10.78 Booster_T2/ros2_ws/src/booster_t2_perception/launch/face_detector.launch.py

- Package and format booster_t2_perception · python · mode depends on caller. 44 lines.
- Role ROS launch graph for face detector.
- Entry ROS launch action.
- References [Booster_T2/dashboard/backend/app/robots/booster_t2/actions.py](part_037.md#f-c0bcadef58d2cf).
- Referenced by No incoming static filename match.
- Definitions generate_launch_description L14.

**Original source with line numbers**

```python
    1  #!/usr/bin/env python3
    2  
    3  import os
    4  
    5  from ament_index_python.packages import (
    6      get_package_share_directory,
    7  )
    8  
    9  from launch import LaunchDescription
   10  
   11  from launch_ros.actions import Node
   12  
   13  
   14  def generate_launch_description():
   15  
   16      package_share = (
   17          get_package_share_directory(
   18              'booster_t2_perception'
   19          )
   20      )
   21  
   22      config_file = os.path.join(
   23          package_share,
   24          'config',
   25          'face_detector.yaml'
   26      )
   27  
   28      return LaunchDescription([
   29  
   30          Node(
   31              package='booster_t2_perception',
   32  
   33              executable='face_detector_node',
   34  
   35              name='face_detector_node',
   36  
   37              output='screen',
   38  
   39              parameters=[
   40                  config_file
   41              ],
   42          ),
   43  
   44      ])
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #!/usr/bin/env python3 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | import os | Python import | import os | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | from ament_index_python.packages import ( | Python import | from ament_index_python.packages import get_package_share_directory | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | get_package_share_directory, | Statement / continuation | Contributes get_package_share_directory, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | from launch import LaunchDescription | Python import | from launch import LaunchDescription | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | from launch_ros.actions import Node | Python import | from launch_ros.actions import Node | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | def generate_launch_description(): | Function definition | Binds generate_launch_description with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | generate_launch_description |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | package_share = ( | Assignment / annotation | Updates package_share from get_package_share_directory('booster_t2_perception'). | Evaluated in generate_launch_description; state changes may affect later calls. | package_share |
| 17 | get_package_share_directory( | Function or method call | Applies get_package_share_directory to 'booster_t2_perception'. | Runs when generate_launch_description reaches the expression. | get_package_share_directory |
| 18 | 'booster_t2_perception' | Statement / continuation | Contributes 'booster_t2_perception' to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 19 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | config_file = os.path.join( | Assignment / annotation | Updates config_file from os.path.join(package_share, 'config', 'face_detector.yaml'). | Evaluated in generate_launch_description; state changes may affect later calls. | config_file |
| 23 | package_share, | Statement / continuation | Contributes package_share, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 24 | 'config', | Statement / continuation | Contributes 'config', to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 25 | 'face_detector.yaml' | Statement / continuation | Contributes 'face_detector.yaml' to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 26 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | return LaunchDescription([ | Return | Exits with LaunchDescription([Node(package='booster_t2_perception', executable='face_detector_node', name='face_detector_node', output='screen', parameters…. | Control and any result return to the caller. | Caller |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | Node( | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | package='booster_t2_perception', executable='face_detector_node', name='face_detector_node', output='screen', parameters=[config_file]. Runs in generate_launch_description. | Node |
| 31 | package='booster_t2_perception', | Statement / continuation | Contributes package='booster_t2_perception', to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | executable='face_detector_node', | Statement / continuation | Contributes executable='face_detector_node', to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | name='face_detector_node', | Statement / continuation | Contributes name='face_detector_node', to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | output='screen', | Statement / continuation | Contributes output='screen', to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | parameters=[ | Statement / continuation | Contributes parameters=[ to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 40 | config_file | Statement / continuation | Contributes config_file to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 41 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | ]) | Statement / continuation | Contributes ]) to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |

<a id="f-793c948038745c"></a>

#### 10.79 Booster_T2/ros2_ws/src/booster_t2_perception/launch/face_recognition.launch.py

- Package and format booster_t2_perception · python · mode depends on caller. 45 lines.
- Role ROS launch graph for face recognition.
- Entry ROS launch action.
- References [Booster_T2/dashboard/backend/app/robots/booster_t2/actions.py](part_037.md#f-c0bcadef58d2cf).
- Referenced by No incoming static filename match.
- Definitions generate_launch_description L10.

**Original source with line numbers**

```python
    1  """Launch face recognition on a ROS image topic with a local photo gallery."""
    2  
    3  from launch import LaunchDescription
    4  from launch.actions import DeclareLaunchArgument
    5  from launch.substitutions import LaunchConfiguration
    6  from launch_ros.actions import Node
    7  from launch_ros.parameter_descriptions import ParameterValue
    8  
    9  
   10  def generate_launch_description():
   11      """Declare input paths and launch the recognition node."""
   12      return LaunchDescription([
   13          DeclareLaunchArgument(
   14              'models_dir', description='Directory with the YuNet and SFace ONNX files',
   15          ),
   16          DeclareLaunchArgument(
   17              'gallery_dir', description='Directory with one photo folder per identity',
   18          ),
   19          DeclareLaunchArgument('camera_topic', default_value='/camera/color/image_raw'),
   20          DeclareLaunchArgument('playback', default_value='false',
   21                                description='Open the interactive camera and enrollment window'),
   22          DeclareLaunchArgument(
   23              'expression_model', default_value='',
   24              description='Path to the OpenCV Zoo MobileFaceNet expression ONNX model',
   25          ),
   26          DeclareLaunchArgument('python_executable', default_value='',
   27                                description='Optional Python interpreter for OpenCV'),
   28          Node(
   29              package='booster_t2_perception',
   30              executable='face_recognition_node',
   31              prefix=LaunchConfiguration('python_executable'),
   32              parameters=[{
   33                  'camera_topic': ParameterValue(
   34                      LaunchConfiguration('camera_topic'), value_type=str,
   35                  ),
   36                  'models_dir': ParameterValue(LaunchConfiguration('models_dir'), value_type=str),
   37                  'gallery_dir': ParameterValue(LaunchConfiguration('gallery_dir'), value_type=str),
   38                  'playback': ParameterValue(LaunchConfiguration('playback'), value_type=bool),
   39                  'expression_model': ParameterValue(
   40                      LaunchConfiguration('expression_model'), value_type=str,
   41                  ),
   42              }],
   43              output='screen',
   44          ),
   45      ])
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Launch face recognition on a ROS image topic with a local photo gallery.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | from launch import LaunchDescription | Python import | from launch import LaunchDescription | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 | from launch.actions import DeclareLaunchArgument | Python import | from launch.actions import DeclareLaunchArgument | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 | from launch.substitutions import LaunchConfiguration | Python import | from launch.substitutions import LaunchConfiguration | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | from launch_ros.actions import Node | Python import | from launch_ros.actions import Node | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 | from launch_ros.parameter_descriptions import ParameterValue | Python import | from launch_ros.parameter_descriptions import ParameterValue | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | def generate_launch_description(): | Function definition | Binds generate_launch_description with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | generate_launch_description |
| 11 | """Declare input paths and launch the recognition node.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 12 | return LaunchDescription([ | Return | Exits with LaunchDescription([DeclareLaunchArgument('models_dir', description='Directory with the YuNet and SFace ONNX files'), DeclareLaunchArgument('gall…. | Control and any result return to the caller. | Caller |
| 13 | DeclareLaunchArgument( | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'models_dir', description='Directory with the YuNet and SFace ONNX files'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 14 | 'models_dir', description='Directory with the YuNet and SFace ONNX files', | Statement / continuation | Contributes 'models_dir', description='Directory with the YuNet and SFace ONNX files', to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 15 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 16 | DeclareLaunchArgument( | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'gallery_dir', description='Directory with one photo folder per identity'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 17 | 'gallery_dir', description='Directory with one photo folder per identity', | Statement / continuation | Contributes 'gallery_dir', description='Directory with one photo folder per identity', to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 18 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 19 | DeclareLaunchArgument('camera_topic', default_value='/camera/color/image_raw'), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'camera_topic', default_value='/camera/color/image_raw'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 20 | DeclareLaunchArgument('playback', default_value='false', | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'playback', default_value='false', description='Open the interactive camera and enrollment window'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 21 | description='Open the interactive camera and enrollment window'), | Statement / continuation | Contributes description='Open the interactive camera and enrollment window'), to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 22 | DeclareLaunchArgument( | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'expression_model', default_value='', description='Path to the OpenCV Zoo MobileFaceNet expression ONNX model'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 23 | 'expression_model', default_value='', | Statement / continuation | Contributes 'expression_model', default_value='', to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 24 | description='Path to the OpenCV Zoo MobileFaceNet expression ONNX model', | Statement / continuation | Contributes description='Path to the OpenCV Zoo MobileFaceNet expression ONNX model', to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 25 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 26 | DeclareLaunchArgument('python_executable', default_value='', | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'python_executable', default_value='', description='Optional Python interpreter for OpenCV'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 27 | description='Optional Python interpreter for OpenCV'), | Statement / continuation | Contributes description='Optional Python interpreter for OpenCV'), to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 28 | Node( | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | package='booster_t2_perception', executable='face_recognition_node', prefix=LaunchConfiguration('python_executable'), parameters=[{'camera_topic': ParameterValue(LaunchConfig…. Runs in generate_launch_description. | Node |
| 29 | package='booster_t2_perception', | Statement / continuation | Contributes package='booster_t2_perception', to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 30 | executable='face_recognition_node', | Statement / continuation | Contributes executable='face_recognition_node', to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 31 | prefix=LaunchConfiguration('python_executable'), | Function or method call | Applies LaunchConfiguration to 'python_executable'. | Runs when generate_launch_description reaches the expression. | LaunchConfiguration |
| 32 | parameters=[{ | Statement / continuation | Contributes parameters=[{ to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 33 | 'camera_topic': ParameterValue( | API call | Invokes ParameterValue with the resolved arguments. | LaunchConfiguration('camera_topic'), value_type=str. Runs in generate_launch_description. | ParameterValue |
| 34 | LaunchConfiguration('camera_topic'), value_type=str, | Function or method call | Applies LaunchConfiguration to 'camera_topic'. | Runs when generate_launch_description reaches the expression. | LaunchConfiguration |
| 35 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 36 | 'models_dir': ParameterValue(LaunchConfiguration('models_dir'), value_type=str), | API call | Invokes ParameterValue with the resolved arguments. | LaunchConfiguration('models_dir'), value_type=str. Runs in generate_launch_description. | ParameterValue |
| 37 | 'gallery_dir': ParameterValue(LaunchConfiguration('gallery_dir'), value_type=str), | API call | Invokes ParameterValue with the resolved arguments. | LaunchConfiguration('gallery_dir'), value_type=str. Runs in generate_launch_description. | ParameterValue |
| 38 | 'playback': ParameterValue(LaunchConfiguration('playback'), value_type=bool), | API call | Invokes ParameterValue with the resolved arguments. | LaunchConfiguration('playback'), value_type=bool. Runs in generate_launch_description. | ParameterValue |
| 39 | 'expression_model': ParameterValue( | API call | Invokes ParameterValue with the resolved arguments. | LaunchConfiguration('expression_model'), value_type=str. Runs in generate_launch_description. | ParameterValue |
| 40 | LaunchConfiguration('expression_model'), value_type=str, | Function or method call | Applies LaunchConfiguration to 'expression_model'. | Runs when generate_launch_description reaches the expression. | LaunchConfiguration |
| 41 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 | }], | Statement / continuation | Contributes }], to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 43 | output='screen', | Statement / continuation | Contributes output='screen', to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 44 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 45 | ]) | Statement / continuation | Contributes ]) to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |

<a id="f-c68e358d6c7478"></a>

#### 10.80 Booster_T2/ros2_ws/src/booster_t2_perception/launch/face_video_demo.launch.py

- Package and format booster_t2_perception · python · mode depends on caller. 68 lines.
- Role ROS launch graph for face video demo.
- Entry ROS launch action.
- References [Booster_T2/dashboard/backend/app/robots/booster_t2/actions.py](part_037.md#f-c0bcadef58d2cf).
- Referenced by No incoming static filename match.
- Definitions generate_launch_description L10.

**Original source with line numbers**

```python
    1  """Loop a local video through the fake camera and open face recognition playback."""
    2  
    3  from launch import LaunchDescription
    4  from launch.actions import DeclareLaunchArgument, Shutdown
    5  from launch.substitutions import EnvironmentVariable, LaunchConfiguration, PathJoinSubstitution
    6  from launch_ros.actions import Node
    7  from launch_ros.parameter_descriptions import ParameterValue
    8  
    9  
   10  def generate_launch_description():
   11      """Start the video publisher and the face recognition listener together."""
   12      data_dir = PathJoinSubstitution([
   13          EnvironmentVariable('HOME'), '.local', 'share', 'booster_t2',
   14      ])
   15      demo_dir = PathJoinSubstitution([data_dir, 'face_video_demo'])
   16      camera_topic = ParameterValue(LaunchConfiguration('camera_topic'), value_type=str)
   17      python = LaunchConfiguration('python_executable')
   18  
   19      return LaunchDescription([
   20          DeclareLaunchArgument(
   21              'video_path',
   22              default_value=PathJoinSubstitution([demo_dir, 'face-playback-5s.mp4']),
   23          ),
   24          DeclareLaunchArgument(
   25              'gallery_dir',
   26              default_value=PathJoinSubstitution([demo_dir, 'gallery']),
   27          ),
   28          DeclareLaunchArgument(
   29              'models_dir',
   30              default_value=PathJoinSubstitution([data_dir, 'models']),
   31          ),
   32          DeclareLaunchArgument('expression_model', default_value=''),
   33          DeclareLaunchArgument('python_executable', default_value=''),
   34          DeclareLaunchArgument('camera_topic', default_value='/face_demo/video'),
   35          Node(
   36              package='booster_t2_perception',
   37              executable='extended_camera_node',
   38              name='face_demo_camera',
   39              prefix=python,
   40              parameters=[{
   41                  'mode': 'video',
   42                  'source': ParameterValue(LaunchConfiguration('video_path'), value_type=str),
   43                  'image_topic': camera_topic,
   44                  'width': 360,
   45                  'height': 640,
   46                  'fps': 25.0,
   47              }],
   48              on_exit=[Shutdown(reason='Face demo camera closed')],
   49              output='screen',
   50          ),
   51          Node(
   52              package='booster_t2_perception',
   53              executable='face_recognition_node',
   54              name='face_demo_recognition',
   55              prefix=python,
   56              parameters=[{
   57                  'camera_topic': camera_topic,
   58                  'models_dir': ParameterValue(LaunchConfiguration('models_dir'), value_type=str),
   59                  'gallery_dir': ParameterValue(LaunchConfiguration('gallery_dir'), value_type=str),
   60                  'expression_model': ParameterValue(
   61                      LaunchConfiguration('expression_model'), value_type=str,
   62                  ),
   63                  'playback': True,
   64              }],
   65              on_exit=[Shutdown(reason='Face demo playback closed')],
   66              output='screen',
   67          ),
   68      ])
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Loop a local video through the fake camera and open face recognition playback.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | from launch import LaunchDescription | Python import | from launch import LaunchDescription | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 | from launch.actions import DeclareLaunchArgument, Shutdown | Python import | from launch.actions import DeclareLaunchArgument, Shutdown | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 | from launch.substitutions import EnvironmentVariable, LaunchConfiguration, PathJoinSubstitution | Python import | from launch.substitutions import EnvironmentVariable, LaunchConfiguration, PathJoinSubstitution | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | from launch_ros.actions import Node | Python import | from launch_ros.actions import Node | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 | from launch_ros.parameter_descriptions import ParameterValue | Python import | from launch_ros.parameter_descriptions import ParameterValue | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | def generate_launch_description(): | Function definition | Binds generate_launch_description with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | generate_launch_description |
| 11 | """Start the video publisher and the face recognition listener together.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 12 | data_dir = PathJoinSubstitution([ | Assignment / annotation | Updates data_dir from PathJoinSubstitution([EnvironmentVariable('HOME'), '.local', 'share', 'booster_t2']). | Evaluated in generate_launch_description; state changes may affect later calls. | data_dir |
| 13 | EnvironmentVariable('HOME'), '.local', 'share', 'booster_t2', | Function or method call | Applies EnvironmentVariable to 'HOME'. | Runs when generate_launch_description reaches the expression. | EnvironmentVariable |
| 14 | ]) | Statement / continuation | Contributes ]) to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 15 | demo_dir = PathJoinSubstitution([data_dir, 'face_video_demo']) | Assignment / annotation | Updates demo_dir from PathJoinSubstitution([data_dir, 'face_video_demo']). | Evaluated in generate_launch_description; state changes may affect later calls. | demo_dir |
| 16 | camera_topic = ParameterValue(LaunchConfiguration('camera_topic'), value_type=str) | API call | Invokes ParameterValue with the resolved arguments. | LaunchConfiguration('camera_topic'), value_type=str. Runs in generate_launch_description. | ParameterValue |
| 17 | python = LaunchConfiguration('python_executable') | Assignment / annotation | Updates python from LaunchConfiguration('python_executable'). | Evaluated in generate_launch_description; state changes may affect later calls. | python |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | return LaunchDescription([ | Return | Exits with LaunchDescription([DeclareLaunchArgument('video_path', default_value=PathJoinSubstitution([demo_dir, 'face-playback-5s.mp4'])), DeclareLaunchArg…. | Control and any result return to the caller. | Caller |
| 20 | DeclareLaunchArgument( | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'video_path', default_value=PathJoinSubstitution([demo_dir, 'face-playback-5s.mp4']). Runs in generate_launch_description. | DeclareLaunchArgument |
| 21 | 'video_path', | Statement / continuation | Contributes 'video_path', to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 22 | default_value=PathJoinSubstitution([demo_dir, 'face-playback-5s.mp4']), | Function or method call | Applies PathJoinSubstitution to [demo_dir, 'face-playback-5s.mp4']. | Runs when generate_launch_description reaches the expression. | PathJoinSubstitution |
| 23 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 24 | DeclareLaunchArgument( | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'gallery_dir', default_value=PathJoinSubstitution([demo_dir, 'gallery']). Runs in generate_launch_description. | DeclareLaunchArgument |
| 25 | 'gallery_dir', | Statement / continuation | Contributes 'gallery_dir', to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 26 | default_value=PathJoinSubstitution([demo_dir, 'gallery']), | Function or method call | Applies PathJoinSubstitution to [demo_dir, 'gallery']. | Runs when generate_launch_description reaches the expression. | PathJoinSubstitution |
| 27 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 28 | DeclareLaunchArgument( | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'models_dir', default_value=PathJoinSubstitution([data_dir, 'models']). Runs in generate_launch_description. | DeclareLaunchArgument |
| 29 | 'models_dir', | Statement / continuation | Contributes 'models_dir', to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 30 | default_value=PathJoinSubstitution([data_dir, 'models']), | Function or method call | Applies PathJoinSubstitution to [data_dir, 'models']. | Runs when generate_launch_description reaches the expression. | PathJoinSubstitution |
| 31 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 32 | DeclareLaunchArgument('expression_model', default_value=''), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'expression_model', default_value=''. Runs in generate_launch_description. | DeclareLaunchArgument |
| 33 | DeclareLaunchArgument('python_executable', default_value=''), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'python_executable', default_value=''. Runs in generate_launch_description. | DeclareLaunchArgument |
| 34 | DeclareLaunchArgument('camera_topic', default_value='/face_demo/video'), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'camera_topic', default_value='/face_demo/video'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 35 | Node( | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | package='booster_t2_perception', executable='extended_camera_node', name='face_demo_camera', prefix=python, parameters=[{'mode': 'video', 'source': ParameterValue(LaunchConfi…. Runs in generate_launch_description. | Node |
| 36 | package='booster_t2_perception', | Statement / continuation | Contributes package='booster_t2_perception', to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 37 | executable='extended_camera_node', | Statement / continuation | Contributes executable='extended_camera_node', to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 38 | name='face_demo_camera', | Statement / continuation | Contributes name='face_demo_camera', to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 39 | prefix=python, | Statement / continuation | Contributes prefix=python, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 40 | parameters=[{ | Statement / continuation | Contributes parameters=[{ to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 41 | 'mode': 'video', | Statement / continuation | Contributes 'mode': 'video', to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 42 | 'source': ParameterValue(LaunchConfiguration('video_path'), value_type=str), | API call | Invokes ParameterValue with the resolved arguments. | LaunchConfiguration('video_path'), value_type=str. Runs in generate_launch_description. | ParameterValue |
| 43 | 'image_topic': camera_topic, | Statement / continuation | Contributes 'image_topic': camera_topic, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 44 | 'width': 360, | Statement / continuation | Contributes 'width': 360, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 45 | 'height': 640, | Statement / continuation | Contributes 'height': 640, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 46 | 'fps': 25.0, | Statement / continuation | Contributes 'fps': 25.0, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 47 | }], | Statement / continuation | Contributes }], to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 48 | on_exit=[Shutdown(reason='Face demo camera closed')], | Function or method call | Applies Shutdown to the configured arguments. | Runs when generate_launch_description reaches the expression. | Shutdown |
| 49 | output='screen', | Statement / continuation | Contributes output='screen', to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 50 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 51 | Node( | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | package='booster_t2_perception', executable='face_recognition_node', name='face_demo_recognition', prefix=python, parameters=[{'camera_topic': camera_topic, 'models_dir': Par…. Runs in generate_launch_description. | Node |
| 52 | package='booster_t2_perception', | Statement / continuation | Contributes package='booster_t2_perception', to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 53 | executable='face_recognition_node', | Statement / continuation | Contributes executable='face_recognition_node', to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 54 | name='face_demo_recognition', | Statement / continuation | Contributes name='face_demo_recognition', to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 55 | prefix=python, | Statement / continuation | Contributes prefix=python, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 56 | parameters=[{ | Statement / continuation | Contributes parameters=[{ to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 57 | 'camera_topic': camera_topic, | Statement / continuation | Contributes 'camera_topic': camera_topic, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 58 | 'models_dir': ParameterValue(LaunchConfiguration('models_dir'), value_type=str), | API call | Invokes ParameterValue with the resolved arguments. | LaunchConfiguration('models_dir'), value_type=str. Runs in generate_launch_description. | ParameterValue |
| 59 | 'gallery_dir': ParameterValue(LaunchConfiguration('gallery_dir'), value_type=str), | API call | Invokes ParameterValue with the resolved arguments. | LaunchConfiguration('gallery_dir'), value_type=str. Runs in generate_launch_description. | ParameterValue |
| 60 | 'expression_model': ParameterValue( | API call | Invokes ParameterValue with the resolved arguments. | LaunchConfiguration('expression_model'), value_type=str. Runs in generate_launch_description. | ParameterValue |
| 61 | LaunchConfiguration('expression_model'), value_type=str, | Function or method call | Applies LaunchConfiguration to 'expression_model'. | Runs when generate_launch_description reaches the expression. | LaunchConfiguration |
| 62 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 63 | 'playback': True, | Statement / continuation | Contributes 'playback': True, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 64 | }], | Statement / continuation | Contributes }], to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 65 | on_exit=[Shutdown(reason='Face demo playback closed')], | Function or method call | Applies Shutdown to the configured arguments. | Runs when generate_launch_description reaches the expression. | Shutdown |
| 66 | output='screen', | Statement / continuation | Contributes output='screen', to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 67 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 68 | ]) | Statement / continuation | Contributes ]) to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |

<a id="f-9c0b10886cd9fb"></a>

#### 10.81 Booster_T2/ros2_ws/src/booster_t2_perception/launch/fake_camera.launch.py

- Package and format booster_t2_perception · python · mode depends on caller. 27 lines.
- Role ROS launch graph for fake camera.
- Entry ROS launch action.
- References [Booster_T2/dashboard/backend/app/robots/booster_t2/actions.py](part_037.md#f-c0bcadef58d2cf).
- Referenced by No incoming static filename match.
- Definitions generate_launch_description L8.

**Original source with line numbers**

```python
    1  from launch import LaunchDescription
    2  from launch_ros.actions import Node
    3  from ament_index_python.packages import get_package_share_directory
    4  
    5  import os
    6  
    7  
    8  def generate_launch_description():
    9      package_share = get_package_share_directory("booster_t2_perception")
   10  
   11      config_file = os.path.join(
   12          package_share,
   13          "config",
   14          "fake_camera.yaml",
   15      )
   16  
   17      fake_camera_node = Node(
   18          package="booster_t2_perception",
   19          executable="image_sequence_camera_node",
   20          name="fake_camera_node",
   21          output="screen",
   22          parameters=[config_file],
   23      )
   24  
   25      return LaunchDescription([
   26          fake_camera_node,
   27      ])
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | from launch import LaunchDescription | Python import | from launch import LaunchDescription | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 2 | from launch_ros.actions import Node | Python import | from launch_ros.actions import Node | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 3 | from ament_index_python.packages import get_package_share_directory | Python import | from ament_index_python.packages import get_package_share_directory | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | import os | Python import | import os | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | def generate_launch_description(): | Function definition | Binds generate_launch_description with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | generate_launch_description |
| 9 | package_share = get_package_share_directory("booster_t2_perception") | Assignment / annotation | Updates package_share from get_package_share_directory('booster_t2_perception'). | Evaluated in generate_launch_description; state changes may affect later calls. | package_share |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | config_file = os.path.join( | Assignment / annotation | Updates config_file from os.path.join(package_share, 'config', 'fake_camera.yaml'). | Evaluated in generate_launch_description; state changes may affect later calls. | config_file |
| 12 | package_share, | Statement / continuation | Contributes package_share, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 13 | "config", | Statement / continuation | Contributes "config", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 14 | "fake_camera.yaml", | Statement / continuation | Contributes "fake_camera.yaml", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 15 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | fake_camera_node = Node( | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | package='booster_t2_perception', executable='image_sequence_camera_node', name='fake_camera_node', output='screen', parameters=[config_file]. Runs in generate_launch_description. | Node |
| 18 | package="booster_t2_perception", | Statement / continuation | Contributes package="booster_t2_perception", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 19 | executable="image_sequence_camera_node", | Statement / continuation | Contributes executable="image_sequence_camera_node", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 20 | name="fake_camera_node", | Statement / continuation | Contributes name="fake_camera_node", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 21 | output="screen", | Statement / continuation | Contributes output="screen", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 22 | parameters=[config_file], | Statement / continuation | Contributes parameters=[config_file], to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 23 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | return LaunchDescription([ | Return | Exits with LaunchDescription([fake_camera_node]). | Control and any result return to the caller. | Caller |
| 26 | fake_camera_node, | Statement / continuation | Contributes fake_camera_node, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 27 | ]) | Statement / continuation | Contributes ]) to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |

<a id="f-13e52aa2aab0b6"></a>

#### 10.82 Booster_T2/ros2_ws/src/booster_t2_perception/launch/fake_camera_debug.launch.py

- Package and format booster_t2_perception · python · mode depends on caller. 42 lines.
- Role ROS launch graph for fake camera debug.
- Entry ROS launch action.
- References [Booster_T2/dashboard/backend/app/robots/booster_t2/actions.py](part_037.md#f-c0bcadef58d2cf).
- Referenced by No incoming static filename match.
- Definitions generate_launch_description L8.

**Original source with line numbers**

```python
    1  from launch import LaunchDescription
    2  from launch_ros.actions import Node
    3  from ament_index_python.packages import get_package_share_directory
    4  
    5  import os
    6  
    7  
    8  def generate_launch_description():
    9      package_share = get_package_share_directory("booster_t2_perception")
   10  
   11      fake_camera_config = os.path.join(
   12          package_share,
   13          "config",
   14          "fake_camera.yaml",
   15      )
   16  
   17      image_debug_config = os.path.join(
   18          package_share,
   19          "config",
   20          "image_debug.yaml",
   21      )
   22  
   23      fake_camera_node = Node(
   24          package="booster_t2_perception",
   25          executable="image_sequence_camera_node",
   26          name="fake_camera_node",
   27          output="screen",
   28          parameters=[fake_camera_config],
   29      )
   30  
   31      image_debug_node = Node(
   32          package="booster_t2_perception",
   33          executable="image_debug_node",
   34          name="image_debug_node",
   35          output="screen",
   36          parameters=[image_debug_config],
   37      )
   38  
   39      return LaunchDescription([
   40          fake_camera_node,
   41          image_debug_node,
   42      ])
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | from launch import LaunchDescription | Python import | from launch import LaunchDescription | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 2 | from launch_ros.actions import Node | Python import | from launch_ros.actions import Node | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 3 | from ament_index_python.packages import get_package_share_directory | Python import | from ament_index_python.packages import get_package_share_directory | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | import os | Python import | import os | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | def generate_launch_description(): | Function definition | Binds generate_launch_description with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | generate_launch_description |
| 9 | package_share = get_package_share_directory("booster_t2_perception") | Assignment / annotation | Updates package_share from get_package_share_directory('booster_t2_perception'). | Evaluated in generate_launch_description; state changes may affect later calls. | package_share |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | fake_camera_config = os.path.join( | Assignment / annotation | Updates fake_camera_config from os.path.join(package_share, 'config', 'fake_camera.yaml'). | Evaluated in generate_launch_description; state changes may affect later calls. | fake_camera_config |
| 12 | package_share, | Statement / continuation | Contributes package_share, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 13 | "config", | Statement / continuation | Contributes "config", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 14 | "fake_camera.yaml", | Statement / continuation | Contributes "fake_camera.yaml", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 15 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | image_debug_config = os.path.join( | Assignment / annotation | Updates image_debug_config from os.path.join(package_share, 'config', 'image_debug.yaml'). | Evaluated in generate_launch_description; state changes may affect later calls. | image_debug_config |
| 18 | package_share, | Statement / continuation | Contributes package_share, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 19 | "config", | Statement / continuation | Contributes "config", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 20 | "image_debug.yaml", | Statement / continuation | Contributes "image_debug.yaml", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 21 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | fake_camera_node = Node( | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | package='booster_t2_perception', executable='image_sequence_camera_node', name='fake_camera_node', output='screen', parameters=[fake_camera_config]. Runs in generate_launch_description. | Node |
| 24 | package="booster_t2_perception", | Statement / continuation | Contributes package="booster_t2_perception", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 25 | executable="image_sequence_camera_node", | Statement / continuation | Contributes executable="image_sequence_camera_node", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 26 | name="fake_camera_node", | Statement / continuation | Contributes name="fake_camera_node", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 27 | output="screen", | Statement / continuation | Contributes output="screen", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 28 | parameters=[fake_camera_config], | Statement / continuation | Contributes parameters=[fake_camera_config], to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 29 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | image_debug_node = Node( | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | package='booster_t2_perception', executable='image_debug_node', name='image_debug_node', output='screen', parameters=[image_debug_config]. Runs in generate_launch_description. | Node |
| 32 | package="booster_t2_perception", | Statement / continuation | Contributes package="booster_t2_perception", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 33 | executable="image_debug_node", | Statement / continuation | Contributes executable="image_debug_node", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 34 | name="image_debug_node", | Statement / continuation | Contributes name="image_debug_node", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 35 | output="screen", | Statement / continuation | Contributes output="screen", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 36 | parameters=[image_debug_config], | Statement / continuation | Contributes parameters=[image_debug_config], to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 37 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | return LaunchDescription([ | Return | Exits with LaunchDescription([fake_camera_node, image_debug_node]). | Control and any result return to the caller. | Caller |
| 40 | fake_camera_node, | Statement / continuation | Contributes fake_camera_node, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 41 | image_debug_node, | Statement / continuation | Contributes image_debug_node, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 42 | ]) | Statement / continuation | Contributes ]) to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |

<a id="f-98566ddf439ed0"></a>

#### 10.83 Booster_T2/ros2_ws/src/booster_t2_perception/launch/fake_camera_object_detection.launch.py

- Package and format booster_t2_perception · python · mode depends on caller. 42 lines.
- Role ROS launch graph for fake camera object detection.
- Entry ROS launch action.
- References [Booster_T2/dashboard/backend/app/robots/booster_t2/actions.py](part_037.md#f-c0bcadef58d2cf).
- Referenced by No incoming static filename match.
- Definitions generate_launch_description L8.

**Original source with line numbers**

```python
    1  from launch import LaunchDescription
    2  from launch_ros.actions import Node
    3  from ament_index_python.packages import get_package_share_directory
    4  
    5  import os
    6  
    7  
    8  def generate_launch_description():
    9      package_share = get_package_share_directory("booster_t2_perception")
   10  
   11      fake_camera_config = os.path.join(
   12          package_share,
   13          "config",
   14          "fake_camera.yaml",
   15      )
   16  
   17      object_detection_config = os.path.join(
   18          package_share,
   19          "config",
   20          "object_detection.yaml",
   21      )
   22  
   23      fake_camera_node = Node(
   24          package="booster_t2_perception",
   25          executable="image_sequence_camera_node",
   26          name="fake_camera_node",
   27          output="screen",
   28          parameters=[fake_camera_config],
   29      )
   30  
   31      object_detection_node = Node(
   32          package="booster_t2_perception",
   33          executable="object_detection_node",
   34          name="object_detection_node",
   35          output="screen",
   36          parameters=[object_detection_config],
   37      )
   38  
   39      return LaunchDescription([
   40          fake_camera_node,
   41          object_detection_node,
   42      ])
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | from launch import LaunchDescription | Python import | from launch import LaunchDescription | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 2 | from launch_ros.actions import Node | Python import | from launch_ros.actions import Node | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 3 | from ament_index_python.packages import get_package_share_directory | Python import | from ament_index_python.packages import get_package_share_directory | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | import os | Python import | import os | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | def generate_launch_description(): | Function definition | Binds generate_launch_description with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | generate_launch_description |
| 9 | package_share = get_package_share_directory("booster_t2_perception") | Assignment / annotation | Updates package_share from get_package_share_directory('booster_t2_perception'). | Evaluated in generate_launch_description; state changes may affect later calls. | package_share |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | fake_camera_config = os.path.join( | Assignment / annotation | Updates fake_camera_config from os.path.join(package_share, 'config', 'fake_camera.yaml'). | Evaluated in generate_launch_description; state changes may affect later calls. | fake_camera_config |
| 12 | package_share, | Statement / continuation | Contributes package_share, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 13 | "config", | Statement / continuation | Contributes "config", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 14 | "fake_camera.yaml", | Statement / continuation | Contributes "fake_camera.yaml", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 15 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | object_detection_config = os.path.join( | Assignment / annotation | Updates object_detection_config from os.path.join(package_share, 'config', 'object_detection.yaml'). | Evaluated in generate_launch_description; state changes may affect later calls. | object_detection_config |
| 18 | package_share, | Statement / continuation | Contributes package_share, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 19 | "config", | Statement / continuation | Contributes "config", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 20 | "object_detection.yaml", | Statement / continuation | Contributes "object_detection.yaml", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 21 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | fake_camera_node = Node( | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | package='booster_t2_perception', executable='image_sequence_camera_node', name='fake_camera_node', output='screen', parameters=[fake_camera_config]. Runs in generate_launch_description. | Node |
| 24 | package="booster_t2_perception", | Statement / continuation | Contributes package="booster_t2_perception", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 25 | executable="image_sequence_camera_node", | Statement / continuation | Contributes executable="image_sequence_camera_node", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 26 | name="fake_camera_node", | Statement / continuation | Contributes name="fake_camera_node", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 27 | output="screen", | Statement / continuation | Contributes output="screen", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 28 | parameters=[fake_camera_config], | Statement / continuation | Contributes parameters=[fake_camera_config], to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 29 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | object_detection_node = Node( | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | package='booster_t2_perception', executable='object_detection_node', name='object_detection_node', output='screen', parameters=[object_detection_config]. Runs in generate_launch_description. | Node |
| 32 | package="booster_t2_perception", | Statement / continuation | Contributes package="booster_t2_perception", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 33 | executable="object_detection_node", | Statement / continuation | Contributes executable="object_detection_node", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 34 | name="object_detection_node", | Statement / continuation | Contributes name="object_detection_node", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 35 | output="screen", | Statement / continuation | Contributes output="screen", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 36 | parameters=[object_detection_config], | Statement / continuation | Contributes parameters=[object_detection_config], to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 37 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | return LaunchDescription([ | Return | Exits with LaunchDescription([fake_camera_node, object_detection_node]). | Control and any result return to the caller. | Caller |
| 40 | fake_camera_node, | Statement / continuation | Contributes fake_camera_node, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 41 | object_detection_node, | Statement / continuation | Contributes object_detection_node, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 42 | ]) | Statement / continuation | Contributes ]) to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |

<a id="f-0db85cb953607d"></a>

#### 10.84 Booster_T2/ros2_ws/src/booster_t2_perception/launch/fastener_perception.launch.py

- Package and format booster_t2_perception · python · mode depends on caller. 49 lines.
- Role ROS launch graph for fastener perception.
- Entry ROS launch action.
- References [Booster_T2/dashboard/backend/app/robots/booster_t2/actions.py](part_037.md#f-c0bcadef58d2cf).
- Referenced by No incoming static filename match.
- Definitions generate_launch_description L11.

**Original source with line numbers**

```python
    1  """Launch RGB-D fastener recognition and measurement."""
    2  
    3  from launch import LaunchDescription
    4  from launch.actions import DeclareLaunchArgument
    5  from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
    6  from launch_ros.actions import Node
    7  from launch_ros.parameter_descriptions import ParameterValue
    8  from launch_ros.substitutions import FindPackageShare
    9  
   10  
   11  def generate_launch_description():
   12      """Configure model paths and aligned camera inputs."""
   13      parameters = {
   14          'model_path': '',
   15          'prompt_embeddings': PathJoinSubstitution([
   16              FindPackageShare('booster_t2_perception'), 'models', 'fastener_yoloe11s_prompts.npy',
   17          ]),
   18          'image_topic': '/boostercamera/head/rgb',
   19          'depth_topic': '/boostercamera/head/depth',
   20          'camera_info_topic': '/boostercamera/head/rgb/camera_info',
   21          'device': 'cpu',
   22      }
   23      numeric_parameters = {
   24          'confidence': ('0.20', float),
   25          'image_size': ('768', int),
   26          'clearance_px': ('4', int),
   27          'depth_tolerance_m': ('0.010', float),
   28      }
   29      return LaunchDescription([
   30          *(DeclareLaunchArgument(name, default_value=value) for name, value in parameters.items()),
   31          *(DeclareLaunchArgument(name, default_value=value)
   32            for name, (value, _) in numeric_parameters.items()),
   33          DeclareLaunchArgument(
   34              'python_executable', default_value='', description='Python with Ultralytics installed',
   35          ),
   36          Node(
   37              package='booster_t2_perception',
   38              executable='fastener_perception_node',
   39              prefix=LaunchConfiguration('python_executable'),
   40              parameters=[{
   41                  name: ParameterValue(LaunchConfiguration(name), value_type=value_type)
   42                  for name, value_type in (
   43                      {name: str for name in parameters}
   44                      | {name: spec[1] for name, spec in numeric_parameters.items()}
   45                  ).items()
   46              }],
   47              output='screen',
   48          ),
   49      ])
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Launch RGB-D fastener recognition and measurement.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | from launch import LaunchDescription | Python import | from launch import LaunchDescription | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 | from launch.actions import DeclareLaunchArgument | Python import | from launch.actions import DeclareLaunchArgument | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 | from launch.substitutions import LaunchConfiguration, PathJoinSubstitution | Python import | from launch.substitutions import LaunchConfiguration, PathJoinSubstitution | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | from launch_ros.actions import Node | Python import | from launch_ros.actions import Node | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 | from launch_ros.parameter_descriptions import ParameterValue | Python import | from launch_ros.parameter_descriptions import ParameterValue | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 | from launch_ros.substitutions import FindPackageShare | Python import | from launch_ros.substitutions import FindPackageShare | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | def generate_launch_description(): | Function definition | Binds generate_launch_description with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | generate_launch_description |
| 12 | """Configure model paths and aligned camera inputs.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 13 | parameters = { | Assignment / annotation | Updates parameters from {'model_path': '', 'prompt_embeddings': PathJoinSubstitution([FindPackageShare('booster_t2_perception'), 'models', 'fastener_yoloe11s_prompts.npy']), 'image_to…. | Evaluated in generate_launch_description; state changes may affect later calls. | parameters |
| 14 | 'model_path': '', | Statement / continuation | Contributes 'model_path': '', to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 15 | 'prompt_embeddings': PathJoinSubstitution([ | Function or method call | Applies PathJoinSubstitution to [FindPackageShare('booster_t2_perception'), 'models', 'fastener_yoloe11s_prompts.npy']. | Runs when generate_launch_description reaches the expression. | PathJoinSubstitution |
| 16 | FindPackageShare('booster_t2_perception'), 'models', 'fastener_yoloe11s_prompts.npy', | Function or method call | Applies FindPackageShare to 'booster_t2_perception'. | Runs when generate_launch_description reaches the expression. | FindPackageShare |
| 17 | ]), | Statement / continuation | Contributes ]), to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 18 | 'image_topic': '/boostercamera/head/rgb', | Statement / continuation | Contributes 'image_topic': '/boostercamera/head/rgb', to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 19 | 'depth_topic': '/boostercamera/head/depth', | Statement / continuation | Contributes 'depth_topic': '/boostercamera/head/depth', to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 20 | 'camera_info_topic': '/boostercamera/head/rgb/camera_info', | Statement / continuation | Contributes 'camera_info_topic': '/boostercamera/head/rgb/camera_info', to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 21 | 'device': 'cpu', | Statement / continuation | Contributes 'device': 'cpu', to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 22 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 23 | numeric_parameters = { | Assignment / annotation | Updates numeric_parameters from {'confidence': ('0.20', float), 'image_size': ('768', int), 'clearance_px': ('4', int), 'depth_tolerance_m': ('0.010', float)}. | Evaluated in generate_launch_description; state changes may affect later calls. | numeric_parameters |
| 24 | 'confidence': ('0.20', float), | Statement / continuation | Contributes 'confidence': ('0.20', float), to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 25 | 'image_size': ('768', int), | Statement / continuation | Contributes 'image_size': ('768', int), to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 26 | 'clearance_px': ('4', int), | Statement / continuation | Contributes 'clearance_px': ('4', int), to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 27 | 'depth_tolerance_m': ('0.010', float), | Statement / continuation | Contributes 'depth_tolerance_m': ('0.010', float), to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 28 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 29 | return LaunchDescription([ | Return | Exits with LaunchDescription([*(DeclareLaunchArgument(name, default_value=value) for name, value in parameters.items()), *(DeclareLaunchArgument(name, defa…. | Control and any result return to the caller. | Caller |
| 30 | *(DeclareLaunchArgument(name, default_value=value) for name, value in parameters.items()), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | name, default_value=value. Runs in generate_launch_description. | DeclareLaunchArgument |
| 31 | *(DeclareLaunchArgument(name, default_value=value) | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | name, default_value=value. Runs in generate_launch_description. | DeclareLaunchArgument |
| 32 | for name, (value, _) in numeric_parameters.items()), | Function or method call | Applies numeric_parameters.items to the configured arguments. | Runs when generate_launch_description reaches the expression. | numeric_parameters.items |
| 33 | DeclareLaunchArgument( | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'python_executable', default_value='', description='Python with Ultralytics installed'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 34 | 'python_executable', default_value='', description='Python with Ultralytics installed', | Statement / continuation | Contributes 'python_executable', default_value='', description='Python with Ultralytics installed', to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 35 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 36 | Node( | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | package='booster_t2_perception', executable='fastener_perception_node', prefix=LaunchConfiguration('python_executable'), parameters=[{name: ParameterValue(LaunchConfiguration…. Runs in generate_launch_description. | Node |
| 37 | package='booster_t2_perception', | Statement / continuation | Contributes package='booster_t2_perception', to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 38 | executable='fastener_perception_node', | Statement / continuation | Contributes executable='fastener_perception_node', to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 39 | prefix=LaunchConfiguration('python_executable'), | Function or method call | Applies LaunchConfiguration to 'python_executable'. | Runs when generate_launch_description reaches the expression. | LaunchConfiguration |
| 40 | parameters=[{ | Statement / continuation | Contributes parameters=[{ to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 41 | name: ParameterValue(LaunchConfiguration(name), value_type=value_type) | API call | Invokes ParameterValue with the resolved arguments. | LaunchConfiguration(name), value_type=value_type. Runs in generate_launch_description. | ParameterValue |
| 42 | for name, value_type in ( | Function or method call | Applies ({name: str for name in parameters} \| {name: spec[1] for name, spec in numeric_parameters.items()}).items to the configured arguments. | Runs when generate_launch_description reaches the expression. | ({name: str for name in parameters} \| {name: spec[1] for name, spec in numeric_parameters.items()}).items |
| 43 | {name: str for name in parameters} | Statement / continuation | Contributes {name: str for name in parameters} to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 44 | \| {name: spec[1] for name, spec in numeric_parameters.items()} | Function or method call | Applies numeric_parameters.items to the configured arguments. | Runs when generate_launch_description reaches the expression. | numeric_parameters.items |
| 45 | ).items() | Statement / continuation | Contributes ).items() to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 46 | }], | Statement / continuation | Contributes }], to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 47 | output='screen', | Statement / continuation | Contributes output='screen', to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 48 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 49 | ]) | Statement / continuation | Contributes ]) to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |

<a id="f-871a9ae0997856"></a>

#### 10.85 Booster_T2/ros2_ws/src/booster_t2_perception/launch/human_pose.launch.py

- Package and format booster_t2_perception · python · mode depends on caller. 79 lines.
- Role ROS launch graph for human pose.
- Entry ROS launch action.
- References [Booster_T2/dashboard/backend/app/robots/booster_t2/actions.py](part_037.md#f-c0bcadef58d2cf).
- Referenced by No incoming static filename match.
- Definitions generate_launch_description L14.

**Original source with line numbers**

```python
    1  """Preview MediaPipe's 33 pose landmarks on demo video or a ROS camera topic."""
    2  
    3  from launch import LaunchDescription
    4  from launch.actions import DeclareLaunchArgument, Shutdown
    5  from launch.conditions import IfCondition
    6  from launch.substitutions import (
    7      EnvironmentVariable, EqualsSubstitution, LaunchConfiguration, NotSubstitution,
    8      PathJoinSubstitution,
    9  )
   10  from launch_ros.actions import Node
   11  from launch_ros.parameter_descriptions import ParameterValue
   12  
   13  
   14  def generate_launch_description():
   15      """Start pose inference, with an optional file publisher and image viewer."""
   16      data = PathJoinSubstitution([EnvironmentVariable('HOME'), '.local', 'share', 'booster_t2'])
   17      video = LaunchConfiguration('video_path')
   18      camera = ParameterValue(LaunchConfiguration('camera_topic'), value_type=str)
   19      overlay = LaunchConfiguration('overlay_topic')
   20      python = LaunchConfiguration('python_executable')
   21      return LaunchDescription([
   22          DeclareLaunchArgument(
   23              'python_executable',
   24              default_value=PathJoinSubstitution([data, 'pose_venv', 'bin', 'python']),
   25          ),
   26          DeclareLaunchArgument(
   27              'model_path',
   28              default_value=PathJoinSubstitution([data, 'models', 'pose_landmarker_lite.task']),
   29          ),
   30          DeclareLaunchArgument(
   31              'video_path',
   32              default_value=PathJoinSubstitution([data, 'pose_demo', 'squat.mp4']),
   33              description='Loop this video with the fake camera. Set empty for a live camera.',
   34          ),
   35          DeclareLaunchArgument('camera_topic', default_value='/pose_demo/video'),
   36          DeclareLaunchArgument(
   37              'overlay_topic', default_value='/humanoid/perception/human_pose/overlay',
   38          ),
   39          DeclareLaunchArgument('viewer', default_value='true'),
   40          DeclareLaunchArgument('num_poses', default_value='1'),
   41          Node(
   42              package='booster_t2_perception',
   43              executable='extended_camera_node',
   44              name='pose_demo_camera',
   45              prefix=python,
   46              condition=IfCondition(NotSubstitution(EqualsSubstitution(video, ''))),
   47              parameters=[{
   48                  'mode': 'video',
   49                  'source': ParameterValue(video, value_type=str),
   50                  'image_topic': camera,
   51                  'width': 640,
   52                  'height': 480,
   53                  'fps': 25.0,
   54              }],
   55              on_exit=[Shutdown(reason='Pose demo camera closed')],
   56              output='screen',
   57          ),
   58          Node(
   59              package='booster_t2_perception',
   60              executable='human_pose_node',
   61              prefix=python,
   62              parameters=[{
   63                  'camera_topic': camera,
   64                  'overlay_topic': ParameterValue(overlay, value_type=str),
   65                  'model_path': ParameterValue(LaunchConfiguration('model_path'), value_type=str),
   66                  'num_poses': ParameterValue(LaunchConfiguration('num_poses'), value_type=int),
   67              }],
   68              on_exit=[Shutdown(reason='Pose estimator closed')],
   69              output='screen',
   70          ),
   71          Node(
   72              package='rqt_image_view',
   73              executable='rqt_image_view',
   74              arguments=[overlay],
   75              condition=IfCondition(LaunchConfiguration('viewer')),
   76              on_exit=[Shutdown(reason='Pose viewer closed')],
   77              output='screen',
   78          ),
   79      ])
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Preview MediaPipe's 33 pose landmarks on demo video or a ROS camera topic.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | from launch import LaunchDescription | Python import | from launch import LaunchDescription | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 | from launch.actions import DeclareLaunchArgument, Shutdown | Python import | from launch.actions import DeclareLaunchArgument, Shutdown | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 | from launch.conditions import IfCondition | Python import | from launch.conditions import IfCondition | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | from launch.substitutions import ( | Python import | from launch.substitutions import EnvironmentVariable, EqualsSubstitution, LaunchConfiguration, NotSubstitution, PathJoinSubstitution | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 | EnvironmentVariable, EqualsSubstitution, LaunchConfiguration, NotSubstitution, | Statement / continuation | Contributes EnvironmentVariable, EqualsSubstitution, LaunchConfiguration, NotSubstitution, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | PathJoinSubstitution, | Statement / continuation | Contributes PathJoinSubstitution, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | from launch_ros.actions import Node | Python import | from launch_ros.actions import Node | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 | from launch_ros.parameter_descriptions import ParameterValue | Python import | from launch_ros.parameter_descriptions import ParameterValue | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | def generate_launch_description(): | Function definition | Binds generate_launch_description with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | generate_launch_description |
| 15 | """Start pose inference, with an optional file publisher and image viewer.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 16 | data = PathJoinSubstitution([EnvironmentVariable('HOME'), '.local', 'share', 'booster_t2']) | Assignment / annotation | Updates data from PathJoinSubstitution([EnvironmentVariable('HOME'), '.local', 'share', 'booster_t2']). | Evaluated in generate_launch_description; state changes may affect later calls. | data |
| 17 | video = LaunchConfiguration('video_path') | Assignment / annotation | Updates video from LaunchConfiguration('video_path'). | Evaluated in generate_launch_description; state changes may affect later calls. | video |
| 18 | camera = ParameterValue(LaunchConfiguration('camera_topic'), value_type=str) | API call | Invokes ParameterValue with the resolved arguments. | LaunchConfiguration('camera_topic'), value_type=str. Runs in generate_launch_description. | ParameterValue |
| 19 | overlay = LaunchConfiguration('overlay_topic') | Assignment / annotation | Updates overlay from LaunchConfiguration('overlay_topic'). | Evaluated in generate_launch_description; state changes may affect later calls. | overlay |
| 20 | python = LaunchConfiguration('python_executable') | Assignment / annotation | Updates python from LaunchConfiguration('python_executable'). | Evaluated in generate_launch_description; state changes may affect later calls. | python |
| 21 | return LaunchDescription([ | Return | Exits with LaunchDescription([DeclareLaunchArgument('python_executable', default_value=PathJoinSubstitution([data, 'pose_venv', 'bin', 'python'])), Declare…. | Control and any result return to the caller. | Caller |
| 22 | DeclareLaunchArgument( | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'python_executable', default_value=PathJoinSubstitution([data, 'pose_venv', 'bin', 'python']). Runs in generate_launch_description. | DeclareLaunchArgument |
| 23 | 'python_executable', | Statement / continuation | Contributes 'python_executable', to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 24 | default_value=PathJoinSubstitution([data, 'pose_venv', 'bin', 'python']), | Function or method call | Applies PathJoinSubstitution to [data, 'pose_venv', 'bin', 'python']. | Runs when generate_launch_description reaches the expression. | PathJoinSubstitution |
| 25 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 26 | DeclareLaunchArgument( | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'model_path', default_value=PathJoinSubstitution([data, 'models', 'pose_landmarker_lite.task']). Runs in generate_launch_description. | DeclareLaunchArgument |
| 27 | 'model_path', | Statement / continuation | Contributes 'model_path', to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 28 | default_value=PathJoinSubstitution([data, 'models', 'pose_landmarker_lite.task']), | Function or method call | Applies PathJoinSubstitution to [data, 'models', 'pose_landmarker_lite.task']. | Runs when generate_launch_description reaches the expression. | PathJoinSubstitution |
| 29 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 30 | DeclareLaunchArgument( | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'video_path', default_value=PathJoinSubstitution([data, 'pose_demo', 'squat.mp4']), description='Loop this video with the fake camera. Set empty for a live camera.'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 31 | 'video_path', | Statement / continuation | Contributes 'video_path', to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 32 | default_value=PathJoinSubstitution([data, 'pose_demo', 'squat.mp4']), | Function or method call | Applies PathJoinSubstitution to [data, 'pose_demo', 'squat.mp4']. | Runs when generate_launch_description reaches the expression. | PathJoinSubstitution |
| 33 | description='Loop this video with the fake camera. Set empty for a live camera.', | Statement / continuation | Contributes description='Loop this video with the fake camera. Set empty for a live camera.', to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 34 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 35 | DeclareLaunchArgument('camera_topic', default_value='/pose_demo/video'), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'camera_topic', default_value='/pose_demo/video'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 36 | DeclareLaunchArgument( | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'overlay_topic', default_value='/humanoid/perception/human_pose/overlay'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 37 | 'overlay_topic', default_value='/humanoid/perception/human_pose/overlay', | Statement / continuation | Contributes 'overlay_topic', default_value='/humanoid/perception/human_pose/overlay', to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 38 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 39 | DeclareLaunchArgument('viewer', default_value='true'), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'viewer', default_value='true'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 40 | DeclareLaunchArgument('num_poses', default_value='1'), | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'num_poses', default_value='1'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 41 | Node( | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | package='booster_t2_perception', executable='extended_camera_node', name='pose_demo_camera', prefix=python, condition=IfCondition(NotSubstitution(EqualsSubstitution(video, ''…. Runs in generate_launch_description. | Node |
| 42 | package='booster_t2_perception', | Statement / continuation | Contributes package='booster_t2_perception', to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 43 | executable='extended_camera_node', | Statement / continuation | Contributes executable='extended_camera_node', to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 44 | name='pose_demo_camera', | Statement / continuation | Contributes name='pose_demo_camera', to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 45 | prefix=python, | Statement / continuation | Contributes prefix=python, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 46 | condition=IfCondition(NotSubstitution(EqualsSubstitution(video, ''))), | Function or method call | Applies IfCondition to NotSubstitution(EqualsSubstitution(video, '')). | Runs when generate_launch_description reaches the expression. | IfCondition |
| 47 | parameters=[{ | Statement / continuation | Contributes parameters=[{ to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 48 | 'mode': 'video', | Statement / continuation | Contributes 'mode': 'video', to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 49 | 'source': ParameterValue(video, value_type=str), | API call | Invokes ParameterValue with the resolved arguments. | video, value_type=str. Runs in generate_launch_description. | ParameterValue |
| 50 | 'image_topic': camera, | Statement / continuation | Contributes 'image_topic': camera, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 51 | 'width': 640, | Statement / continuation | Contributes 'width': 640, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 52 | 'height': 480, | Statement / continuation | Contributes 'height': 480, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 53 | 'fps': 25.0, | Statement / continuation | Contributes 'fps': 25.0, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 54 | }], | Statement / continuation | Contributes }], to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 55 | on_exit=[Shutdown(reason='Pose demo camera closed')], | Function or method call | Applies Shutdown to the configured arguments. | Runs when generate_launch_description reaches the expression. | Shutdown |
| 56 | output='screen', | Statement / continuation | Contributes output='screen', to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 57 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 58 | Node( | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | package='booster_t2_perception', executable='human_pose_node', prefix=python, parameters=[{'camera_topic': camera, 'overlay_topic': ParameterValue(overlay, value_type=str), '…. Runs in generate_launch_description. | Node |
| 59 | package='booster_t2_perception', | Statement / continuation | Contributes package='booster_t2_perception', to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 60 | executable='human_pose_node', | Statement / continuation | Contributes executable='human_pose_node', to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 61 | prefix=python, | Statement / continuation | Contributes prefix=python, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 62 | parameters=[{ | Statement / continuation | Contributes parameters=[{ to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 63 | 'camera_topic': camera, | Statement / continuation | Contributes 'camera_topic': camera, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 64 | 'overlay_topic': ParameterValue(overlay, value_type=str), | API call | Invokes ParameterValue with the resolved arguments. | overlay, value_type=str. Runs in generate_launch_description. | ParameterValue |
| 65 | 'model_path': ParameterValue(LaunchConfiguration('model_path'), value_type=str), | API call | Invokes ParameterValue with the resolved arguments. | LaunchConfiguration('model_path'), value_type=str. Runs in generate_launch_description. | ParameterValue |
| 66 | 'num_poses': ParameterValue(LaunchConfiguration('num_poses'), value_type=int), | API call | Invokes ParameterValue with the resolved arguments. | LaunchConfiguration('num_poses'), value_type=int. Runs in generate_launch_description. | ParameterValue |
| 67 | }], | Statement / continuation | Contributes }], to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 68 | on_exit=[Shutdown(reason='Pose estimator closed')], | Function or method call | Applies Shutdown to the configured arguments. | Runs when generate_launch_description reaches the expression. | Shutdown |
| 69 | output='screen', | Statement / continuation | Contributes output='screen', to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 70 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 71 | Node( | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | package='rqt_image_view', executable='rqt_image_view', arguments=[overlay], condition=IfCondition(LaunchConfiguration('viewer')), on_exit=[Shutdown(reason='Pose viewer closed…. Runs in generate_launch_description. | Node |
| 72 | package='rqt_image_view', | Statement / continuation | Contributes package='rqt_image_view', to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 73 | executable='rqt_image_view', | Statement / continuation | Contributes executable='rqt_image_view', to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 74 | arguments=[overlay], | Statement / continuation | Contributes arguments=[overlay], to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 75 | condition=IfCondition(LaunchConfiguration('viewer')), | Function or method call | Applies IfCondition to LaunchConfiguration('viewer'). | Runs when generate_launch_description reaches the expression. | IfCondition |
| 76 | on_exit=[Shutdown(reason='Pose viewer closed')], | Function or method call | Applies Shutdown to the configured arguments. | Runs when generate_launch_description reaches the expression. | Shutdown |
| 77 | output='screen', | Statement / continuation | Contributes output='screen', to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 78 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 79 | ]) | Statement / continuation | Contributes ]) to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |

<a id="f-3d9d6403048e53"></a>

#### 10.86 Booster_T2/ros2_ws/src/booster_t2_perception/launch/image_debug.launch.py

- Package and format booster_t2_perception · python · mode depends on caller. 27 lines.
- Role ROS launch graph for image debug.
- Entry ROS launch action.
- References [Booster_T2/dashboard/backend/app/robots/booster_t2/actions.py](part_037.md#f-c0bcadef58d2cf).
- Referenced by No incoming static filename match.
- Definitions generate_launch_description L8.

**Original source with line numbers**

```python
    1  from launch import LaunchDescription
    2  from launch_ros.actions import Node
    3  from ament_index_python.packages import get_package_share_directory
    4  
    5  import os
    6  
    7  
    8  def generate_launch_description():
    9      package_share = get_package_share_directory("booster_t2_perception")
   10  
   11      config_file = os.path.join(
   12          package_share,
   13          "config",
   14          "image_debug.yaml",
   15      )
   16  
   17      image_debug_node = Node(
   18          package="booster_t2_perception",
   19          executable="image_debug_node",
   20          name="image_debug_node",
   21          output="screen",
   22          parameters=[config_file],
   23      )
   24  
   25      return LaunchDescription([
   26          image_debug_node,
   27      ])
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | from launch import LaunchDescription | Python import | from launch import LaunchDescription | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 2 | from launch_ros.actions import Node | Python import | from launch_ros.actions import Node | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 3 | from ament_index_python.packages import get_package_share_directory | Python import | from ament_index_python.packages import get_package_share_directory | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | import os | Python import | import os | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | def generate_launch_description(): | Function definition | Binds generate_launch_description with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | generate_launch_description |
| 9 | package_share = get_package_share_directory("booster_t2_perception") | Assignment / annotation | Updates package_share from get_package_share_directory('booster_t2_perception'). | Evaluated in generate_launch_description; state changes may affect later calls. | package_share |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | config_file = os.path.join( | Assignment / annotation | Updates config_file from os.path.join(package_share, 'config', 'image_debug.yaml'). | Evaluated in generate_launch_description; state changes may affect later calls. | config_file |
| 12 | package_share, | Statement / continuation | Contributes package_share, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 13 | "config", | Statement / continuation | Contributes "config", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 14 | "image_debug.yaml", | Statement / continuation | Contributes "image_debug.yaml", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 15 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | image_debug_node = Node( | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | package='booster_t2_perception', executable='image_debug_node', name='image_debug_node', output='screen', parameters=[config_file]. Runs in generate_launch_description. | Node |
| 18 | package="booster_t2_perception", | Statement / continuation | Contributes package="booster_t2_perception", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 19 | executable="image_debug_node", | Statement / continuation | Contributes executable="image_debug_node", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 20 | name="image_debug_node", | Statement / continuation | Contributes name="image_debug_node", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 21 | output="screen", | Statement / continuation | Contributes output="screen", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 22 | parameters=[config_file], | Statement / continuation | Contributes parameters=[config_file], to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 23 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | return LaunchDescription([ | Return | Exits with LaunchDescription([image_debug_node]). | Control and any result return to the caller. | Caller |
| 26 | image_debug_node, | Statement / continuation | Contributes image_debug_node, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 27 | ]) | Statement / continuation | Contributes ]) to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |

<a id="f-aa5f20674cc1cc"></a>

#### 10.87 Booster_T2/ros2_ws/src/booster_t2_perception/launch/object_detection.launch.py

- Package and format booster_t2_perception · python · mode depends on caller. 27 lines.
- Role ROS launch graph for object detection.
- Entry ROS launch action.
- References [Booster_T2/dashboard/backend/app/robots/booster_t2/actions.py](part_037.md#f-c0bcadef58d2cf).
- Referenced by No incoming static filename match.
- Definitions generate_launch_description L8.

**Original source with line numbers**

```python
    1  from launch import LaunchDescription
    2  from launch_ros.actions import Node
    3  from ament_index_python.packages import get_package_share_directory
    4  
    5  import os
    6  
    7  
    8  def generate_launch_description():
    9      package_share = get_package_share_directory("booster_t2_perception")
   10  
   11      config_file = os.path.join(
   12          package_share,
   13          "config",
   14          "object_detection.yaml",
   15      )
   16  
   17      object_detection_node = Node(
   18          package="booster_t2_perception",
   19          executable="object_detection_node",
   20          name="object_detection_node",
   21          output="screen",
   22          parameters=[config_file],
   23      )
   24  
   25      return LaunchDescription([
   26          object_detection_node,
   27      ])
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | from launch import LaunchDescription | Python import | from launch import LaunchDescription | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 2 | from launch_ros.actions import Node | Python import | from launch_ros.actions import Node | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 3 | from ament_index_python.packages import get_package_share_directory | Python import | from ament_index_python.packages import get_package_share_directory | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | import os | Python import | import os | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | def generate_launch_description(): | Function definition | Binds generate_launch_description with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | generate_launch_description |
| 9 | package_share = get_package_share_directory("booster_t2_perception") | Assignment / annotation | Updates package_share from get_package_share_directory('booster_t2_perception'). | Evaluated in generate_launch_description; state changes may affect later calls. | package_share |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | config_file = os.path.join( | Assignment / annotation | Updates config_file from os.path.join(package_share, 'config', 'object_detection.yaml'). | Evaluated in generate_launch_description; state changes may affect later calls. | config_file |
| 12 | package_share, | Statement / continuation | Contributes package_share, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 13 | "config", | Statement / continuation | Contributes "config", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 14 | "object_detection.yaml", | Statement / continuation | Contributes "object_detection.yaml", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 15 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | object_detection_node = Node( | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | package='booster_t2_perception', executable='object_detection_node', name='object_detection_node', output='screen', parameters=[config_file]. Runs in generate_launch_description. | Node |
| 18 | package="booster_t2_perception", | Statement / continuation | Contributes package="booster_t2_perception", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 19 | executable="object_detection_node", | Statement / continuation | Contributes executable="object_detection_node", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 20 | name="object_detection_node", | Statement / continuation | Contributes name="object_detection_node", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 21 | output="screen", | Statement / continuation | Contributes output="screen", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 22 | parameters=[config_file], | Statement / continuation | Contributes parameters=[config_file], to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 23 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | return LaunchDescription([ | Return | Exits with LaunchDescription([object_detection_node]). | Control and any result return to the caller. | Caller |
| 26 | object_detection_node, | Statement / continuation | Contributes object_detection_node, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 27 | ]) | Statement / continuation | Contributes ]) to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |

<a id="f-e0fccce118753b"></a>

#### 10.88 Booster_T2/ros2_ws/src/booster_t2_perception/launch/ocr_perception.launch.py

- Package and format booster_t2_perception · python · mode depends on caller. 145 lines.
- Role ROS launch graph for ocr perception.
- Entry ROS launch action.
- References [Booster_T2/dashboard/backend/app/robots/booster_t2/actions.py](part_037.md#f-c0bcadef58d2cf), [Booster_T2/dashboard/backend/app/robots/paths.py](part_039.md#f-6654ac10ffde0b), [Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/paths.py](part_002.md#f-a4a34ea45a117d).
- Referenced by No incoming static filename match.
- Definitions generate_launch_description L22.

**Original source with line numbers**

```python
    1  from pathlib import Path
    2  
    3  from ament_index_python.packages import (
    4      get_package_share_directory,
    5  )
    6  
    7  from launch import LaunchDescription
    8  
    9  from launch.actions import DeclareLaunchArgument
   10  
   11  from launch.conditions import IfCondition
   12  
   13  from launch.substitutions import LaunchConfiguration
   14  
   15  from launch_ros.actions import Node
   16  
   17  from launch_ros.parameter_descriptions import ParameterValue
   18  
   19  from booster_t2_perception.paths import fixture_image
   20  
   21  
   22  def generate_launch_description():
   23  
   24      # 01. Locate the installed package.
   25  
   26      package_share = Path(
   27          get_package_share_directory(
   28              "booster_t2_perception"
   29          )
   30      )
   31  
   32      # 02. Locate the default configuration files.
   33  
   34      camera_config_path = (
   35          package_share
   36          / "config"
   37          / "camera.yaml"
   38      )
   39  
   40      ocr_config_path = (
   41          package_share
   42          / "config"
   43          / "ocr.yaml"
   44      )
   45  
   46      # 03. Locate the default test photograph.
   47  
   48      default_image = fixture_image("ocr/ocr_02_bilingual.jpg")
   49  
   50      # 04. Declare launch arguments.
   51  
   52      camera_mode_arg = DeclareLaunchArgument(
   53          "camera_mode",
   54          default_value="image",
   55          description="Camera input mode",
   56      )
   57  
   58      camera_source_arg = DeclareLaunchArgument(
   59          "camera_source",
   60          default_value=str(default_image),
   61          description="Camera image, directory or video",
   62      )
   63  
   64      camera_config_arg = DeclareLaunchArgument(
   65          "camera_config",
   66          default_value=str(camera_config_path),
   67          description="Camera YAML configuration",
   68      )
   69  
   70      ocr_config_arg = DeclareLaunchArgument(
   71          "ocr_config",
   72          default_value=str(ocr_config_path),
   73          description="OCR YAML configuration",
   74      )
   75  
   76      use_fake_camera_arg = DeclareLaunchArgument(
   77          "use_fake_camera",
   78          default_value="true",
   79          description="Enable simulated camera input",
   80      )
   81  
   82      # 05. Configure the extended camera node.
   83  
   84      camera_node = Node(
   85  
   86          package="booster_t2_perception",
   87  
   88          executable="extended_camera_node",
   89  
   90          name="fake_camera_node",
   91  
   92          output="screen",
   93  
   94          condition=IfCondition(
   95              LaunchConfiguration("use_fake_camera")
   96          ),
   97  
   98          parameters=[
   99  
  100              LaunchConfiguration("camera_config"),
  101  
  102              {
  103                  "mode": ParameterValue(
  104                      LaunchConfiguration("camera_mode"),
  105                      value_type=str,
  106                  ),
  107  
  108                  "source": ParameterValue(
  109                      LaunchConfiguration("camera_source"),
  110                      value_type=str,
  111                  ),
  112              },
  113          ],
  114      )
  115  
  116      # 06. Configure the production OCR node.
  117  
  118      ocr_node = Node(
  119  
  120          package="booster_t2_perception",
  121  
  122          executable="ocr_node",
  123  
  124          name="ocr_node",
  125  
  126          output="screen",
  127  
  128          parameters=[
  129              LaunchConfiguration("ocr_config"),
  130          ],
  131      )
  132  
  133      # 07. Return the complete launch system.
  134  
  135      return LaunchDescription([
  136  
  137          camera_mode_arg,
  138          camera_source_arg,
  139          camera_config_arg,
  140          ocr_config_arg,
  141          use_fake_camera_arg,
  142  
  143          camera_node,
  144          ocr_node,
  145      ])
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | from ament_index_python.packages import ( | Python import | from ament_index_python.packages import get_package_share_directory | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 | get_package_share_directory, | Statement / continuation | Contributes get_package_share_directory, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | from launch import LaunchDescription | Python import | from launch import LaunchDescription | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | from launch.actions import DeclareLaunchArgument | Python import | from launch.actions import DeclareLaunchArgument | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | from launch.conditions import IfCondition | Python import | from launch.conditions import IfCondition | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | from launch.substitutions import LaunchConfiguration | Python import | from launch.substitutions import LaunchConfiguration | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | from launch_ros.actions import Node | Python import | from launch_ros.actions import Node | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | from launch_ros.parameter_descriptions import ParameterValue | Python import | from launch_ros.parameter_descriptions import ParameterValue | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | from booster_t2_perception.paths import fixture_image | Python import | from booster_t2_perception.paths import fixture_image | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | def generate_launch_description(): | Function definition | Binds generate_launch_description with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | generate_launch_description |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | # 01. Locate the installed package. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | package_share = Path( | Assignment / annotation | Updates package_share from Path(get_package_share_directory('booster_t2_perception')). | Evaluated in generate_launch_description; state changes may affect later calls. | package_share |
| 27 | get_package_share_directory( | Function or method call | Applies get_package_share_directory to 'booster_t2_perception'. | Runs when generate_launch_description reaches the expression. | get_package_share_directory |
| 28 | "booster_t2_perception" | Statement / continuation | Contributes "booster_t2_perception" to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 29 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 30 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | # 02. Locate the default configuration files. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | camera_config_path = ( | Assignment / annotation | Updates camera_config_path from package_share / 'config' / 'camera.yaml'. | Evaluated in generate_launch_description; state changes may affect later calls. | camera_config_path |
| 35 | package_share | Statement / continuation | Contributes package_share to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 36 | / "config" | Statement / continuation | Contributes / "config" to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 37 | / "camera.yaml" | Statement / continuation | Contributes / "camera.yaml" to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 38 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | ocr_config_path = ( | Assignment / annotation | Updates ocr_config_path from package_share / 'config' / 'ocr.yaml'. | Evaluated in generate_launch_description; state changes may affect later calls. | ocr_config_path |
| 41 | package_share | Statement / continuation | Contributes package_share to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 42 | / "config" | Statement / continuation | Contributes / "config" to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 43 | / "ocr.yaml" | Statement / continuation | Contributes / "ocr.yaml" to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 44 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | # 03. Locate the default test photograph. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | default_image = fixture_image("ocr/ocr_02_bilingual.jpg") | Assignment / annotation | Updates default_image from fixture_image('ocr/ocr_02_bilingual.jpg'). | Evaluated in generate_launch_description; state changes may affect later calls. | default_image |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | # 04. Declare launch arguments. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | camera_mode_arg = DeclareLaunchArgument( | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'camera_mode', default_value='image', description='Camera input mode'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 53 | "camera_mode", | Statement / continuation | Contributes "camera_mode", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 54 | default_value="image", | Statement / continuation | Contributes default_value="image", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 55 | description="Camera input mode", | Statement / continuation | Contributes description="Camera input mode", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 56 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | camera_source_arg = DeclareLaunchArgument( | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'camera_source', default_value=str(default_image), description='Camera image, directory or video'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 59 | "camera_source", | Statement / continuation | Contributes "camera_source", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 60 | default_value=str(default_image), | Function or method call | Applies str to default_image. | Runs when generate_launch_description reaches the expression. | str |
| 61 | description="Camera image, directory or video", | Statement / continuation | Contributes description="Camera image, directory or video", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 62 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | camera_config_arg = DeclareLaunchArgument( | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'camera_config', default_value=str(camera_config_path), description='Camera YAML configuration'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 65 | "camera_config", | Statement / continuation | Contributes "camera_config", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 66 | default_value=str(camera_config_path), | Function or method call | Applies str to camera_config_path. | Runs when generate_launch_description reaches the expression. | str |
| 67 | description="Camera YAML configuration", | Statement / continuation | Contributes description="Camera YAML configuration", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 68 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | ocr_config_arg = DeclareLaunchArgument( | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'ocr_config', default_value=str(ocr_config_path), description='OCR YAML configuration'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 71 | "ocr_config", | Statement / continuation | Contributes "ocr_config", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 72 | default_value=str(ocr_config_path), | Function or method call | Applies str to ocr_config_path. | Runs when generate_launch_description reaches the expression. | str |
| 73 | description="OCR YAML configuration", | Statement / continuation | Contributes description="OCR YAML configuration", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 74 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 | use_fake_camera_arg = DeclareLaunchArgument( | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'use_fake_camera', default_value='true', description='Enable simulated camera input'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 77 | "use_fake_camera", | Statement / continuation | Contributes "use_fake_camera", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 78 | default_value="true", | Statement / continuation | Contributes default_value="true", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 79 | description="Enable simulated camera input", | Statement / continuation | Contributes description="Enable simulated camera input", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 80 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 | # 05. Configure the extended camera node. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 83 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 84 | camera_node = Node( | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | package='booster_t2_perception', executable='extended_camera_node', name='fake_camera_node', output='screen', condition=IfCondition(LaunchConfiguration('use_fake_camera')), p…. Runs in generate_launch_description. | Node |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 | package="booster_t2_perception", | Statement / continuation | Contributes package="booster_t2_perception", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 88 | executable="extended_camera_node", | Statement / continuation | Contributes executable="extended_camera_node", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 89 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 90 | name="fake_camera_node", | Statement / continuation | Contributes name="fake_camera_node", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 | output="screen", | Statement / continuation | Contributes output="screen", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 93 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 94 | condition=IfCondition( | Function or method call | Applies IfCondition to LaunchConfiguration('use_fake_camera'). | Runs when generate_launch_description reaches the expression. | IfCondition |
| 95 | LaunchConfiguration("use_fake_camera") | Function or method call | Applies LaunchConfiguration to 'use_fake_camera'. | Runs when generate_launch_description reaches the expression. | LaunchConfiguration |
| 96 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 | parameters=[ | Statement / continuation | Contributes parameters=[ to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 99 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 100 | LaunchConfiguration("camera_config"), | Function or method call | Applies LaunchConfiguration to 'camera_config'. | Runs when generate_launch_description reaches the expression. | LaunchConfiguration |
| 101 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 102 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 103 | "mode": ParameterValue( | API call | Invokes ParameterValue with the resolved arguments. | LaunchConfiguration('camera_mode'), value_type=str. Runs in generate_launch_description. | ParameterValue |
| 104 | LaunchConfiguration("camera_mode"), | Function or method call | Applies LaunchConfiguration to 'camera_mode'. | Runs when generate_launch_description reaches the expression. | LaunchConfiguration |
| 105 | value_type=str, | Statement / continuation | Contributes value_type=str, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 106 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 | "source": ParameterValue( | API call | Invokes ParameterValue with the resolved arguments. | LaunchConfiguration('camera_source'), value_type=str. Runs in generate_launch_description. | ParameterValue |
| 109 | LaunchConfiguration("camera_source"), | Function or method call | Applies LaunchConfiguration to 'camera_source'. | Runs when generate_launch_description reaches the expression. | LaunchConfiguration |
| 110 | value_type=str, | Statement / continuation | Contributes value_type=str, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 111 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 112 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 113 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 114 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 115 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 116 | # 06. Configure the production OCR node. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 117 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 118 | ocr_node = Node( | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | package='booster_t2_perception', executable='ocr_node', name='ocr_node', output='screen', parameters=[LaunchConfiguration('ocr_config')]. Runs in generate_launch_description. | Node |
| 119 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 120 | package="booster_t2_perception", | Statement / continuation | Contributes package="booster_t2_perception", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 121 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 122 | executable="ocr_node", | Statement / continuation | Contributes executable="ocr_node", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 123 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 124 | name="ocr_node", | Statement / continuation | Contributes name="ocr_node", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 125 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 126 | output="screen", | Statement / continuation | Contributes output="screen", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 127 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 128 | parameters=[ | Statement / continuation | Contributes parameters=[ to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 129 | LaunchConfiguration("ocr_config"), | Function or method call | Applies LaunchConfiguration to 'ocr_config'. | Runs when generate_launch_description reaches the expression. | LaunchConfiguration |
| 130 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 131 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 132 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 133 | # 07. Return the complete launch system. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 134 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 135 | return LaunchDescription([ | Return | Exits with LaunchDescription([camera_mode_arg, camera_source_arg, camera_config_arg, ocr_config_arg, use_fake_camera_arg, camera_node, ocr_node]). | Control and any result return to the caller. | Caller |
| 136 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 137 | camera_mode_arg, | Statement / continuation | Contributes camera_mode_arg, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 138 | camera_source_arg, | Statement / continuation | Contributes camera_source_arg, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 139 | camera_config_arg, | Statement / continuation | Contributes camera_config_arg, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 140 | ocr_config_arg, | Statement / continuation | Contributes ocr_config_arg, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 141 | use_fake_camera_arg, | Statement / continuation | Contributes use_fake_camera_arg, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 142 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 143 | camera_node, | Statement / continuation | Contributes camera_node, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 144 | ocr_node, | Statement / continuation | Contributes ocr_node, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 145 | ]) | Statement / continuation | Contributes ]) to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |

<a id="f-f834af64f6229a"></a>

#### 10.89 Booster_T2/ros2_ws/src/booster_t2_perception/launch/yolo_perception.launch.py

- Package and format booster_t2_perception · python · mode depends on caller. 109 lines.
- Role ROS launch graph for yolo perception.
- Entry ROS launch action.
- References [Booster_T2/dashboard/backend/app/robots/booster_t2/actions.py](part_037.md#f-c0bcadef58d2cf), [Booster_T2/dashboard/backend/app/robots/paths.py](part_039.md#f-6654ac10ffde0b), [Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/paths.py](part_002.md#f-a4a34ea45a117d), [Booster_T2/ros2_ws/src/booster_t2_perception/config/camera.yaml](#f-b3c88a5ec7a0ed), [Booster_T2/ros2_ws/src/booster_t2_perception/config/yolo.yaml](#f-457371df28088c).
- Referenced by No incoming static filename match.
- Definitions generate_launch_description L18.

**Original source with line numbers**

```python
    1  """Launch the YOLO perception pipeline."""
    2  
    3  from pathlib import Path
    4  
    5  from ament_index_python.packages import (
    6      get_package_share_directory,
    7  )
    8  from launch import LaunchDescription
    9  from launch.actions import DeclareLaunchArgument
   10  from launch.conditions import IfCondition
   11  from launch.substitutions import LaunchConfiguration
   12  from launch_ros.actions import Node
   13  from launch_ros.parameter_descriptions import ParameterValue
   14  
   15  from booster_t2_perception.paths import fixture_image, yolo_model
   16  
   17  
   18  def generate_launch_description():
   19  
   20      share = Path(
   21          get_package_share_directory(
   22              "booster_t2_perception"
   23          )
   24      )
   25  
   26      default_source = fixture_image("yolo/yolo_02_bus.jpg")
   27      default_model = yolo_model()
   28  
   29      arguments = [
   30          DeclareLaunchArgument(
   31              "use_fake_camera",
   32              default_value="true",
   33          ),
   34          DeclareLaunchArgument(
   35              "camera_mode",
   36              default_value="image",
   37          ),
   38          DeclareLaunchArgument(
   39              "camera_source",
   40              default_value=str(default_source),
   41          ),
   42          DeclareLaunchArgument(
   43              "camera_config",
   44              default_value=str(
   45                  share / "config/camera.yaml"
   46              ),
   47          ),
   48          DeclareLaunchArgument(
   49              "yolo_config",
   50              default_value=str(
   51                  share / "config/yolo.yaml"
   52              ),
   53          ),
   54          DeclareLaunchArgument(
   55              "model_path",
   56              default_value=str(default_model),
   57          ),
   58          DeclareLaunchArgument(
   59              "device",
   60              default_value="cuda:0",
   61          ),
   62      ]
   63  
   64      camera = Node(
   65          package="booster_t2_perception",
   66          executable="extended_camera_node",
   67          name="fake_camera_node",
   68          output="screen",
   69          condition=IfCondition(
   70              LaunchConfiguration("use_fake_camera")
   71          ),
   72          parameters=[
   73              LaunchConfiguration("camera_config"),
   74              {
   75                  "mode": ParameterValue(
   76                      LaunchConfiguration("camera_mode"),
   77                      value_type=str,
   78                  ),
   79                  "source": ParameterValue(
   80                      LaunchConfiguration("camera_source"),
   81                      value_type=str,
   82                  ),
   83              },
   84          ],
   85      )
   86  
   87      yolo = Node(
   88          package="booster_t2_perception",
   89          executable="yolo_node",
   90          name="yolo_node",
   91          output="screen",
   92          parameters=[
   93              LaunchConfiguration("yolo_config"),
   94              {
   95                  "model_path": ParameterValue(
   96                      LaunchConfiguration("model_path"),
   97                      value_type=str,
   98                  ),
   99                  "device": ParameterValue(
  100                      LaunchConfiguration("device"),
  101                      value_type=str,
  102                  ),
  103              },
  104          ],
  105      )
  106  
  107      return LaunchDescription(
  108          arguments + [camera, yolo]
  109      )
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Launch the YOLO perception pipeline.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | from ament_index_python.packages import ( | Python import | from ament_index_python.packages import get_package_share_directory | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | get_package_share_directory, | Statement / continuation | Contributes get_package_share_directory, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 8 | from launch import LaunchDescription | Python import | from launch import LaunchDescription | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 | from launch.actions import DeclareLaunchArgument | Python import | from launch.actions import DeclareLaunchArgument | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 | from launch.conditions import IfCondition | Python import | from launch.conditions import IfCondition | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 | from launch.substitutions import LaunchConfiguration | Python import | from launch.substitutions import LaunchConfiguration | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 | from launch_ros.actions import Node | Python import | from launch_ros.actions import Node | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 | from launch_ros.parameter_descriptions import ParameterValue | Python import | from launch_ros.parameter_descriptions import ParameterValue | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | from booster_t2_perception.paths import fixture_image, yolo_model | Python import | from booster_t2_perception.paths import fixture_image, yolo_model | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | def generate_launch_description(): | Function definition | Binds generate_launch_description with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | generate_launch_description |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | share = Path( | Assignment / annotation | Updates share from Path(get_package_share_directory('booster_t2_perception')). | Evaluated in generate_launch_description; state changes may affect later calls. | share |
| 21 | get_package_share_directory( | Function or method call | Applies get_package_share_directory to 'booster_t2_perception'. | Runs when generate_launch_description reaches the expression. | get_package_share_directory |
| 22 | "booster_t2_perception" | Statement / continuation | Contributes "booster_t2_perception" to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 23 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 24 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | default_source = fixture_image("yolo/yolo_02_bus.jpg") | Assignment / annotation | Updates default_source from fixture_image('yolo/yolo_02_bus.jpg'). | Evaluated in generate_launch_description; state changes may affect later calls. | default_source |
| 27 | default_model = yolo_model() | Assignment / annotation | Updates default_model from yolo_model(). | Evaluated in generate_launch_description; state changes may affect later calls. | default_model |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | arguments = [ | Assignment / annotation | Updates arguments from [DeclareLaunchArgument('use_fake_camera', default_value='true'), DeclareLaunchArgument('camera_mode', default_value='image'), DeclareLaunchArgument('camera_sou…. | Evaluated in generate_launch_description; state changes may affect later calls. | arguments |
| 30 | DeclareLaunchArgument( | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'use_fake_camera', default_value='true'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 31 | "use_fake_camera", | Statement / continuation | Contributes "use_fake_camera", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 32 | default_value="true", | Statement / continuation | Contributes default_value="true", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 33 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 34 | DeclareLaunchArgument( | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'camera_mode', default_value='image'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 35 | "camera_mode", | Statement / continuation | Contributes "camera_mode", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 36 | default_value="image", | Statement / continuation | Contributes default_value="image", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 37 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 38 | DeclareLaunchArgument( | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'camera_source', default_value=str(default_source). Runs in generate_launch_description. | DeclareLaunchArgument |
| 39 | "camera_source", | Statement / continuation | Contributes "camera_source", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 40 | default_value=str(default_source), | Function or method call | Applies str to default_source. | Runs when generate_launch_description reaches the expression. | str |
| 41 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 | DeclareLaunchArgument( | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'camera_config', default_value=str(share / 'config/camera.yaml'). Runs in generate_launch_description. | DeclareLaunchArgument |
| 43 | "camera_config", | Statement / continuation | Contributes "camera_config", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 44 | default_value=str( | Function or method call | Applies str to share / 'config/camera.yaml'. | Runs when generate_launch_description reaches the expression. | str |
| 45 | share / "config/camera.yaml" | Statement / continuation | Contributes share / "config/camera.yaml" to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 46 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 47 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 48 | DeclareLaunchArgument( | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'yolo_config', default_value=str(share / 'config/yolo.yaml'). Runs in generate_launch_description. | DeclareLaunchArgument |
| 49 | "yolo_config", | Statement / continuation | Contributes "yolo_config", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 50 | default_value=str( | Function or method call | Applies str to share / 'config/yolo.yaml'. | Runs when generate_launch_description reaches the expression. | str |
| 51 | share / "config/yolo.yaml" | Statement / continuation | Contributes share / "config/yolo.yaml" to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 52 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 53 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 54 | DeclareLaunchArgument( | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'model_path', default_value=str(default_model). Runs in generate_launch_description. | DeclareLaunchArgument |
| 55 | "model_path", | Statement / continuation | Contributes "model_path", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 56 | default_value=str(default_model), | Function or method call | Applies str to default_model. | Runs when generate_launch_description reaches the expression. | str |
| 57 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 58 | DeclareLaunchArgument( | Launch argument declaration | Exposes a launch substitution and its default. Command-line overrides are resolved by launch. | 'device', default_value='cuda:0'. Runs in generate_launch_description. | DeclareLaunchArgument |
| 59 | "device", | Statement / continuation | Contributes "device", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 60 | default_value="cuda:0", | Statement / continuation | Contributes default_value="cuda:0", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 61 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 62 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | camera = Node( | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | package='booster_t2_perception', executable='extended_camera_node', name='fake_camera_node', output='screen', condition=IfCondition(LaunchConfiguration('use_fake_camera')), p…. Runs in generate_launch_description. | Node |
| 65 | package="booster_t2_perception", | Statement / continuation | Contributes package="booster_t2_perception", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 66 | executable="extended_camera_node", | Statement / continuation | Contributes executable="extended_camera_node", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 67 | name="fake_camera_node", | Statement / continuation | Contributes name="fake_camera_node", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 68 | output="screen", | Statement / continuation | Contributes output="screen", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 69 | condition=IfCondition( | Function or method call | Applies IfCondition to LaunchConfiguration('use_fake_camera'). | Runs when generate_launch_description reaches the expression. | IfCondition |
| 70 | LaunchConfiguration("use_fake_camera") | Function or method call | Applies LaunchConfiguration to 'use_fake_camera'. | Runs when generate_launch_description reaches the expression. | LaunchConfiguration |
| 71 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 72 | parameters=[ | Statement / continuation | Contributes parameters=[ to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 73 | LaunchConfiguration("camera_config"), | Function or method call | Applies LaunchConfiguration to 'camera_config'. | Runs when generate_launch_description reaches the expression. | LaunchConfiguration |
| 74 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 75 | "mode": ParameterValue( | API call | Invokes ParameterValue with the resolved arguments. | LaunchConfiguration('camera_mode'), value_type=str. Runs in generate_launch_description. | ParameterValue |
| 76 | LaunchConfiguration("camera_mode"), | Function or method call | Applies LaunchConfiguration to 'camera_mode'. | Runs when generate_launch_description reaches the expression. | LaunchConfiguration |
| 77 | value_type=str, | Statement / continuation | Contributes value_type=str, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 78 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 79 | "source": ParameterValue( | API call | Invokes ParameterValue with the resolved arguments. | LaunchConfiguration('camera_source'), value_type=str. Runs in generate_launch_description. | ParameterValue |
| 80 | LaunchConfiguration("camera_source"), | Function or method call | Applies LaunchConfiguration to 'camera_source'. | Runs when generate_launch_description reaches the expression. | LaunchConfiguration |
| 81 | value_type=str, | Statement / continuation | Contributes value_type=str, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 82 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 83 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 84 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 85 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 | yolo = Node( | Node constructor / launch action | Creates the named runtime object or describes the process that launch will start. | package='booster_t2_perception', executable='yolo_node', name='yolo_node', output='screen', parameters=[LaunchConfiguration('yolo_config'), {'model_path': ParameterValue(Laun…. Runs in generate_launch_description. | Node |
| 88 | package="booster_t2_perception", | Statement / continuation | Contributes package="booster_t2_perception", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 89 | executable="yolo_node", | Statement / continuation | Contributes executable="yolo_node", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 90 | name="yolo_node", | Statement / continuation | Contributes name="yolo_node", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 91 | output="screen", | Statement / continuation | Contributes output="screen", to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 92 | parameters=[ | Statement / continuation | Contributes parameters=[ to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 93 | LaunchConfiguration("yolo_config"), | Function or method call | Applies LaunchConfiguration to 'yolo_config'. | Runs when generate_launch_description reaches the expression. | LaunchConfiguration |
| 94 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 95 | "model_path": ParameterValue( | API call | Invokes ParameterValue with the resolved arguments. | LaunchConfiguration('model_path'), value_type=str. Runs in generate_launch_description. | ParameterValue |
| 96 | LaunchConfiguration("model_path"), | Function or method call | Applies LaunchConfiguration to 'model_path'. | Runs when generate_launch_description reaches the expression. | LaunchConfiguration |
| 97 | value_type=str, | Statement / continuation | Contributes value_type=str, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 98 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 99 | "device": ParameterValue( | API call | Invokes ParameterValue with the resolved arguments. | LaunchConfiguration('device'), value_type=str. Runs in generate_launch_description. | ParameterValue |
| 100 | LaunchConfiguration("device"), | Function or method call | Applies LaunchConfiguration to 'device'. | Runs when generate_launch_description reaches the expression. | LaunchConfiguration |
| 101 | value_type=str, | Statement / continuation | Contributes value_type=str, to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 102 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 103 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 104 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 105 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 106 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 107 | return LaunchDescription( | Return | Exits with LaunchDescription(arguments + [camera, yolo]). | Control and any result return to the caller. | Caller |
| 108 | arguments + [camera, yolo] | Statement / continuation | Contributes arguments + [camera, yolo] to the surrounding expression, declaration or configuration. | Interpreted in generate_launch_description; effects depend on adjacent lines. | Enclosing construct |
| 109 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-3409548448fded"></a>

#### 10.90 Booster_T2/ros2_ws/src/booster_t2_perception/offline_pkg/04_TEST_LOGS/yolo_object_json/latest_objects_pretty.json

- Package and format booster_t2_perception · json · mode depends on caller. 79 lines.
- Role latest objects pretty — ROS 2 node, interface, configuration or launch support.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by [Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/objects_json_saver_node.py](part_002.md#f-36c80c7fb15a24).

**Original source with line numbers**

```json
    1  {
    2    "stamp": {
    3      "sec": 1787354715,
    4      "nanosec": 447172613
    5    },
    6    "frame_id": "camera_color_optical_frame",
    7    "image_width": 810,
    8    "image_height": 1080,
    9    "detections": [
   10      {
   11        "class_id": 5,
   12        "class_name": "bus",
   13        "confidence": 0.8734486699104309,
   14        "bbox_xyxy": {
   15          "x1": 22.87126922607422,
   16          "y1": 231.27731323242188,
   17          "x2": 805.002685546875,
   18          "y2": 756.8404541015625
   19        }
   20      },
   21      {
   22        "class_id": 0,
   23        "class_name": "person",
   24        "confidence": 0.865691065788269,
   25        "bbox_xyxy": {
   26          "x1": 48.550445556640625,
   27          "y1": 398.55230712890625,
   28          "x2": 245.34559631347656,
   29          "y2": 902.7026977539062
   30        }
   31      },
   32      {
   33        "class_id": 0,
   34        "class_name": "person",
   35        "confidence": 0.8528355360031128,
   36        "bbox_xyxy": {
   37          "x1": 669.472900390625,
   38          "y1": 392.1859436035156,
   39          "x2": 809.7200317382812,
   40          "y2": 877.0354614257812
   41        }
   42      },
   43      {
   44        "class_id": 0,
   45        "class_name": "person",
   46        "confidence": 0.8252246379852295,
   47        "bbox_xyxy": {
   48          "x1": 221.5172882080078,
   49          "y1": 405.79864501953125,
   50          "x2": 344.9706115722656,
   51          "y2": 857.53662109375
   52        }
   53      },
   54      {
   55        "class_id": 0,
   56        "class_name": "person",
   57        "confidence": 0.2611125111579895,
   58        "bbox_xyxy": {
   59          "x1": 0.0,
   60          "y1": 550.5250244140625,
   61          "x2": 63.00692367553711,
   62          "y2": 873.4429321289062
   63        }
   64      },
   65      {
   66        "class_id": 11,
   67        "class_name": "stop sign",
   68        "confidence": 0.2550688683986664,
   69        "bbox_xyxy": {
   70          "x1": 0.058167457580566406,
   71          "y1": 254.45938110351562,
   72          "x2": 32.55739974975586,
   73          "y2": 324.8741760253906
   74        }
   75      }
   76    ],
   77    "_saved_by": "objects_json_saver_node",
   78    "_saved_wall_time": "2026-08-22T04:25:15"
   79  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 2 | "stamp": { | Configuration field | Sets stamp to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3 | "sec": 1787354715, | Configuration field | Sets sec to 1787354715,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 4 | "nanosec": 447172613 | Configuration field | Sets nanosec to 447172613. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 5 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 6 | "frame_id": "camera_color_optical_frame", | Configuration field | Sets frame_id to "camera_color_optical_frame",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 7 | "image_width": 810, | Configuration field | Sets image_width to 810,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 8 | "image_height": 1080, | Configuration field | Sets image_height to 1080,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 9 | "detections": [ | Configuration field | Sets detections to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | "class_id": 5, | Configuration field | Sets class_id to 5,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 12 | "class_name": "bus", | Configuration field | Sets class_name to "bus",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 13 | "confidence": 0.8734486699104309, | Configuration field | Sets confidence to 0.8734486699104309,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 14 | "bbox_xyxy": { | Configuration field | Sets bbox_xyxy to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 15 | "x1": 22.87126922607422, | Configuration field | Sets x1 to 22.87126922607422,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 16 | "y1": 231.27731323242188, | Configuration field | Sets y1 to 231.27731323242188,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 17 | "x2": 805.002685546875, | Configuration field | Sets x2 to 805.002685546875,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 18 | "y2": 756.8404541015625 | Configuration field | Sets y2 to 756.8404541015625. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 19 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 22 | "class_id": 0, | Configuration field | Sets class_id to 0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 23 | "class_name": "person", | Configuration field | Sets class_name to "person",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 24 | "confidence": 0.865691065788269, | Configuration field | Sets confidence to 0.865691065788269,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 25 | "bbox_xyxy": { | Configuration field | Sets bbox_xyxy to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 26 | "x1": 48.550445556640625, | Configuration field | Sets x1 to 48.550445556640625,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 27 | "y1": 398.55230712890625, | Configuration field | Sets y1 to 398.55230712890625,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 28 | "x2": 245.34559631347656, | Configuration field | Sets x2 to 245.34559631347656,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 29 | "y2": 902.7026977539062 | Configuration field | Sets y2 to 902.7026977539062. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 30 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 31 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 32 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 33 | "class_id": 0, | Configuration field | Sets class_id to 0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 34 | "class_name": "person", | Configuration field | Sets class_name to "person",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 35 | "confidence": 0.8528355360031128, | Configuration field | Sets confidence to 0.8528355360031128,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 36 | "bbox_xyxy": { | Configuration field | Sets bbox_xyxy to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 37 | "x1": 669.472900390625, | Configuration field | Sets x1 to 669.472900390625,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 38 | "y1": 392.1859436035156, | Configuration field | Sets y1 to 392.1859436035156,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 39 | "x2": 809.7200317382812, | Configuration field | Sets x2 to 809.7200317382812,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 40 | "y2": 877.0354614257812 | Configuration field | Sets y2 to 877.0354614257812. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 41 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 43 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 44 | "class_id": 0, | Configuration field | Sets class_id to 0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 45 | "class_name": "person", | Configuration field | Sets class_name to "person",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 46 | "confidence": 0.8252246379852295, | Configuration field | Sets confidence to 0.8252246379852295,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 47 | "bbox_xyxy": { | Configuration field | Sets bbox_xyxy to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 48 | "x1": 221.5172882080078, | Configuration field | Sets x1 to 221.5172882080078,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 49 | "y1": 405.79864501953125, | Configuration field | Sets y1 to 405.79864501953125,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 50 | "x2": 344.9706115722656, | Configuration field | Sets x2 to 344.9706115722656,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 51 | "y2": 857.53662109375 | Configuration field | Sets y2 to 857.53662109375. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 52 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 53 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 54 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 55 | "class_id": 0, | Configuration field | Sets class_id to 0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 56 | "class_name": "person", | Configuration field | Sets class_name to "person",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 57 | "confidence": 0.2611125111579895, | Configuration field | Sets confidence to 0.2611125111579895,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 58 | "bbox_xyxy": { | Configuration field | Sets bbox_xyxy to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 59 | "x1": 0.0, | Configuration field | Sets x1 to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 60 | "y1": 550.5250244140625, | Configuration field | Sets y1 to 550.5250244140625,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 61 | "x2": 63.00692367553711, | Configuration field | Sets x2 to 63.00692367553711,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 62 | "y2": 873.4429321289062 | Configuration field | Sets y2 to 873.4429321289062. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 63 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 64 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 65 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 66 | "class_id": 11, | Configuration field | Sets class_id to 11,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 67 | "class_name": "stop sign", | Configuration field | Sets class_name to "stop sign",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 68 | "confidence": 0.2550688683986664, | Configuration field | Sets confidence to 0.2550688683986664,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 69 | "bbox_xyxy": { | Configuration field | Sets bbox_xyxy to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 70 | "x1": 0.058167457580566406, | Configuration field | Sets x1 to 0.058167457580566406,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 71 | "y1": 254.45938110351562, | Configuration field | Sets y1 to 254.45938110351562,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 72 | "x2": 32.55739974975586, | Configuration field | Sets x2 to 32.55739974975586,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 73 | "y2": 324.8741760253906 | Configuration field | Sets y2 to 324.8741760253906. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 74 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 75 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 76 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 77 | "_saved_by": "objects_json_saver_node", | Configuration field | Sets _saved_by to "objects_json_saver_node",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 78 | "_saved_wall_time": "2026-08-22T04:25:15" | Configuration field | Sets _saved_wall_time to "2026-08-22T04:25:15". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 79 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-514da692b7627a"></a>

#### 10.91 Booster_T2/ros2_ws/src/booster_t2_perception/offline_pkg/04_TEST_LOGS/yolo_object_json/yolo_objects.jsonl

- Package and format booster_t2_perception · json · mode depends on caller. 10 lines.
- Role yolo objects — ROS 2 node, interface, configuration or launch support.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by [Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/objects_json_saver_node.py](part_002.md#f-36c80c7fb15a24).

**Original source with line numbers**

```json
    1  {"stamp": {"sec": 1787354714, "nanosec": 546885525}, "frame_id": "camera_color_optical_frame", "image_width": 810, "image_height": 1080, "detections": [{"class_id": 5, "class_name": "bus", "confidence": 0.8734486699104309, "bbox_xyxy": {"x1": 22.87126922607422, "y1": 231.27731323242188, "x2": 805.002685546875, "y2": 756.8404541015625}}, {"class_id": 0, "class_name": "person", "confidence": 0.865691065788269, "bbox_xyxy": {"x1": 48.550445556640625, "y1": 398.55230712890625, "x2": 245.34559631347656, "y2": 902.7026977539062}}, {"class_id": 0, "class_name": "person", "confidence": 0.8528355360031128, "bbox_xyxy": {"x1": 669.472900390625, "y1": 392.1859436035156, "x2": 809.7200317382812, "y2": 877.0354614257812}}, {"class_id": 0, "class_name": "person", "confidence": 0.8252246379852295, "bbox_xyxy": {"x1": 221.5172882080078, "y1": 405.79864501953125, "x2": 344.9706115722656, "y2": 857.53662109375}}, {"class_id": 0, "class_name": "person", "confidence": 0.2611125111579895, "bbox_xyxy": {"x1": 0.0, "y1": 550.5250244140625, "x2": 63.00692367553711, "y2": 873.4429321289062}}, {"class_id": 11, "class_name": "stop sign", "confidence": 0.2550688683986664, "bbox_xyxy": {"x1": 0.058167457580566406, "y1": 254.45938110351562, "x2": 32.55739974975586, "y2": 324.8741760253906}}], "_saved_by": "objects_json_saver_node", "_saved_wall_time": "2026-08-22T04:25:14"}
    2  {"stamp": {"sec": 1787354714, "nanosec": 647516824}, "frame_id": "camera_color_optical_frame", "image_width": 810, "image_height": 1080, "detections": [{"class_id": 5, "class_name": "bus", "confidence": 0.8734486699104309, "bbox_xyxy": {"x1": 22.87126922607422, "y1": 231.27731323242188, "x2": 805.002685546875, "y2": 756.8404541015625}}, {"class_id": 0, "class_name": "person", "confidence": 0.865691065788269, "bbox_xyxy": {"x1": 48.550445556640625, "y1": 398.55230712890625, "x2": 245.34559631347656, "y2": 902.7026977539062}}, {"class_id": 0, "class_name": "person", "confidence": 0.8528355360031128, "bbox_xyxy": {"x1": 669.472900390625, "y1": 392.1859436035156, "x2": 809.7200317382812, "y2": 877.0354614257812}}, {"class_id": 0, "class_name": "person", "confidence": 0.8252246379852295, "bbox_xyxy": {"x1": 221.5172882080078, "y1": 405.79864501953125, "x2": 344.9706115722656, "y2": 857.53662109375}}, {"class_id": 0, "class_name": "person", "confidence": 0.2611125111579895, "bbox_xyxy": {"x1": 0.0, "y1": 550.5250244140625, "x2": 63.00692367553711, "y2": 873.4429321289062}}, {"class_id": 11, "class_name": "stop sign", "confidence": 0.2550688683986664, "bbox_xyxy": {"x1": 0.058167457580566406, "y1": 254.45938110351562, "x2": 32.55739974975586, "y2": 324.8741760253906}}], "_saved_by": "objects_json_saver_node", "_saved_wall_time": "2026-08-22T04:25:14"}
    3  {"stamp": {"sec": 1787354714, "nanosec": 746641522}, "frame_id": "camera_color_optical_frame", "image_width": 810, "image_height": 1080, "detections": [{"class_id": 5, "class_name": "bus", "confidence": 0.8734486699104309, "bbox_xyxy": {"x1": 22.87126922607422, "y1": 231.27731323242188, "x2": 805.002685546875, "y2": 756.8404541015625}}, {"class_id": 0, "class_name": "person", "confidence": 0.865691065788269, "bbox_xyxy": {"x1": 48.550445556640625, "y1": 398.55230712890625, "x2": 245.34559631347656, "y2": 902.7026977539062}}, {"class_id": 0, "class_name": "person", "confidence": 0.8528355360031128, "bbox_xyxy": {"x1": 669.472900390625, "y1": 392.1859436035156, "x2": 809.7200317382812, "y2": 877.0354614257812}}, {"class_id": 0, "class_name": "person", "confidence": 0.8252246379852295, "bbox_xyxy": {"x1": 221.5172882080078, "y1": 405.79864501953125, "x2": 344.9706115722656, "y2": 857.53662109375}}, {"class_id": 0, "class_name": "person", "confidence": 0.2611125111579895, "bbox_xyxy": {"x1": 0.0, "y1": 550.5250244140625, "x2": 63.00692367553711, "y2": 873.4429321289062}}, {"class_id": 11, "class_name": "stop sign", "confidence": 0.2550688683986664, "bbox_xyxy": {"x1": 0.058167457580566406, "y1": 254.45938110351562, "x2": 32.55739974975586, "y2": 324.8741760253906}}], "_saved_by": "objects_json_saver_node", "_saved_wall_time": "2026-08-22T04:25:14"}
    4  {"stamp": {"sec": 1787354714, "nanosec": 847962121}, "frame_id": "camera_color_optical_frame", "image_width": 810, "image_height": 1080, "detections": [{"class_id": 5, "class_name": "bus", "confidence": 0.8734486699104309, "bbox_xyxy": {"x1": 22.87126922607422, "y1": 231.27731323242188, "x2": 805.002685546875, "y2": 756.8404541015625}}, {"class_id": 0, "class_name": "person", "confidence": 0.865691065788269, "bbox_xyxy": {"x1": 48.550445556640625, "y1": 398.55230712890625, "x2": 245.34559631347656, "y2": 902.7026977539062}}, {"class_id": 0, "class_name": "person", "confidence": 0.8528355360031128, "bbox_xyxy": {"x1": 669.472900390625, "y1": 392.1859436035156, "x2": 809.7200317382812, "y2": 877.0354614257812}}, {"class_id": 0, "class_name": "person", "confidence": 0.8252246379852295, "bbox_xyxy": {"x1": 221.5172882080078, "y1": 405.79864501953125, "x2": 344.9706115722656, "y2": 857.53662109375}}, {"class_id": 0, "class_name": "person", "confidence": 0.2611125111579895, "bbox_xyxy": {"x1": 0.0, "y1": 550.5250244140625, "x2": 63.00692367553711, "y2": 873.4429321289062}}, {"class_id": 11, "class_name": "stop sign", "confidence": 0.2550688683986664, "bbox_xyxy": {"x1": 0.058167457580566406, "y1": 254.45938110351562, "x2": 32.55739974975586, "y2": 324.8741760253906}}], "_saved_by": "objects_json_saver_node", "_saved_wall_time": "2026-08-22T04:25:14"}
    5  {"stamp": {"sec": 1787354714, "nanosec": 947673820}, "frame_id": "camera_color_optical_frame", "image_width": 810, "image_height": 1080, "detections": [{"class_id": 5, "class_name": "bus", "confidence": 0.8734486699104309, "bbox_xyxy": {"x1": 22.87126922607422, "y1": 231.27731323242188, "x2": 805.002685546875, "y2": 756.8404541015625}}, {"class_id": 0, "class_name": "person", "confidence": 0.865691065788269, "bbox_xyxy": {"x1": 48.550445556640625, "y1": 398.55230712890625, "x2": 245.34559631347656, "y2": 902.7026977539062}}, {"class_id": 0, "class_name": "person", "confidence": 0.8528355360031128, "bbox_xyxy": {"x1": 669.472900390625, "y1": 392.1859436035156, "x2": 809.7200317382812, "y2": 877.0354614257812}}, {"class_id": 0, "class_name": "person", "confidence": 0.8252246379852295, "bbox_xyxy": {"x1": 221.5172882080078, "y1": 405.79864501953125, "x2": 344.9706115722656, "y2": 857.53662109375}}, {"class_id": 0, "class_name": "person", "confidence": 0.2611125111579895, "bbox_xyxy": {"x1": 0.0, "y1": 550.5250244140625, "x2": 63.00692367553711, "y2": 873.4429321289062}}, {"class_id": 11, "class_name": "stop sign", "confidence": 0.2550688683986664, "bbox_xyxy": {"x1": 0.058167457580566406, "y1": 254.45938110351562, "x2": 32.55739974975586, "y2": 324.8741760253906}}], "_saved_by": "objects_json_saver_node", "_saved_wall_time": "2026-08-22T04:25:15"}
    6  {"stamp": {"sec": 1787354715, "nanosec": 46604518}, "frame_id": "camera_color_optical_frame", "image_width": 810, "image_height": 1080, "detections": [{"class_id": 5, "class_name": "bus", "confidence": 0.8734486699104309, "bbox_xyxy": {"x1": 22.87126922607422, "y1": 231.27731323242188, "x2": 805.002685546875, "y2": 756.8404541015625}}, {"class_id": 0, "class_name": "person", "confidence": 0.865691065788269, "bbox_xyxy": {"x1": 48.550445556640625, "y1": 398.55230712890625, "x2": 245.34559631347656, "y2": 902.7026977539062}}, {"class_id": 0, "class_name": "person", "confidence": 0.8528355360031128, "bbox_xyxy": {"x1": 669.472900390625, "y1": 392.1859436035156, "x2": 809.7200317382812, "y2": 877.0354614257812}}, {"class_id": 0, "class_name": "person", "confidence": 0.8252246379852295, "bbox_xyxy": {"x1": 221.5172882080078, "y1": 405.79864501953125, "x2": 344.9706115722656, "y2": 857.53662109375}}, {"class_id": 0, "class_name": "person", "confidence": 0.2611125111579895, "bbox_xyxy": {"x1": 0.0, "y1": 550.5250244140625, "x2": 63.00692367553711, "y2": 873.4429321289062}}, {"class_id": 11, "class_name": "stop sign", "confidence": 0.2550688683986664, "bbox_xyxy": {"x1": 0.058167457580566406, "y1": 254.45938110351562, "x2": 32.55739974975586, "y2": 324.8741760253906}}], "_saved_by": "objects_json_saver_node", "_saved_wall_time": "2026-08-22T04:25:15"}
    7  {"stamp": {"sec": 1787354715, "nanosec": 147051617}, "frame_id": "camera_color_optical_frame", "image_width": 810, "image_height": 1080, "detections": [{"class_id": 5, "class_name": "bus", "confidence": 0.8734486699104309, "bbox_xyxy": {"x1": 22.87126922607422, "y1": 231.27731323242188, "x2": 805.002685546875, "y2": 756.8404541015625}}, {"class_id": 0, "class_name": "person", "confidence": 0.865691065788269, "bbox_xyxy": {"x1": 48.550445556640625, "y1": 398.55230712890625, "x2": 245.34559631347656, "y2": 902.7026977539062}}, {"class_id": 0, "class_name": "person", "confidence": 0.8528355360031128, "bbox_xyxy": {"x1": 669.472900390625, "y1": 392.1859436035156, "x2": 809.7200317382812, "y2": 877.0354614257812}}, {"class_id": 0, "class_name": "person", "confidence": 0.8252246379852295, "bbox_xyxy": {"x1": 221.5172882080078, "y1": 405.79864501953125, "x2": 344.9706115722656, "y2": 857.53662109375}}, {"class_id": 0, "class_name": "person", "confidence": 0.2611125111579895, "bbox_xyxy": {"x1": 0.0, "y1": 550.5250244140625, "x2": 63.00692367553711, "y2": 873.4429321289062}}, {"class_id": 11, "class_name": "stop sign", "confidence": 0.2550688683986664, "bbox_xyxy": {"x1": 0.058167457580566406, "y1": 254.45938110351562, "x2": 32.55739974975586, "y2": 324.8741760253906}}], "_saved_by": "objects_json_saver_node", "_saved_wall_time": "2026-08-22T04:25:15"}
    8  {"stamp": {"sec": 1787354715, "nanosec": 246605716}, "frame_id": "camera_color_optical_frame", "image_width": 810, "image_height": 1080, "detections": [{"class_id": 5, "class_name": "bus", "confidence": 0.8734486699104309, "bbox_xyxy": {"x1": 22.87126922607422, "y1": 231.27731323242188, "x2": 805.002685546875, "y2": 756.8404541015625}}, {"class_id": 0, "class_name": "person", "confidence": 0.865691065788269, "bbox_xyxy": {"x1": 48.550445556640625, "y1": 398.55230712890625, "x2": 245.34559631347656, "y2": 902.7026977539062}}, {"class_id": 0, "class_name": "person", "confidence": 0.8528355360031128, "bbox_xyxy": {"x1": 669.472900390625, "y1": 392.1859436035156, "x2": 809.7200317382812, "y2": 877.0354614257812}}, {"class_id": 0, "class_name": "person", "confidence": 0.8252246379852295, "bbox_xyxy": {"x1": 221.5172882080078, "y1": 405.79864501953125, "x2": 344.9706115722656, "y2": 857.53662109375}}, {"class_id": 0, "class_name": "person", "confidence": 0.2611125111579895, "bbox_xyxy": {"x1": 0.0, "y1": 550.5250244140625, "x2": 63.00692367553711, "y2": 873.4429321289062}}, {"class_id": 11, "class_name": "stop sign", "confidence": 0.2550688683986664, "bbox_xyxy": {"x1": 0.058167457580566406, "y1": 254.45938110351562, "x2": 32.55739974975586, "y2": 324.8741760253906}}], "_saved_by": "objects_json_saver_node", "_saved_wall_time": "2026-08-22T04:25:15"}
    9  {"stamp": {"sec": 1787354715, "nanosec": 348084315}, "frame_id": "camera_color_optical_frame", "image_width": 810, "image_height": 1080, "detections": [{"class_id": 5, "class_name": "bus", "confidence": 0.8734486699104309, "bbox_xyxy": {"x1": 22.87126922607422, "y1": 231.27731323242188, "x2": 805.002685546875, "y2": 756.8404541015625}}, {"class_id": 0, "class_name": "person", "confidence": 0.865691065788269, "bbox_xyxy": {"x1": 48.550445556640625, "y1": 398.55230712890625, "x2": 245.34559631347656, "y2": 902.7026977539062}}, {"class_id": 0, "class_name": "person", "confidence": 0.8528355360031128, "bbox_xyxy": {"x1": 669.472900390625, "y1": 392.1859436035156, "x2": 809.7200317382812, "y2": 877.0354614257812}}, {"class_id": 0, "class_name": "person", "confidence": 0.8252246379852295, "bbox_xyxy": {"x1": 221.5172882080078, "y1": 405.79864501953125, "x2": 344.9706115722656, "y2": 857.53662109375}}, {"class_id": 0, "class_name": "person", "confidence": 0.2611125111579895, "bbox_xyxy": {"x1": 0.0, "y1": 550.5250244140625, "x2": 63.00692367553711, "y2": 873.4429321289062}}, {"class_id": 11, "class_name": "stop sign", "confidence": 0.2550688683986664, "bbox_xyxy": {"x1": 0.058167457580566406, "y1": 254.45938110351562, "x2": 32.55739974975586, "y2": 324.8741760253906}}], "_saved_by": "objects_json_saver_node", "_saved_wall_time": "2026-08-22T04:25:15"}
   10  {"stamp": {"sec": 1787354715, "nanosec": 447172613}, "frame_id": "camera_color_optical_frame", "image_width": 810, "image_height": 1080, "detections": [{"class_id": 5, "class_name": "bus", "confidence": 0.8734486699104309, "bbox_xyxy": {"x1": 22.87126922607422, "y1": 231.27731323242188, "x2": 805.002685546875, "y2": 756.8404541015625}}, {"class_id": 0, "class_name": "person", "confidence": 0.865691065788269, "bbox_xyxy": {"x1": 48.550445556640625, "y1": 398.55230712890625, "x2": 245.34559631347656, "y2": 902.7026977539062}}, {"class_id": 0, "class_name": "person", "confidence": 0.8528355360031128, "bbox_xyxy": {"x1": 669.472900390625, "y1": 392.1859436035156, "x2": 809.7200317382812, "y2": 877.0354614257812}}, {"class_id": 0, "class_name": "person", "confidence": 0.8252246379852295, "bbox_xyxy": {"x1": 221.5172882080078, "y1": 405.79864501953125, "x2": 344.9706115722656, "y2": 857.53662109375}}, {"class_id": 0, "class_name": "person", "confidence": 0.2611125111579895, "bbox_xyxy": {"x1": 0.0, "y1": 550.5250244140625, "x2": 63.00692367553711, "y2": 873.4429321289062}}, {"class_id": 11, "class_name": "stop sign", "confidence": 0.2550688683986664, "bbox_xyxy": {"x1": 0.058167457580566406, "y1": 254.45938110351562, "x2": 32.55739974975586, "y2": 324.8741760253906}}], "_saved_by": "objects_json_saver_node", "_saved_wall_time": "2026-08-22T04:25:15"}
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | {"stamp": {"sec": 1787354714, "nanosec": 546885525}, "frame_id": "camera_color_optical_frame", "image_width": 810, "image_height": 1080, "detections": [{"class_id": 5, "class_name": "bus", "confidence": 0.8734486699104309, "bbox_xyxy": {"x1": 22.87126922607422, "y1": 231.27731323242188, "x2": 805.002685546875, "y2": 756.8404541015625}}, {"class_id": 0, "class_name": "person", "confidence": 0.865691065788269, "bbox_xyxy": {"x1": 48.550445556640625, "y1": 398.55230712890625, "x2": 245.34559631347656, "y2": 902.7026977539062}}, {"class_id": 0, "class_name": "person", "confidence": 0.8528355360031128, "bbox_xyxy": {"x1": 669.472900390625, "y1": 392.1859436035156, "x2": 809.7200317382812, "y2": 877.0354614257812}}, {"class_id": 0, "class_name": "person", "confidence": 0.8252246379852295, "bbox_xyxy": {"x1": 221.5172882080078, "y1": 405.79864501953125, "x2": 344.9706115722656, "y2": 857.53662109375}}, {"class_id": 0, "class_name": "person", "confidence": 0.2611125111579895, "bbox_xyxy": {"x1": 0.0, "y1": 550.5250244140625, "x2": 63.00692367553711, "y2": 873.4429321289062}}, {"class_id": 11, "class_name": "stop sign", "confidence": 0.2550688683986664, "bbox_xyxy": {"x1": 0.058167457580566406, "y1": 254.45938110351562, "x2": 32.55739974975586, "y2": 324.8741760253906}}], "_saved_by": "objects_json_saver_node", "_saved_wall_time": "2026-08-22T04:25:14"} | Statement / continuation | Contributes {"stamp": {"sec": 1787354714, "nanosec": 546885525}, "frame_id": "camera_color_optical_frame", "image_width": 810, "image_height": 1080, "detections"… to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2 | {"stamp": {"sec": 1787354714, "nanosec": 647516824}, "frame_id": "camera_color_optical_frame", "image_width": 810, "image_height": 1080, "detections": [{"class_id": 5, "class_name": "bus", "confidence": 0.8734486699104309, "bbox_xyxy": {"x1": 22.87126922607422, "y1": 231.27731323242188, "x2": 805.002685546875, "y2": 756.8404541015625}}, {"class_id": 0, "class_name": "person", "confidence": 0.865691065788269, "bbox_xyxy": {"x1": 48.550445556640625, "y1": 398.55230712890625, "x2": 245.34559631347656, "y2": 902.7026977539062}}, {"class_id": 0, "class_name": "person", "confidence": 0.8528355360031128, "bbox_xyxy": {"x1": 669.472900390625, "y1": 392.1859436035156, "x2": 809.7200317382812, "y2": 877.0354614257812}}, {"class_id": 0, "class_name": "person", "confidence": 0.8252246379852295, "bbox_xyxy": {"x1": 221.5172882080078, "y1": 405.79864501953125, "x2": 344.9706115722656, "y2": 857.53662109375}}, {"class_id": 0, "class_name": "person", "confidence": 0.2611125111579895, "bbox_xyxy": {"x1": 0.0, "y1": 550.5250244140625, "x2": 63.00692367553711, "y2": 873.4429321289062}}, {"class_id": 11, "class_name": "stop sign", "confidence": 0.2550688683986664, "bbox_xyxy": {"x1": 0.058167457580566406, "y1": 254.45938110351562, "x2": 32.55739974975586, "y2": 324.8741760253906}}], "_saved_by": "objects_json_saver_node", "_saved_wall_time": "2026-08-22T04:25:14"} | Statement / continuation | Contributes {"stamp": {"sec": 1787354714, "nanosec": 647516824}, "frame_id": "camera_color_optical_frame", "image_width": 810, "image_height": 1080, "detections"… to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 3 | {"stamp": {"sec": 1787354714, "nanosec": 746641522}, "frame_id": "camera_color_optical_frame", "image_width": 810, "image_height": 1080, "detections": [{"class_id": 5, "class_name": "bus", "confidence": 0.8734486699104309, "bbox_xyxy": {"x1": 22.87126922607422, "y1": 231.27731323242188, "x2": 805.002685546875, "y2": 756.8404541015625}}, {"class_id": 0, "class_name": "person", "confidence": 0.865691065788269, "bbox_xyxy": {"x1": 48.550445556640625, "y1": 398.55230712890625, "x2": 245.34559631347656, "y2": 902.7026977539062}}, {"class_id": 0, "class_name": "person", "confidence": 0.8528355360031128, "bbox_xyxy": {"x1": 669.472900390625, "y1": 392.1859436035156, "x2": 809.7200317382812, "y2": 877.0354614257812}}, {"class_id": 0, "class_name": "person", "confidence": 0.8252246379852295, "bbox_xyxy": {"x1": 221.5172882080078, "y1": 405.79864501953125, "x2": 344.9706115722656, "y2": 857.53662109375}}, {"class_id": 0, "class_name": "person", "confidence": 0.2611125111579895, "bbox_xyxy": {"x1": 0.0, "y1": 550.5250244140625, "x2": 63.00692367553711, "y2": 873.4429321289062}}, {"class_id": 11, "class_name": "stop sign", "confidence": 0.2550688683986664, "bbox_xyxy": {"x1": 0.058167457580566406, "y1": 254.45938110351562, "x2": 32.55739974975586, "y2": 324.8741760253906}}], "_saved_by": "objects_json_saver_node", "_saved_wall_time": "2026-08-22T04:25:14"} | Statement / continuation | Contributes {"stamp": {"sec": 1787354714, "nanosec": 746641522}, "frame_id": "camera_color_optical_frame", "image_width": 810, "image_height": 1080, "detections"… to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | {"stamp": {"sec": 1787354714, "nanosec": 847962121}, "frame_id": "camera_color_optical_frame", "image_width": 810, "image_height": 1080, "detections": [{"class_id": 5, "class_name": "bus", "confidence": 0.8734486699104309, "bbox_xyxy": {"x1": 22.87126922607422, "y1": 231.27731323242188, "x2": 805.002685546875, "y2": 756.8404541015625}}, {"class_id": 0, "class_name": "person", "confidence": 0.865691065788269, "bbox_xyxy": {"x1": 48.550445556640625, "y1": 398.55230712890625, "x2": 245.34559631347656, "y2": 902.7026977539062}}, {"class_id": 0, "class_name": "person", "confidence": 0.8528355360031128, "bbox_xyxy": {"x1": 669.472900390625, "y1": 392.1859436035156, "x2": 809.7200317382812, "y2": 877.0354614257812}}, {"class_id": 0, "class_name": "person", "confidence": 0.8252246379852295, "bbox_xyxy": {"x1": 221.5172882080078, "y1": 405.79864501953125, "x2": 344.9706115722656, "y2": 857.53662109375}}, {"class_id": 0, "class_name": "person", "confidence": 0.2611125111579895, "bbox_xyxy": {"x1": 0.0, "y1": 550.5250244140625, "x2": 63.00692367553711, "y2": 873.4429321289062}}, {"class_id": 11, "class_name": "stop sign", "confidence": 0.2550688683986664, "bbox_xyxy": {"x1": 0.058167457580566406, "y1": 254.45938110351562, "x2": 32.55739974975586, "y2": 324.8741760253906}}], "_saved_by": "objects_json_saver_node", "_saved_wall_time": "2026-08-22T04:25:14"} | Statement / continuation | Contributes {"stamp": {"sec": 1787354714, "nanosec": 847962121}, "frame_id": "camera_color_optical_frame", "image_width": 810, "image_height": 1080, "detections"… to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 | {"stamp": {"sec": 1787354714, "nanosec": 947673820}, "frame_id": "camera_color_optical_frame", "image_width": 810, "image_height": 1080, "detections": [{"class_id": 5, "class_name": "bus", "confidence": 0.8734486699104309, "bbox_xyxy": {"x1": 22.87126922607422, "y1": 231.27731323242188, "x2": 805.002685546875, "y2": 756.8404541015625}}, {"class_id": 0, "class_name": "person", "confidence": 0.865691065788269, "bbox_xyxy": {"x1": 48.550445556640625, "y1": 398.55230712890625, "x2": 245.34559631347656, "y2": 902.7026977539062}}, {"class_id": 0, "class_name": "person", "confidence": 0.8528355360031128, "bbox_xyxy": {"x1": 669.472900390625, "y1": 392.1859436035156, "x2": 809.7200317382812, "y2": 877.0354614257812}}, {"class_id": 0, "class_name": "person", "confidence": 0.8252246379852295, "bbox_xyxy": {"x1": 221.5172882080078, "y1": 405.79864501953125, "x2": 344.9706115722656, "y2": 857.53662109375}}, {"class_id": 0, "class_name": "person", "confidence": 0.2611125111579895, "bbox_xyxy": {"x1": 0.0, "y1": 550.5250244140625, "x2": 63.00692367553711, "y2": 873.4429321289062}}, {"class_id": 11, "class_name": "stop sign", "confidence": 0.2550688683986664, "bbox_xyxy": {"x1": 0.058167457580566406, "y1": 254.45938110351562, "x2": 32.55739974975586, "y2": 324.8741760253906}}], "_saved_by": "objects_json_saver_node", "_saved_wall_time": "2026-08-22T04:25:15"} | Statement / continuation | Contributes {"stamp": {"sec": 1787354714, "nanosec": 947673820}, "frame_id": "camera_color_optical_frame", "image_width": 810, "image_height": 1080, "detections"… to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | {"stamp": {"sec": 1787354715, "nanosec": 46604518}, "frame_id": "camera_color_optical_frame", "image_width": 810, "image_height": 1080, "detections": [{"class_id": 5, "class_name": "bus", "confidence": 0.8734486699104309, "bbox_xyxy": {"x1": 22.87126922607422, "y1": 231.27731323242188, "x2": 805.002685546875, "y2": 756.8404541015625}}, {"class_id": 0, "class_name": "person", "confidence": 0.865691065788269, "bbox_xyxy": {"x1": 48.550445556640625, "y1": 398.55230712890625, "x2": 245.34559631347656, "y2": 902.7026977539062}}, {"class_id": 0, "class_name": "person", "confidence": 0.8528355360031128, "bbox_xyxy": {"x1": 669.472900390625, "y1": 392.1859436035156, "x2": 809.7200317382812, "y2": 877.0354614257812}}, {"class_id": 0, "class_name": "person", "confidence": 0.8252246379852295, "bbox_xyxy": {"x1": 221.5172882080078, "y1": 405.79864501953125, "x2": 344.9706115722656, "y2": 857.53662109375}}, {"class_id": 0, "class_name": "person", "confidence": 0.2611125111579895, "bbox_xyxy": {"x1": 0.0, "y1": 550.5250244140625, "x2": 63.00692367553711, "y2": 873.4429321289062}}, {"class_id": 11, "class_name": "stop sign", "confidence": 0.2550688683986664, "bbox_xyxy": {"x1": 0.058167457580566406, "y1": 254.45938110351562, "x2": 32.55739974975586, "y2": 324.8741760253906}}], "_saved_by": "objects_json_saver_node", "_saved_wall_time": "2026-08-22T04:25:15"} | Statement / continuation | Contributes {"stamp": {"sec": 1787354715, "nanosec": 46604518}, "frame_id": "camera_color_optical_frame", "image_width": 810, "image_height": 1080, "detections":… to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | {"stamp": {"sec": 1787354715, "nanosec": 147051617}, "frame_id": "camera_color_optical_frame", "image_width": 810, "image_height": 1080, "detections": [{"class_id": 5, "class_name": "bus", "confidence": 0.8734486699104309, "bbox_xyxy": {"x1": 22.87126922607422, "y1": 231.27731323242188, "x2": 805.002685546875, "y2": 756.8404541015625}}, {"class_id": 0, "class_name": "person", "confidence": 0.865691065788269, "bbox_xyxy": {"x1": 48.550445556640625, "y1": 398.55230712890625, "x2": 245.34559631347656, "y2": 902.7026977539062}}, {"class_id": 0, "class_name": "person", "confidence": 0.8528355360031128, "bbox_xyxy": {"x1": 669.472900390625, "y1": 392.1859436035156, "x2": 809.7200317382812, "y2": 877.0354614257812}}, {"class_id": 0, "class_name": "person", "confidence": 0.8252246379852295, "bbox_xyxy": {"x1": 221.5172882080078, "y1": 405.79864501953125, "x2": 344.9706115722656, "y2": 857.53662109375}}, {"class_id": 0, "class_name": "person", "confidence": 0.2611125111579895, "bbox_xyxy": {"x1": 0.0, "y1": 550.5250244140625, "x2": 63.00692367553711, "y2": 873.4429321289062}}, {"class_id": 11, "class_name": "stop sign", "confidence": 0.2550688683986664, "bbox_xyxy": {"x1": 0.058167457580566406, "y1": 254.45938110351562, "x2": 32.55739974975586, "y2": 324.8741760253906}}], "_saved_by": "objects_json_saver_node", "_saved_wall_time": "2026-08-22T04:25:15"} | Statement / continuation | Contributes {"stamp": {"sec": 1787354715, "nanosec": 147051617}, "frame_id": "camera_color_optical_frame", "image_width": 810, "image_height": 1080, "detections"… to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | {"stamp": {"sec": 1787354715, "nanosec": 246605716}, "frame_id": "camera_color_optical_frame", "image_width": 810, "image_height": 1080, "detections": [{"class_id": 5, "class_name": "bus", "confidence": 0.8734486699104309, "bbox_xyxy": {"x1": 22.87126922607422, "y1": 231.27731323242188, "x2": 805.002685546875, "y2": 756.8404541015625}}, {"class_id": 0, "class_name": "person", "confidence": 0.865691065788269, "bbox_xyxy": {"x1": 48.550445556640625, "y1": 398.55230712890625, "x2": 245.34559631347656, "y2": 902.7026977539062}}, {"class_id": 0, "class_name": "person", "confidence": 0.8528355360031128, "bbox_xyxy": {"x1": 669.472900390625, "y1": 392.1859436035156, "x2": 809.7200317382812, "y2": 877.0354614257812}}, {"class_id": 0, "class_name": "person", "confidence": 0.8252246379852295, "bbox_xyxy": {"x1": 221.5172882080078, "y1": 405.79864501953125, "x2": 344.9706115722656, "y2": 857.53662109375}}, {"class_id": 0, "class_name": "person", "confidence": 0.2611125111579895, "bbox_xyxy": {"x1": 0.0, "y1": 550.5250244140625, "x2": 63.00692367553711, "y2": 873.4429321289062}}, {"class_id": 11, "class_name": "stop sign", "confidence": 0.2550688683986664, "bbox_xyxy": {"x1": 0.058167457580566406, "y1": 254.45938110351562, "x2": 32.55739974975586, "y2": 324.8741760253906}}], "_saved_by": "objects_json_saver_node", "_saved_wall_time": "2026-08-22T04:25:15"} | Statement / continuation | Contributes {"stamp": {"sec": 1787354715, "nanosec": 246605716}, "frame_id": "camera_color_optical_frame", "image_width": 810, "image_height": 1080, "detections"… to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | {"stamp": {"sec": 1787354715, "nanosec": 348084315}, "frame_id": "camera_color_optical_frame", "image_width": 810, "image_height": 1080, "detections": [{"class_id": 5, "class_name": "bus", "confidence": 0.8734486699104309, "bbox_xyxy": {"x1": 22.87126922607422, "y1": 231.27731323242188, "x2": 805.002685546875, "y2": 756.8404541015625}}, {"class_id": 0, "class_name": "person", "confidence": 0.865691065788269, "bbox_xyxy": {"x1": 48.550445556640625, "y1": 398.55230712890625, "x2": 245.34559631347656, "y2": 902.7026977539062}}, {"class_id": 0, "class_name": "person", "confidence": 0.8528355360031128, "bbox_xyxy": {"x1": 669.472900390625, "y1": 392.1859436035156, "x2": 809.7200317382812, "y2": 877.0354614257812}}, {"class_id": 0, "class_name": "person", "confidence": 0.8252246379852295, "bbox_xyxy": {"x1": 221.5172882080078, "y1": 405.79864501953125, "x2": 344.9706115722656, "y2": 857.53662109375}}, {"class_id": 0, "class_name": "person", "confidence": 0.2611125111579895, "bbox_xyxy": {"x1": 0.0, "y1": 550.5250244140625, "x2": 63.00692367553711, "y2": 873.4429321289062}}, {"class_id": 11, "class_name": "stop sign", "confidence": 0.2550688683986664, "bbox_xyxy": {"x1": 0.058167457580566406, "y1": 254.45938110351562, "x2": 32.55739974975586, "y2": 324.8741760253906}}], "_saved_by": "objects_json_saver_node", "_saved_wall_time": "2026-08-22T04:25:15"} | Statement / continuation | Contributes {"stamp": {"sec": 1787354715, "nanosec": 348084315}, "frame_id": "camera_color_optical_frame", "image_width": 810, "image_height": 1080, "detections"… to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | {"stamp": {"sec": 1787354715, "nanosec": 447172613}, "frame_id": "camera_color_optical_frame", "image_width": 810, "image_height": 1080, "detections": [{"class_id": 5, "class_name": "bus", "confidence": 0.8734486699104309, "bbox_xyxy": {"x1": 22.87126922607422, "y1": 231.27731323242188, "x2": 805.002685546875, "y2": 756.8404541015625}}, {"class_id": 0, "class_name": "person", "confidence": 0.865691065788269, "bbox_xyxy": {"x1": 48.550445556640625, "y1": 398.55230712890625, "x2": 245.34559631347656, "y2": 902.7026977539062}}, {"class_id": 0, "class_name": "person", "confidence": 0.8528355360031128, "bbox_xyxy": {"x1": 669.472900390625, "y1": 392.1859436035156, "x2": 809.7200317382812, "y2": 877.0354614257812}}, {"class_id": 0, "class_name": "person", "confidence": 0.8252246379852295, "bbox_xyxy": {"x1": 221.5172882080078, "y1": 405.79864501953125, "x2": 344.9706115722656, "y2": 857.53662109375}}, {"class_id": 0, "class_name": "person", "confidence": 0.2611125111579895, "bbox_xyxy": {"x1": 0.0, "y1": 550.5250244140625, "x2": 63.00692367553711, "y2": 873.4429321289062}}, {"class_id": 11, "class_name": "stop sign", "confidence": 0.2550688683986664, "bbox_xyxy": {"x1": 0.058167457580566406, "y1": 254.45938110351562, "x2": 32.55739974975586, "y2": 324.8741760253906}}], "_saved_by": "objects_json_saver_node", "_saved_wall_time": "2026-08-22T04:25:15"} | Statement / continuation | Contributes {"stamp": {"sec": 1787354715, "nanosec": 447172613}, "frame_id": "camera_color_optical_frame", "image_width": 810, "image_height": 1080, "detections"… to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

