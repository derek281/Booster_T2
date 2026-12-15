# Source atlas · Part 85

[Complete project analysis](../../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md) · [Section 10 index](../10_source_atlas.md) · [Previous part](part_084.md) · [Next part](part_086.md)

<a id="f-81cd90b350cb04"></a>

#### 10.1165 Booster_T2/tests/validation/yolo/verify_production_yolo.py

- Package and format — · python · test/development. 1008 lines.
- Role Verify independent and combined perception production nodes..
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by No incoming static filename match.
- Definitions normalize L51, stamp_key L56, metric L64, ProductionValidator L77, group_exists L613, stop_launch L628, run_test L689, main L892, __init__ L79, fail L171, image_callback L183, yolo_callback L226, ocr_callback L316, required_topics L411, ready L428, begin_measurement L435, report L455.

**Original source with line numbers**

```python
    1  """Verify independent and combined perception production nodes."""
    2  
    3  import json
    4  import math
    5  import os
    6  import signal
    7  import socket
    8  import statistics
    9  import subprocess
   10  import time
   11  
   12  from collections import Counter, defaultdict
   13  from datetime import datetime
   14  from pathlib import Path
   15  
   16  import cv2
   17  import numpy as np
   18  import rclpy
   19  
   20  from cv_bridge import CvBridge
   21  from rclpy.node import Node
   22  from rclpy.qos import (
   23      QoSProfile,
   24      HistoryPolicy,
   25      ReliabilityPolicy,
   26      DurabilityPolicy,
   27  )
   28  from sensor_msgs.msg import Image
   29  from std_msgs.msg import String
   30  
   31  
   32  ROOT = Path(__file__).resolve().parents[3]
   33  
   34  RUN_ID = datetime.now().strftime(
   35      "%Y%m%d_%H%M%S_%f"
   36  )
   37  
   38  OUTPUT = (
   39      Path.home()
   40      / "booster_t2_validation/yolo/production_results"
   41      / RUN_ID
   42  )
   43  
   44  EXPECTED_TEXT = {
   45      "小心地滑",
   46      "CAUTION",
   47      "WET FLOOR",
   48  }
   49  
   50  
   51  def normalize(text):
   52  
   53      return " ".join(text.upper().split())
   54  
   55  
   56  def stamp_key(stamp):
   57  
   58      return (
   59          stamp.sec,
   60          stamp.nanosec,
   61      )
   62  
   63  
   64  def metric(values):
   65  
   66      if not values:
   67          return None
   68  
   69      return {
   70          "average": statistics.mean(values),
   71          "median": statistics.median(values),
   72          "p95": float(np.percentile(values, 95)),
   73          "maximum": max(values),
   74      }
   75  
   76  
   77  class ProductionValidator(Node):
   78  
   79      def __init__(self, combined):
   80  
   81          super().__init__(
   82              "perception_production_validator"
   83          )
   84  
   85          self.combined = combined
   86  
   87          self.bridge = CvBridge()
   88  
   89          self.counts = Counter()
   90  
   91          self.classes = Counter()
   92  
   93          self.texts = set()
   94  
   95          self.errors = []
   96  
   97          self.timings = defaultdict(list)
   98  
   99          self.stamps = defaultdict(set)
  100  
  101          self.samples = {}
  102  
  103          self.yolo_records = []
  104  
  105          self.ocr_records = []
  106  
  107          self.measuring = False
  108  
  109          self.subscriptions_list = []
  110  
  111          qos = QoSProfile(
  112              history=HistoryPolicy.KEEP_LAST,
  113              depth=1,
  114              reliability=ReliabilityPolicy.BEST_EFFORT,
  115              durability=DurabilityPolicy.VOLATILE,
  116          )
  117  
  118          self.subscriptions_list.append(
  119              self.create_subscription(
  120                  Image,
  121                  "/camera/image_raw",
  122                  lambda msg: self.image_callback(
  123                      msg, "camera"
  124                  ),
  125                  qos,
  126              )
  127          )
  128  
  129          self.subscriptions_list.append(
  130              self.create_subscription(
  131                  String,
  132                  "/yolo/results",
  133                  self.yolo_callback,
  134                  10,
  135              )
  136          )
  137  
  138          self.subscriptions_list.append(
  139              self.create_subscription(
  140                  Image,
  141                  "/yolo/image",
  142                  lambda msg: self.image_callback(
  143                      msg, "yolo_image"
  144                  ),
  145                  qos,
  146              )
  147          )
  148  
  149          if combined:
  150  
  151              self.subscriptions_list.append(
  152                  self.create_subscription(
  153                      String,
  154                      "/ocr/results",
  155                      self.ocr_callback,
  156                      10,
  157                  )
  158              )
  159  
  160              self.subscriptions_list.append(
  161                  self.create_subscription(
  162                      Image,
  163                      "/ocr/image",
  164                      lambda msg: self.image_callback(
  165                          msg, "ocr_image"
  166                      ),
  167                      qos,
  168                  )
  169              )
  170  
  171      def fail(self, source, error):
  172  
  173          message = f"{source}: {error!r}"
  174  
  175          self.errors.append(message)
  176  
  177          print(
  178              "[FAIL]",
  179              message,
  180              flush=True,
  181          )
  182  
  183      def image_callback(self, message, name):
  184  
  185          try:
  186  
  187              assert message.width == 640
  188              assert message.height == 480
  189              assert message.encoding == "bgr8"
  190  
  191              key = stamp_key(
  192                  message.header.stamp
  193              )
  194  
  195              assert message.header.frame_id
  196  
  197              self.counts[name] += 1
  198  
  199              if not self.measuring:
  200                  return
  201  
  202              self.stamps[name].add(key)
  203  
  204              if (
  205                  name not in self.samples
  206                  or self.counts[name] % 20 == 0
  207              ):
  208  
  209                  image = self.bridge.imgmsg_to_cv2(
  210                      message,
  211                      desired_encoding="bgr8",
  212                  )
  213  
  214                  assert image.shape == (
  215                      480, 640, 3
  216                  )
  217  
  218                  assert image.dtype == np.uint8
  219  
  220                  self.samples[name] = image.copy()
  221  
  222          except Exception as error:
  223  
  224              self.fail(name, error)
  225  
  226      def yolo_callback(self, message):
  227  
  228          try:
  229  
  230              data = json.loads(message.data)
  231  
  232              assert data["model"] == "yolov8n.pt"
  233  
  234              assert data["device"] == "cuda:0"
  235  
  236              assert data["width"] == 640
  237              assert data["height"] == 480
  238  
  239              assert data["bbox_format"] == "xyxy"
  240  
  241              assert (
  242                  data["bbox_coordinate_space"]
  243                  == "input_image"
  244              )
  245  
  246              assert data["frame_id"]
  247  
  248              detections = data["detections"]
  249  
  250              assert (
  251                  data["detection_count"]
  252                  == len(detections)
  253              )
  254  
  255              names = []
  256  
  257              for item in detections:
  258  
  259                  assert 0 <= item["class_id"] < 80
  260  
  261                  assert item["class_name"]
  262  
  263                  assert (
  264                      0.25
  265                      <= item["confidence"]
  266                      <= 1.0
  267                  )
  268  
  269                  x1, y1, x2, y2 = (
  270                      item["bbox_xyxy"]
  271                  )
  272  
  273                  assert 0 <= x1 < x2 <= 640
  274                  assert 0 <= y1 < y2 <= 480
  275  
  276                  names.append(
  277                      item["class_name"]
  278                  )
  279  
  280              self.counts["yolo_results"] += 1
  281  
  282              if not self.measuring:
  283                  return
  284  
  285              key = (
  286                  data["stamp"]["sec"],
  287                  data["stamp"]["nanosec"],
  288              )
  289  
  290              self.stamps["yolo_results"].add(key)
  291  
  292              self.classes.update(names)
  293  
  294              for field in (
  295                  "frame_age_seconds",
  296                  "inference_seconds",
  297                  "processing_seconds",
  298                  "result_latency_seconds",
  299              ):
  300  
  301                  value = data[field]
  302  
  303                  assert math.isfinite(value)
  304                  assert value >= 0
  305  
  306                  self.timings[
  307                      "yolo_" + field
  308                  ].append(value * 1000)
  309  
  310              self.yolo_records.append(data)
  311  
  312          except Exception as error:
  313  
  314              self.fail("yolo_results", error)
  315  
  316      def ocr_callback(self, message):
  317  
  318          try:
  319  
  320              data = json.loads(message.data)
  321  
  322              assert data["camera_width"] == 640
  323              assert data["camera_height"] == 480
  324  
  325              assert data["ocr_width"] == 480
  326              assert data["ocr_height"] == 360
  327  
  328              assert (
  329                  data["polygon_coordinate_space"]
  330                  == "ocr_image"
  331              )
  332  
  333              detections = data["detections"]
  334  
  335              assert (
  336                  data["text_count"]
  337                  == len(detections)
  338              )
  339  
  340              recognized = set()
  341  
  342              for item in detections:
  343  
  344                  assert (
  345                      0.70
  346                      <= item["confidence"]
  347                      <= 1.0
  348                  )
  349  
  350                  polygon = np.asarray(
  351                      item["polygon"],
  352                      dtype=float,
  353                  )
  354  
  355                  assert polygon.ndim == 2
  356                  assert polygon.shape[1] == 2
  357                  assert len(polygon) >= 3
  358  
  359                  assert np.isfinite(polygon).all()
  360  
  361                  assert (
  362                      (polygon[:, 0] >= 0)
  363                      & (polygon[:, 0] <= 480)
  364                  ).all()
  365  
  366                  assert (
  367                      (polygon[:, 1] >= 0)
  368                      & (polygon[:, 1] <= 360)
  369                  ).all()
  370  
  371                  recognized.add(
  372                      normalize(item["text"])
  373                  )
  374  
  375              self.counts["ocr_results"] += 1
  376  
  377              if not self.measuring:
  378                  return
  379  
  380              self.texts.update(recognized)
  381  
  382              key = (
  383                  data["stamp"]["sec"],
  384                  data["stamp"]["nanosec"],
  385              )
  386  
  387              self.stamps["ocr_results"].add(key)
  388  
  389              for field in (
  390                  "frame_age_seconds",
  391                  "inference_seconds",
  392                  "processing_seconds",
  393                  "result_latency_seconds",
  394              ):
  395  
  396                  value = data[field]
  397  
  398                  assert math.isfinite(value)
  399                  assert value >= 0
  400  
  401                  self.timings[
  402                      "ocr_" + field
  403                  ].append(value * 1000)
  404  
  405              self.ocr_records.append(data)
  406  
  407          except Exception as error:
  408  
  409              self.fail("ocr_results", error)
  410  
  411      def required_topics(self):
  412  
  413          names = [
  414              "camera",
  415              "yolo_results",
  416              "yolo_image",
  417          ]
  418  
  419          if self.combined:
  420  
  421              names.extend([
  422                  "ocr_results",
  423                  "ocr_image",
  424              ])
  425  
  426          return names
  427  
  428      def ready(self):
  429  
  430          return all(
  431              self.counts[name] > 0
  432              for name in self.required_topics()
  433          )
  434  
  435      def begin_measurement(self):
  436  
  437          self.counts.clear()
  438  
  439          self.classes.clear()
  440  
  441          self.texts.clear()
  442  
  443          self.timings.clear()
  444  
  445          self.stamps.clear()
  446  
  447          self.samples.clear()
  448  
  449          self.yolo_records.clear()
  450  
  451          self.ocr_records.clear()
  452  
  453          self.measuring = True
  454  
  455      def report(self, duration, directory):
  456  
  457          checks = {}
  458  
  459          rates = {
  460              name: self.counts[name] / duration
  461              for name in self.required_topics()
  462          }
  463  
  464          checks["no_validation_errors"] = (
  465              len(self.errors) == 0
  466          )
  467  
  468          checks["camera_rate"] = (
  469              rates["camera"] >= 5.0
  470          )
  471  
  472          checks["yolo_result_rate"] = (
  473              rates["yolo_results"] >= 2.5
  474          )
  475  
  476          checks["yolo_image_rate"] = (
  477              rates["yolo_image"] >= 2.0
  478          )
  479  
  480          checks["bus_detected"] = (
  481              self.classes["bus"] > 0
  482          )
  483  
  484          checks["person_detected"] = (
  485              self.classes["person"] > 0
  486          )
  487  
  488          checks["unique_yolo_result_stamps"] = (
  489              len(self.stamps["yolo_results"])
  490              == self.counts["yolo_results"]
  491          )
  492  
  493          yolo_matches = (
  494              self.stamps["yolo_results"]
  495              & self.stamps["yolo_image"]
  496          )
  497  
  498          checks["yolo_timestamp_matches"] = (
  499              len(yolo_matches) >= 10
  500          )
  501  
  502          checks["yolo_camera_timestamp_matches"] = (
  503              len(
  504                  self.stamps["yolo_results"]
  505                  & self.stamps["camera"]
  506              ) >= 10
  507          )
  508  
  509          if self.combined:
  510  
  511              checks["ocr_result_rate"] = (
  512                  rates["ocr_results"] >= 0.2
  513              )
  514  
  515              checks["ocr_image_rate"] = (
  516                  rates["ocr_image"] >= 0.2
  517              )
  518  
  519              checks["expected_ocr_text"] = (
  520                  EXPECTED_TEXT <= self.texts
  521              )
  522  
  523              checks["unique_ocr_result_stamps"] = (
  524                  len(self.stamps["ocr_results"])
  525                  == self.counts["ocr_results"]
  526              )
  527  
  528              checks["ocr_timestamp_matches"] = (
  529                  len(
  530                      self.stamps["ocr_results"]
  531                      & self.stamps["ocr_image"]
  532                  ) >= 3
  533              )
  534  
  535          for name in self.required_topics():
  536  
  537              print(
  538                  f"{name}: "
  539                  f"{self.counts[name]} messages | "
  540                  f"{rates[name]:.2f} Hz"
  541              )
  542  
  543          for name, passed in checks.items():
  544  
  545              print(
  546                  f"[{'PASS' if passed else 'FAIL'}] "
  547                  f"{name}"
  548              )
  549  
  550          timing_summary = {
  551              name: metric(values)
  552              for name, values in self.timings.items()
  553          }
  554  
  555          for name, values in timing_summary.items():
  556  
  557              print(
  558                  f"{name}: "
  559                  f"avg={values['average']:.2f} ms | "
  560                  f"p95={values['p95']:.2f} ms | "
  561                  f"max={values['maximum']:.2f} ms"
  562              )
  563  
  564          for name, image in self.samples.items():
  565  
  566              assert cv2.imwrite(
  567                  str(directory / f"{name}.png"),
  568                  image,
  569              )
  570  
  571          success = all(checks.values())
  572  
  573          summary = {
  574              "status": "PASS" if success else "FAIL",
  575              "combined": self.combined,
  576              "duration_seconds": duration,
  577              "counts": dict(self.counts),
  578              "rates_hz": rates,
  579              "checks": checks,
  580              "timings_ms": timing_summary,
  581              "class_observations": dict(self.classes),
  582              "recognized_text": sorted(self.texts),
  583              "errors": self.errors,
  584          }
  585  
  586          for filename, data in (
  587              ("summary.json", summary),
  588              ("yolo_results.json", self.yolo_records),
  589              ("ocr_results.json", self.ocr_records),
  590          ):
  591  
  592              (directory / filename).write_text(
  593                  json.dumps(
  594                      data,
  595                      indent=2,
  596                      ensure_ascii=False,
  597                      allow_nan=False,
  598                  ) + "\n",
  599                  encoding="utf-8",
  600              )
  601  
  602          print("YOLO classes:", dict(self.classes))
  603  
  604          if self.combined:
  605  
  606              print("OCR text:", sorted(self.texts))
  607  
  608          print("Reports:", directory)
  609  
  610          return summary
  611  
  612  
  613  def group_exists(process):
  614  
  615      process.poll()
  616  
  617      try:
  618  
  619          os.killpg(process.pid, 0)
  620  
  621          return True
  622  
  623      except ProcessLookupError:
  624  
  625          return False
  626  
  627  
  628  def stop_launch(process):
  629  
  630      escalated = False
  631  
  632      for sig, seconds in (
  633          (signal.SIGINT, 30),
  634          (signal.SIGTERM, 5),
  635          (signal.SIGKILL, 5),
  636      ):
  637  
  638          if not group_exists(process):
  639              break
  640  
  641          if sig != signal.SIGINT:
  642  
  643              escalated = True
  644  
  645          print(
  646              f"Stopping launch: {sig.name}",
  647              flush=True,
  648          )
  649  
  650          try:
  651  
  652              os.killpg(process.pid, sig)
  653  
  654          except ProcessLookupError:
  655  
  656              break
  657  
  658          deadline = time.monotonic() + seconds
  659  
  660          while time.monotonic() < deadline:
  661  
  662              if not group_exists(process):
  663                  break
  664  
  665              time.sleep(0.2)
  666  
  667      process.wait(timeout=5)
  668  
  669      success = (
  670          not group_exists(process)
  671          and process.returncode == 0
  672          and not escalated
  673      )
  674  
  675      print(
  676          "Launch exit code:",
  677          process.returncode,
  678      )
  679  
  680      print(
  681          "[PASS] Clean launch shutdown"
  682          if success
  683          else "[FAIL] Launch shutdown"
  684      )
  685  
  686      return success
  687  
  688  
  689  def run_test(name, combined, duration):
  690  
  691      directory = OUTPUT / name
  692  
  693      directory.mkdir(
  694          parents=True,
  695          exist_ok=False,
  696      )
  697  
  698      if combined:
  699  
  700          launch_file = (
  701              "combined_perception.launch.py"
  702          )
  703  
  704          camera_source = (
  705              Path.home()
  706              / "booster_t2_validation/yolo/combined_fixtures"
  707          )
  708  
  709          camera_mode = "sequence"
  710  
  711      else:
  712  
  713          launch_file = (
  714              "yolo_perception.launch.py"
  715          )
  716  
  717          camera_source = (
  718              ROOT
  719              / "ros2_ws/src/booster_t2_perception/offline_pkg/06_TEST_IMAGES/yolo"
  720              / "yolo_02_bus.jpg"
  721          )
  722  
  723          camera_mode = "image"
  724  
  725      command = [
  726          "ros2",
  727          "launch",
  728          "booster_t2_perception",
  729          launch_file,
  730          f"camera_mode:={camera_mode}",
  731          f"camera_source:={camera_source}",
  732          "device:=cuda:0",
  733          f"model_path:={ROOT / 'ros2_ws/src/booster_t2_perception/offline_pkg/05_MODELS/yolov8n.pt'}",
  734      ]
  735  
  736      log_path = directory / "launch.log"
  737  
  738      process = None
  739  
  740      node = None
  741  
  742      summary = {"status": "FAIL"}
  743  
  744      shutdown_ok = False
  745  
  746      print("\n========================================")
  747      print("TEST:", name)
  748      print("========================================")
  749  
  750      with log_path.open("w") as log:
  751  
  752          try:
  753  
  754              process = subprocess.Popen(
  755                  command,
  756                  cwd=ROOT,
  757                  stdout=log,
  758                  stderr=subprocess.STDOUT,
  759                  start_new_session=True,
  760              )
  761  
  762              node = ProductionValidator(combined)
  763  
  764              print("Waiting for production topics")
  765  
  766              deadline = time.monotonic() + 90.0
  767  
  768              while not node.ready():
  769  
  770                  if process.poll() is not None:
  771  
  772                      raise RuntimeError(
  773                          "Launch exited during startup"
  774                      )
  775  
  776                  if time.monotonic() >= deadline:
  777  
  778                      raise TimeoutError(
  779                          "Production startup timed out"
  780                      )
  781  
  782                  rclpy.spin_once(
  783                      node,
  784                      timeout_sec=0.1,
  785                  )
  786  
  787              print("[PASS] All required topics ready")
  788  
  789              node.begin_measurement()
  790  
  791              start = time.monotonic()
  792  
  793              last_print = start
  794  
  795              while (
  796                  time.monotonic() - start
  797                  < duration
  798              ):
  799  
  800                  if process.poll() is not None:
  801  
  802                      raise RuntimeError(
  803                          "Launch exited during measurement"
  804                      )
  805  
  806                  rclpy.spin_once(
  807                      node,
  808                      timeout_sec=0.1,
  809                  )
  810  
  811                  now = time.monotonic()
  812  
  813                  if now - last_print >= 5.0:
  814  
  815                      print(
  816                          f"Elapsed: {now-start:.1f}s | "
  817                          f"Counts: {dict(node.counts)}",
  818                          flush=True,
  819                      )
  820  
  821                      last_print = now
  822  
  823              elapsed = time.monotonic() - start
  824  
  825              node.measuring = False
  826  
  827              summary = node.report(
  828                  elapsed,
  829                  directory,
  830              )
  831  
  832          except Exception as error:
  833  
  834              print(f"[FAIL] {error!r}")
  835  
  836              summary["error"] = repr(error)
  837  
  838          finally:
  839  
  840              try:
  841  
  842                  if node is not None:
  843  
  844                      node.destroy_node()
  845  
  846              finally:
  847  
  848                  if process is not None:
  849  
  850                      shutdown_ok = stop_launch(
  851                          process
  852                      )
  853  
  854      log_text = log_path.read_text(
  855          encoding="utf-8",
  856          errors="replace",
  857      )
  858  
  859      log_ok = (
  860          "process has died" not in log_text
  861          and "YOLO initialization failed" not in log_text
  862          and "YOLO frame failed" not in log_text
  863          and "Annotation failed" not in log_text
  864          and "[PASS] YOLO worker stopped" in log_text
  865      )
  866  
  867      summary["clean_shutdown"] = shutdown_ok
  868  
  869      summary["launch_log_check"] = log_ok
  870  
  871      if not shutdown_ok or not log_ok:
  872  
  873          summary["status"] = "FAIL"
  874  
  875      (directory / "summary.json").write_text(
  876          json.dumps(
  877              summary,
  878              indent=2,
  879              ensure_ascii=False,
  880              allow_nan=False,
  881          ) + "\n",
  882          encoding="utf-8",
  883      )
  884  
  885      print(
  886          f"[{summary['status']}] {name}"
  887      )
  888  
  889      return summary
  890  
  891  
  892  def main():
  893  
  894      interfaces = {
  895          name
  896          for _, name in socket.if_nameindex()
  897      }
  898  
  899      assert interfaces == {"lo"}, interfaces
  900  
  901      print("[PASS] Strict network isolation")
  902  
  903      OUTPUT.mkdir(
  904          parents=True,
  905          exist_ok=False,
  906      )
  907  
  908      results = {}
  909  
  910      rclpy.init()
  911  
  912      try:
  913  
  914          results["yolo_only"] = run_test(
  915              "yolo_only",
  916              combined=False,
  917              duration=20.0,
  918          )
  919  
  920          if (
  921              results["yolo_only"]["status"]
  922              == "PASS"
  923          ):
  924  
  925              results["combined"] = run_test(
  926                  "combined",
  927                  combined=True,
  928                  duration=30.0,
  929              )
  930  
  931      finally:
  932  
  933          if rclpy.ok():
  934  
  935              rclpy.shutdown()
  936  
  937      success = (
  938          len(results) == 2
  939          and all(
  940              item["status"] == "PASS"
  941              for item in results.values()
  942          )
  943      )
  944  
  945      summary = {
  946          "status": "PASS" if success else "FAIL",
  947          "network_isolated": True,
  948          "tests": results,
  949      }
  950  
  951      (OUTPUT / "summary.json").write_text(
  952          json.dumps(
  953              summary,
  954              indent=2,
  955              ensure_ascii=False,
  956              allow_nan=False,
  957          ) + "\n",
  958          encoding="utf-8",
  959      )
  960  
  961      lines = [
  962          "# Production Perception Verification",
  963          "",
  964          f"- Status: {summary['status']}",
  965          "- Network: strictly isolated",
  966          "",
  967          "| Test | Status | Camera Hz | YOLO Hz | OCR Hz |",
  968          "|---|---|---:|---:|---:|",
  969      ]
  970  
  971      for name, result in results.items():
  972  
  973          rates = result.get("rates_hz", {})
  974  
  975          lines.append(
  976              f"| {name} "
  977              f"| {result['status']} "
  978              f"| {rates.get('camera', 0):.2f} "
  979              f"| {rates.get('yolo_results', 0):.2f} "
  980              f"| {rates.get('ocr_results', 0):.2f} |"
  981          )
  982  
  983      (OUTPUT / "SUMMARY.md").write_text(
  984          "\n".join(lines) + "\n",
  985          encoding="utf-8",
  986      )
  987  
  988      print("\n========================================")
  989      print(" FINAL PRODUCTION VERIFICATION")
  990      print("========================================")
  991  
  992      for name, result in results.items():
  993  
  994          print(name, ":", result["status"])
  995  
  996      print("Reports:", OUTPUT)
  997  
  998      print(
  999          "[PASS] PRODUCTION PERCEPTION VERIFICATION"
 1000          if success
 1001          else "[FAIL] PRODUCTION PERCEPTION VERIFICATION"
 1002      )
 1003  
 1004      return 0 if success else 1
 1005  
 1006  
 1007  if __name__ == "__main__":
 1008      raise SystemExit(main())
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Verify independent and combined perception production nodes.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | import json | Python import | import json | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 | import math | Python import | import math | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 | import os | Python import | import os | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | import signal | Python import | import signal | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 | import socket | Python import | import socket | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 | import statistics | Python import | import statistics | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 | import subprocess | Python import | import subprocess | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | from collections import Counter, defaultdict | Python import | from collections import Counter, defaultdict | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 | from datetime import datetime | Python import | from datetime import datetime | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | import cv2 | Python import | import cv2 | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 | import numpy as np | Python import | import numpy as np | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 18 | import rclpy | Python import | import rclpy | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | from cv_bridge import CvBridge | Python import | from cv_bridge import CvBridge | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 21 | from rclpy.node import Node | Python import | from rclpy.node import Node | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 22 | from rclpy.qos import ( | Python import | from rclpy.qos import QoSProfile, HistoryPolicy, ReliabilityPolicy, DurabilityPolicy | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 23 | QoSProfile, | Statement / continuation | Contributes QoSProfile, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | HistoryPolicy, | Statement / continuation | Contributes HistoryPolicy, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | ReliabilityPolicy, | Statement / continuation | Contributes ReliabilityPolicy, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | DurabilityPolicy, | Statement / continuation | Contributes DurabilityPolicy, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 28 | from sensor_msgs.msg import Image | Python import | from sensor_msgs.msg import Image | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 29 | from std_msgs.msg import String | Python import | from std_msgs.msg import String | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | ROOT = Path(__file__).resolve().parents[3] | Assignment / annotation | Updates ROOT from Path(__file__).resolve().parents[3]. | Evaluated in module / file scope; state changes may affect later calls. | ROOT |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | RUN_ID = datetime.now().strftime( | Assignment / annotation | Updates RUN_ID from datetime.now().strftime('%Y%m%d_%H%M%S_%f'). | Evaluated in module / file scope; state changes may affect later calls. | RUN_ID |
| 35 | "%Y%m%d_%H%M%S_%f" | Statement / continuation | Contributes "%Y%m%d_%H%M%S_%f" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | OUTPUT = ( | Assignment / annotation | Updates OUTPUT from Path.home() / 'booster_t2_validation/yolo/production_results' / RUN_ID. | Evaluated in module / file scope; state changes may affect later calls. | OUTPUT |
| 39 | Path.home() | Function or method call | Applies Path.home to the configured arguments. | Runs when module / file scope reaches the expression. | Path.home |
| 40 | / "booster_t2_validation/yolo/production_results" | Statement / continuation | Contributes / "booster_t2_validation/yolo/production_results" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | / RUN_ID | Statement / continuation | Contributes / RUN_ID to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | EXPECTED_TEXT = { | Assignment / annotation | Updates EXPECTED_TEXT from {'小心地滑', 'CAUTION', 'WET FLOOR'}. | Evaluated in module / file scope; state changes may affect later calls. | EXPECTED_TEXT |
| 45 | "小心地滑", | Statement / continuation | Contributes "小心地滑", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | "CAUTION", | Statement / continuation | Contributes "CAUTION", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | "WET FLOOR", | Statement / continuation | Contributes "WET FLOOR", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | def normalize(text): | Function definition | Binds normalize with arguments text . | Defines the callable during module or class initialization; body runs on invocation. | normalize |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | return " ".join(text.upper().split()) | Return | Exits with ' '.join(text.upper().split()). | Control and any result return to the caller. | Caller |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 | def stamp_key(stamp): | Function definition | Binds stamp_key with arguments stamp . | Defines the callable during module or class initialization; body runs on invocation. | stamp_key |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | return ( | Return | Exits with (stamp.sec, stamp.nanosec). | Control and any result return to the caller. | Caller |
| 59 | stamp.sec, | Statement / continuation | Contributes stamp.sec, to the surrounding expression, declaration or configuration. | Interpreted in stamp_key; effects depend on adjacent lines. | Enclosing construct |
| 60 | stamp.nanosec, | Statement / continuation | Contributes stamp.nanosec, to the surrounding expression, declaration or configuration. | Interpreted in stamp_key; effects depend on adjacent lines. | Enclosing construct |
| 61 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | def metric(values): | Function definition | Binds metric with arguments values . | Defines the callable during module or class initialization; body runs on invocation. | metric |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | if not values: | Conditional | Checks not values. | Only the matching branch executes in metric. | Branch body |
| 67 | return None | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 | return { | Return | Exits with {'average': statistics.mean(values), 'median': statistics.median(values), 'p95': float(np.percentile(values, 95)), 'maximum': max(values)}. | Control and any result return to the caller. | Caller |
| 70 | "average": statistics.mean(values), | Function or method call | Applies statistics.mean to values. | Runs when metric reaches the expression. | statistics.mean |
| 71 | "median": statistics.median(values), | Function or method call | Applies statistics.median to values. | Runs when metric reaches the expression. | statistics.median |
| 72 | "p95": float(np.percentile(values, 95)), | Function or method call | Applies float to np.percentile(values, 95). | Runs when metric reaches the expression. | float |
| 73 | "maximum": max(values), | Function or method call | Applies max to values. | Runs when metric reaches the expression. | max |
| 74 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 | class ProductionValidator(Node): | Class definition | Binds ProductionValidator with bases Node. | Class body is evaluated when the definition is reached. | ProductionValidator |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | def __init__(self, combined): | Function definition | Binds __init__ with arguments self, combined . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 80 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 81 | super().__init__( | Function or method call | Applies super().__init__ to 'perception_production_validator'. | Runs when ProductionValidator.__init__ reaches the expression. | super().__init__ |
| 82 | "perception_production_validator" | Statement / continuation | Contributes "perception_production_validator" to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.__init__; effects depend on adjacent lines. | Enclosing construct |
| 83 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 | self.combined = combined | Assignment / annotation | Updates self.combined from combined. | Evaluated in ProductionValidator.__init__; state changes may affect later calls. | self.combined |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 | self.bridge = CvBridge() | Assignment / annotation | Updates self.bridge from CvBridge(). | Evaluated in ProductionValidator.__init__; state changes may affect later calls. | self.bridge |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 | self.counts = Counter() | Assignment / annotation | Updates self.counts from Counter(). | Evaluated in ProductionValidator.__init__; state changes may affect later calls. | self.counts |
| 90 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 91 | self.classes = Counter() | Assignment / annotation | Updates self.classes from Counter(). | Evaluated in ProductionValidator.__init__; state changes may affect later calls. | self.classes |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | self.texts = set() | Assignment / annotation | Updates self.texts from set(). | Evaluated in ProductionValidator.__init__; state changes may affect later calls. | self.texts |
| 94 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 95 | self.errors = [] | Assignment / annotation | Updates self.errors from []. | Evaluated in ProductionValidator.__init__; state changes may affect later calls. | self.errors |
| 96 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 97 | self.timings = defaultdict(list) | Assignment / annotation | Updates self.timings from defaultdict(list). | Evaluated in ProductionValidator.__init__; state changes may affect later calls. | self.timings |
| 98 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 99 | self.stamps = defaultdict(set) | Assignment / annotation | Updates self.stamps from defaultdict(set). | Evaluated in ProductionValidator.__init__; state changes may affect later calls. | self.stamps |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 | self.samples = {} | Assignment / annotation | Updates self.samples from {}. | Evaluated in ProductionValidator.__init__; state changes may affect later calls. | self.samples |
| 102 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 103 | self.yolo_records = [] | Assignment / annotation | Updates self.yolo_records from []. | Evaluated in ProductionValidator.__init__; state changes may affect later calls. | self.yolo_records |
| 104 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 105 | self.ocr_records = [] | Assignment / annotation | Updates self.ocr_records from []. | Evaluated in ProductionValidator.__init__; state changes may affect later calls. | self.ocr_records |
| 106 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 107 | self.measuring = False | Assignment / annotation | Updates self.measuring from False. | Evaluated in ProductionValidator.__init__; state changes may affect later calls. | self.measuring |
| 108 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 109 | self.subscriptions_list = [] | Assignment / annotation | Updates self.subscriptions_list from []. | Evaluated in ProductionValidator.__init__; state changes may affect later calls. | self.subscriptions_list |
| 110 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 111 | qos = QoSProfile( | Assignment / annotation | Updates qos from QoSProfile(history=HistoryPolicy.KEEP_LAST, depth=1, reliability=ReliabilityPolicy.BEST_EFFORT, durability=DurabilityPolicy.VOLATILE). | Evaluated in ProductionValidator.__init__; state changes may affect later calls. | qos |
| 112 | history=HistoryPolicy.KEEP_LAST, | Statement / continuation | Contributes history=HistoryPolicy.KEEP_LAST, to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.__init__; effects depend on adjacent lines. | Enclosing construct |
| 113 | depth=1, | Statement / continuation | Contributes depth=1, to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.__init__; effects depend on adjacent lines. | Enclosing construct |
| 114 | reliability=ReliabilityPolicy.BEST_EFFORT, | Statement / continuation | Contributes reliability=ReliabilityPolicy.BEST_EFFORT, to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.__init__; effects depend on adjacent lines. | Enclosing construct |
| 115 | durability=DurabilityPolicy.VOLATILE, | Statement / continuation | Contributes durability=DurabilityPolicy.VOLATILE, to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.__init__; effects depend on adjacent lines. | Enclosing construct |
| 116 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 117 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 118 | self.subscriptions_list.append( | Function or method call | Applies self.subscriptions_list.append to self.create_subscription(Image, '/camera/image_raw', lambda msg: self.image_callback(msg, 'camera'), qos). | Runs when ProductionValidator.__init__ reaches the expression. | self.subscriptions_list.append |
| 119 | self.create_subscription( | Subscription registration | Registers a reader and hands compatible received messages to the configured callback. | Image, '/camera/image_raw', lambda msg: self.image_callback(msg, 'camera'), qos. Runs in ProductionValidator.__init__. | self.create_subscription |
| 120 | Image, | Statement / continuation | Contributes Image, to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.__init__; effects depend on adjacent lines. | Enclosing construct |
| 121 | "/camera/image_raw", | Statement / continuation | Contributes "/camera/image_raw", to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.__init__; effects depend on adjacent lines. | Enclosing construct |
| 122 | lambda msg: self.image_callback( | Function or method call | Applies self.image_callback to msg, 'camera'. | Runs when ProductionValidator.__init__ reaches the expression. | self.image_callback |
| 123 | msg, "camera" | Statement / continuation | Contributes msg, "camera" to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.__init__; effects depend on adjacent lines. | Enclosing construct |
| 124 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 125 | qos, | Statement / continuation | Contributes qos, to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.__init__; effects depend on adjacent lines. | Enclosing construct |
| 126 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 127 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 128 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 129 | self.subscriptions_list.append( | Function or method call | Applies self.subscriptions_list.append to self.create_subscription(String, '/yolo/results', self.yolo_callback, 10). | Runs when ProductionValidator.__init__ reaches the expression. | self.subscriptions_list.append |
| 130 | self.create_subscription( | Subscription registration | Registers a reader and hands compatible received messages to the configured callback. | String, '/yolo/results', self.yolo_callback, 10. Runs in ProductionValidator.__init__. | self.create_subscription |
| 131 | String, | Statement / continuation | Contributes String, to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.__init__; effects depend on adjacent lines. | Enclosing construct |
| 132 | "/yolo/results", | Statement / continuation | Contributes "/yolo/results", to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.__init__; effects depend on adjacent lines. | Enclosing construct |
| 133 | self.yolo_callback, | Statement / continuation | Contributes self.yolo_callback, to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.__init__; effects depend on adjacent lines. | Enclosing construct |
| 134 | 10, | Statement / continuation | Contributes 10, to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.__init__; effects depend on adjacent lines. | Enclosing construct |
| 135 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 136 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 137 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 138 | self.subscriptions_list.append( | Function or method call | Applies self.subscriptions_list.append to self.create_subscription(Image, '/yolo/image', lambda msg: self.image_callback(msg, 'yolo_image'), qos). | Runs when ProductionValidator.__init__ reaches the expression. | self.subscriptions_list.append |
| 139 | self.create_subscription( | Subscription registration | Registers a reader and hands compatible received messages to the configured callback. | Image, '/yolo/image', lambda msg: self.image_callback(msg, 'yolo_image'), qos. Runs in ProductionValidator.__init__. | self.create_subscription |
| 140 | Image, | Statement / continuation | Contributes Image, to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.__init__; effects depend on adjacent lines. | Enclosing construct |
| 141 | "/yolo/image", | Statement / continuation | Contributes "/yolo/image", to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.__init__; effects depend on adjacent lines. | Enclosing construct |
| 142 | lambda msg: self.image_callback( | Function or method call | Applies self.image_callback to msg, 'yolo_image'. | Runs when ProductionValidator.__init__ reaches the expression. | self.image_callback |
| 143 | msg, "yolo_image" | Statement / continuation | Contributes msg, "yolo_image" to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.__init__; effects depend on adjacent lines. | Enclosing construct |
| 144 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 145 | qos, | Statement / continuation | Contributes qos, to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.__init__; effects depend on adjacent lines. | Enclosing construct |
| 146 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 147 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 148 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 149 | if combined: | Conditional | Checks combined. | Only the matching branch executes in ProductionValidator.__init__. | Branch body |
| 150 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 151 | self.subscriptions_list.append( | Function or method call | Applies self.subscriptions_list.append to self.create_subscription(String, '/ocr/results', self.ocr_callback, 10). | Runs when ProductionValidator.__init__ reaches the expression. | self.subscriptions_list.append |
| 152 | self.create_subscription( | Subscription registration | Registers a reader and hands compatible received messages to the configured callback. | String, '/ocr/results', self.ocr_callback, 10. Runs in ProductionValidator.__init__. | self.create_subscription |
| 153 | String, | Statement / continuation | Contributes String, to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.__init__; effects depend on adjacent lines. | Enclosing construct |
| 154 | "/ocr/results", | Statement / continuation | Contributes "/ocr/results", to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.__init__; effects depend on adjacent lines. | Enclosing construct |
| 155 | self.ocr_callback, | Statement / continuation | Contributes self.ocr_callback, to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.__init__; effects depend on adjacent lines. | Enclosing construct |
| 156 | 10, | Statement / continuation | Contributes 10, to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.__init__; effects depend on adjacent lines. | Enclosing construct |
| 157 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 158 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 159 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 160 | self.subscriptions_list.append( | Function or method call | Applies self.subscriptions_list.append to self.create_subscription(Image, '/ocr/image', lambda msg: self.image_callback(msg, 'ocr_image'), qos). | Runs when ProductionValidator.__init__ reaches the expression. | self.subscriptions_list.append |
| 161 | self.create_subscription( | Subscription registration | Registers a reader and hands compatible received messages to the configured callback. | Image, '/ocr/image', lambda msg: self.image_callback(msg, 'ocr_image'), qos. Runs in ProductionValidator.__init__. | self.create_subscription |
| 162 | Image, | Statement / continuation | Contributes Image, to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.__init__; effects depend on adjacent lines. | Enclosing construct |
| 163 | "/ocr/image", | Statement / continuation | Contributes "/ocr/image", to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.__init__; effects depend on adjacent lines. | Enclosing construct |
| 164 | lambda msg: self.image_callback( | Function or method call | Applies self.image_callback to msg, 'ocr_image'. | Runs when ProductionValidator.__init__ reaches the expression. | self.image_callback |
| 165 | msg, "ocr_image" | Statement / continuation | Contributes msg, "ocr_image" to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.__init__; effects depend on adjacent lines. | Enclosing construct |
| 166 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 167 | qos, | Statement / continuation | Contributes qos, to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.__init__; effects depend on adjacent lines. | Enclosing construct |
| 168 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 169 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 170 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 171 | def fail(self, source, error): | Function definition | Binds fail with arguments self, source, error . | Defines the callable during module or class initialization; body runs on invocation. | fail |
| 172 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 173 | message = f"{source}: {error!r}" | Assignment / annotation | Updates message from f'{source}: {error!r}'. | Evaluated in ProductionValidator.fail; state changes may affect later calls. | message |
| 174 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 175 | self.errors.append(message) | Function or method call | Applies self.errors.append to message. | Runs when ProductionValidator.fail reaches the expression. | self.errors.append |
| 176 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 177 | print( | Function or method call | Applies print to '[FAIL]', message. | Runs when ProductionValidator.fail reaches the expression. | print |
| 178 | "[FAIL]", | Statement / continuation | Contributes "[FAIL]", to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.fail; effects depend on adjacent lines. | Enclosing construct |
| 179 | message, | Statement / continuation | Contributes message, to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.fail; effects depend on adjacent lines. | Enclosing construct |
| 180 | flush=True, | Statement / continuation | Contributes flush=True, to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.fail; effects depend on adjacent lines. | Enclosing construct |
| 181 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 182 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 183 | def image_callback(self, message, name): | Function definition | Binds image_callback with arguments self, message, name . | Defines the callable during module or class initialization; body runs on invocation. | image_callback |
| 184 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 185 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 186 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 187 | assert message.width == 640 | Assertion | Checks message.width == 640. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 188 | assert message.height == 480 | Assertion | Checks message.height == 480. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 189 | assert message.encoding == "bgr8" | Assertion | Checks message.encoding == 'bgr8'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 190 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 191 | key = stamp_key( | Assignment / annotation | Updates key from stamp_key(message.header.stamp). | Evaluated in ProductionValidator.image_callback; state changes may affect later calls. | key |
| 192 | message.header.stamp | Statement / continuation | Contributes message.header.stamp to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 193 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 194 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 195 | assert message.header.frame_id | Assertion | Checks message.header.frame_id. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 196 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 197 | self.counts[name] += 1 | Assignment / annotation | Updates self.counts[name] from 1. | Evaluated in ProductionValidator.image_callback; state changes may affect later calls. | self.counts[name] |
| 198 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 199 | if not self.measuring: | Conditional | Checks not self.measuring. | Only the matching branch executes in ProductionValidator.image_callback. | Branch body |
| 200 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 201 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 202 | self.stamps[name].add(key) | Function or method call | Applies self.stamps[name].add to key. | Runs when ProductionValidator.image_callback reaches the expression. | self.stamps[name].add |
| 203 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 204 | if ( | Conditional | Checks name not in self.samples or self.counts[name] % 20 == 0. | Only the matching branch executes in ProductionValidator.image_callback. | Branch body |
| 205 | name not in self.samples | Statement / continuation | Contributes name not in self.samples to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 206 | or self.counts[name] % 20 == 0 | Statement / continuation | Contributes or self.counts[name] % 20 == 0 to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 207 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 208 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 209 | image = self.bridge.imgmsg_to_cv2( | Assignment / annotation | Updates image from self.bridge.imgmsg_to_cv2(message, desired_encoding='bgr8'). | Evaluated in ProductionValidator.image_callback; state changes may affect later calls. | image |
| 210 | message, | Statement / continuation | Contributes message, to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 211 | desired_encoding="bgr8", | Statement / continuation | Contributes desired_encoding="bgr8", to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 212 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 213 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 214 | assert image.shape == ( | Assertion | Checks image.shape == (480, 640, 3). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 215 | 480, 640, 3 | Statement / continuation | Contributes 480, 640, 3 to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 216 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 217 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 218 | assert image.dtype == np.uint8 | Assertion | Checks image.dtype == np.uint8. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 219 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 220 | self.samples[name] = image.copy() | Assignment / annotation | Updates self.samples[name] from image.copy(). | Evaluated in ProductionValidator.image_callback; state changes may affect later calls. | self.samples[name] |
| 221 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 222 | except Exception as error: | Statement / continuation | Contributes except Exception as error: to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 223 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 224 | self.fail(name, error) | Function or method call | Applies self.fail to name, error. | Runs when ProductionValidator.image_callback reaches the expression. | self.fail |
| 225 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 226 | def yolo_callback(self, message): | Function definition | Binds yolo_callback with arguments self, message . | Defines the callable during module or class initialization; body runs on invocation. | yolo_callback |
| 227 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 228 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.yolo_callback; effects depend on adjacent lines. | Enclosing construct |
| 229 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 230 | data = json.loads(message.data) | Assignment / annotation | Updates data from json.loads(message.data). | Evaluated in ProductionValidator.yolo_callback; state changes may affect later calls. | data |
| 231 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 232 | assert data["model"] == "yolov8n.pt" | Assertion | Checks data['model'] == 'yolov8n.pt'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 233 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 234 | assert data["device"] == "cuda:0" | Assertion | Checks data['device'] == 'cuda:0'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 235 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 236 | assert data["width"] == 640 | Assertion | Checks data['width'] == 640. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 237 | assert data["height"] == 480 | Assertion | Checks data['height'] == 480. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 238 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 239 | assert data["bbox_format"] == "xyxy" | Assertion | Checks data['bbox_format'] == 'xyxy'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 240 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 241 | assert ( | Assertion | Checks data['bbox_coordinate_space'] == 'input_image'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 242 | data["bbox_coordinate_space"] | Statement / continuation | Contributes data["bbox_coordinate_space"] to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.yolo_callback; effects depend on adjacent lines. | Enclosing construct |
| 243 | == "input_image" | Statement / continuation | Contributes == "input_image" to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.yolo_callback; effects depend on adjacent lines. | Enclosing construct |
| 244 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 245 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 246 | assert data["frame_id"] | Assertion | Checks data['frame_id']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 247 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 248 | detections = data["detections"] | Assignment / annotation | Updates detections from data['detections']. | Evaluated in ProductionValidator.yolo_callback; state changes may affect later calls. | detections |
| 249 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 250 | assert ( | Assertion | Checks data['detection_count'] == len(detections). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 251 | data["detection_count"] | Statement / continuation | Contributes data["detection_count"] to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.yolo_callback; effects depend on adjacent lines. | Enclosing construct |
| 252 | == len(detections) | Function or method call | Applies len to detections. | Runs when ProductionValidator.yolo_callback reaches the expression. | len |
| 253 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 254 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 255 | names = [] | Assignment / annotation | Updates names from []. | Evaluated in ProductionValidator.yolo_callback; state changes may affect later calls. | names |
| 256 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 257 | for item in detections: | Iteration | Binds item for members of detections. | Repeats the enclosed operations in ProductionValidator.yolo_callback. | Loop body |
| 258 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 259 | assert 0 &lt;= item["class_id"] &lt; 80 | Assertion | Checks 0 &lt;= item['class_id'] &lt; 80. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 260 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 261 | assert item["class_name"] | Assertion | Checks item['class_name']. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 262 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 263 | assert ( | Assertion | Checks 0.25 &lt;= item['confidence'] &lt;= 1.0. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 264 | 0.25 | Statement / continuation | Contributes 0.25 to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.yolo_callback; effects depend on adjacent lines. | Enclosing construct |
| 265 | &lt;= item["confidence"] | Statement / continuation | Contributes &lt;= item["confidence"] to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.yolo_callback; effects depend on adjacent lines. | Enclosing construct |
| 266 | &lt;= 1.0 | Statement / continuation | Contributes &lt;= 1.0 to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.yolo_callback; effects depend on adjacent lines. | Enclosing construct |
| 267 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 268 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 269 | x1, y1, x2, y2 = ( | Assignment / annotation | Updates (x1, y1, x2, y2) from item['bbox_xyxy']. | Evaluated in ProductionValidator.yolo_callback; state changes may affect later calls. | (x1, y1, x2, y2) |
| 270 | item["bbox_xyxy"] | Statement / continuation | Contributes item["bbox_xyxy"] to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.yolo_callback; effects depend on adjacent lines. | Enclosing construct |
| 271 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 272 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 273 | assert 0 &lt;= x1 &lt; x2 &lt;= 640 | Assertion | Checks 0 &lt;= x1 &lt; x2 &lt;= 640. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 274 | assert 0 &lt;= y1 &lt; y2 &lt;= 480 | Assertion | Checks 0 &lt;= y1 &lt; y2 &lt;= 480. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 275 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 276 | names.append( | Function or method call | Applies names.append to item['class_name']. | Runs when ProductionValidator.yolo_callback reaches the expression. | names.append |
| 277 | item["class_name"] | Statement / continuation | Contributes item["class_name"] to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.yolo_callback; effects depend on adjacent lines. | Enclosing construct |
| 278 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 279 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 280 | self.counts["yolo_results"] += 1 | Assignment / annotation | Updates self.counts['yolo_results'] from 1. | Evaluated in ProductionValidator.yolo_callback; state changes may affect later calls. | self.counts['yolo_results'] |
| 281 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 282 | if not self.measuring: | Conditional | Checks not self.measuring. | Only the matching branch executes in ProductionValidator.yolo_callback. | Branch body |
| 283 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 284 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 285 | key = ( | Assignment / annotation | Updates key from (data['stamp']['sec'], data['stamp']['nanosec']). | Evaluated in ProductionValidator.yolo_callback; state changes may affect later calls. | key |
| 286 | data["stamp"]["sec"], | Statement / continuation | Contributes data["stamp"]["sec"], to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.yolo_callback; effects depend on adjacent lines. | Enclosing construct |
| 287 | data["stamp"]["nanosec"], | Statement / continuation | Contributes data["stamp"]["nanosec"], to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.yolo_callback; effects depend on adjacent lines. | Enclosing construct |
| 288 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 289 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 290 | self.stamps["yolo_results"].add(key) | Function or method call | Applies self.stamps['yolo_results'].add to key. | Runs when ProductionValidator.yolo_callback reaches the expression. | self.stamps['yolo_results'].add |
| 291 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 292 | self.classes.update(names) | Function or method call | Applies self.classes.update to names. | Runs when ProductionValidator.yolo_callback reaches the expression. | self.classes.update |
| 293 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 294 | for field in ( | Iteration | Binds field for members of ('frame_age_seconds', 'inference_seconds', 'processing_seconds', 'result_latency_seconds'). | Repeats the enclosed operations in ProductionValidator.yolo_callback. | Loop body |
| 295 | "frame_age_seconds", | Statement / continuation | Contributes "frame_age_seconds", to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.yolo_callback; effects depend on adjacent lines. | Enclosing construct |
| 296 | "inference_seconds", | Statement / continuation | Contributes "inference_seconds", to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.yolo_callback; effects depend on adjacent lines. | Enclosing construct |
| 297 | "processing_seconds", | Statement / continuation | Contributes "processing_seconds", to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.yolo_callback; effects depend on adjacent lines. | Enclosing construct |
| 298 | "result_latency_seconds", | Statement / continuation | Contributes "result_latency_seconds", to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.yolo_callback; effects depend on adjacent lines. | Enclosing construct |
| 299 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.yolo_callback; effects depend on adjacent lines. | Enclosing construct |
| 300 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 301 | value = data[field] | Assignment / annotation | Updates value from data[field]. | Evaluated in ProductionValidator.yolo_callback; state changes may affect later calls. | value |
| 302 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 303 | assert math.isfinite(value) | Assertion | Checks math.isfinite(value). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 304 | assert value &gt;= 0 | Assertion | Checks value &gt;= 0. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 305 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 306 | self.timings[ | Function or method call | Applies self.timings['yolo_' + field].append to value * 1000. | Runs when ProductionValidator.yolo_callback reaches the expression. | self.timings['yolo_' + field].append |
| 307 | "yolo_" + field | Statement / continuation | Contributes "yolo_" + field to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.yolo_callback; effects depend on adjacent lines. | Enclosing construct |
| 308 | ].append(value * 1000) | Statement / continuation | Contributes ].append(value * 1000) to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.yolo_callback; effects depend on adjacent lines. | Enclosing construct |
| 309 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 310 | self.yolo_records.append(data) | Function or method call | Applies self.yolo_records.append to data. | Runs when ProductionValidator.yolo_callback reaches the expression. | self.yolo_records.append |
| 311 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 312 | except Exception as error: | Statement / continuation | Contributes except Exception as error: to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.yolo_callback; effects depend on adjacent lines. | Enclosing construct |
| 313 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 314 | self.fail("yolo_results", error) | Function or method call | Applies self.fail to 'yolo_results', error. | Runs when ProductionValidator.yolo_callback reaches the expression. | self.fail |
| 315 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 316 | def ocr_callback(self, message): | Function definition | Binds ocr_callback with arguments self, message . | Defines the callable during module or class initialization; body runs on invocation. | ocr_callback |
| 317 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 318 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.ocr_callback; effects depend on adjacent lines. | Enclosing construct |
| 319 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 320 | data = json.loads(message.data) | Assignment / annotation | Updates data from json.loads(message.data). | Evaluated in ProductionValidator.ocr_callback; state changes may affect later calls. | data |
| 321 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 322 | assert data["camera_width"] == 640 | Assertion | Checks data['camera_width'] == 640. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 323 | assert data["camera_height"] == 480 | Assertion | Checks data['camera_height'] == 480. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 324 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 325 | assert data["ocr_width"] == 480 | Assertion | Checks data['ocr_width'] == 480. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 326 | assert data["ocr_height"] == 360 | Assertion | Checks data['ocr_height'] == 360. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 327 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 328 | assert ( | Assertion | Checks data['polygon_coordinate_space'] == 'ocr_image'. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 329 | data["polygon_coordinate_space"] | Statement / continuation | Contributes data["polygon_coordinate_space"] to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.ocr_callback; effects depend on adjacent lines. | Enclosing construct |
| 330 | == "ocr_image" | Statement / continuation | Contributes == "ocr_image" to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.ocr_callback; effects depend on adjacent lines. | Enclosing construct |
| 331 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 332 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 333 | detections = data["detections"] | Assignment / annotation | Updates detections from data['detections']. | Evaluated in ProductionValidator.ocr_callback; state changes may affect later calls. | detections |
| 334 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 335 | assert ( | Assertion | Checks data['text_count'] == len(detections). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 336 | data["text_count"] | Statement / continuation | Contributes data["text_count"] to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.ocr_callback; effects depend on adjacent lines. | Enclosing construct |
| 337 | == len(detections) | Function or method call | Applies len to detections. | Runs when ProductionValidator.ocr_callback reaches the expression. | len |
| 338 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 339 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 340 | recognized = set() | Assignment / annotation | Updates recognized from set(). | Evaluated in ProductionValidator.ocr_callback; state changes may affect later calls. | recognized |
| 341 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 342 | for item in detections: | Iteration | Binds item for members of detections. | Repeats the enclosed operations in ProductionValidator.ocr_callback. | Loop body |
| 343 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 344 | assert ( | Assertion | Checks 0.7 &lt;= item['confidence'] &lt;= 1.0. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 345 | 0.70 | Statement / continuation | Contributes 0.70 to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.ocr_callback; effects depend on adjacent lines. | Enclosing construct |
| 346 | &lt;= item["confidence"] | Statement / continuation | Contributes &lt;= item["confidence"] to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.ocr_callback; effects depend on adjacent lines. | Enclosing construct |
| 347 | &lt;= 1.0 | Statement / continuation | Contributes &lt;= 1.0 to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.ocr_callback; effects depend on adjacent lines. | Enclosing construct |
| 348 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 349 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 350 | polygon = np.asarray( | Assignment / annotation | Updates polygon from np.asarray(item['polygon'], dtype=float). | Evaluated in ProductionValidator.ocr_callback; state changes may affect later calls. | polygon |
| 351 | item["polygon"], | Statement / continuation | Contributes item["polygon"], to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.ocr_callback; effects depend on adjacent lines. | Enclosing construct |
| 352 | dtype=float, | Statement / continuation | Contributes dtype=float, to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.ocr_callback; effects depend on adjacent lines. | Enclosing construct |
| 353 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 354 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 355 | assert polygon.ndim == 2 | Assertion | Checks polygon.ndim == 2. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 356 | assert polygon.shape[1] == 2 | Assertion | Checks polygon.shape[1] == 2. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 357 | assert len(polygon) &gt;= 3 | Assertion | Checks len(polygon) &gt;= 3. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 358 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 359 | assert np.isfinite(polygon).all() | Assertion | Checks np.isfinite(polygon).all(). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 360 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 361 | assert ( | Assertion | Checks ((polygon[:, 0] &gt;= 0) & (polygon[:, 0] &lt;= 480)).all(). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 362 | (polygon[:, 0] &gt;= 0) | Statement / continuation | Contributes (polygon[:, 0] &gt;= 0) to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.ocr_callback; effects depend on adjacent lines. | Enclosing construct |
| 363 | & (polygon[:, 0] &lt;= 480) | Statement / continuation | Contributes & (polygon[:, 0] &lt;= 480) to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.ocr_callback; effects depend on adjacent lines. | Enclosing construct |
| 364 | ).all() | Statement / continuation | Contributes ).all() to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.ocr_callback; effects depend on adjacent lines. | Enclosing construct |
| 365 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 366 | assert ( | Assertion | Checks ((polygon[:, 1] &gt;= 0) & (polygon[:, 1] &lt;= 360)).all(). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 367 | (polygon[:, 1] &gt;= 0) | Statement / continuation | Contributes (polygon[:, 1] &gt;= 0) to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.ocr_callback; effects depend on adjacent lines. | Enclosing construct |
| 368 | & (polygon[:, 1] &lt;= 360) | Statement / continuation | Contributes & (polygon[:, 1] &lt;= 360) to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.ocr_callback; effects depend on adjacent lines. | Enclosing construct |
| 369 | ).all() | Statement / continuation | Contributes ).all() to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.ocr_callback; effects depend on adjacent lines. | Enclosing construct |
| 370 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 371 | recognized.add( | Function or method call | Applies recognized.add to normalize(item['text']). | Runs when ProductionValidator.ocr_callback reaches the expression. | recognized.add |
| 372 | normalize(item["text"]) | Function or method call | Applies normalize to item['text']. | Runs when ProductionValidator.ocr_callback reaches the expression. | normalize |
| 373 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 374 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 375 | self.counts["ocr_results"] += 1 | Assignment / annotation | Updates self.counts['ocr_results'] from 1. | Evaluated in ProductionValidator.ocr_callback; state changes may affect later calls. | self.counts['ocr_results'] |
| 376 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 377 | if not self.measuring: | Conditional | Checks not self.measuring. | Only the matching branch executes in ProductionValidator.ocr_callback. | Branch body |
| 378 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 379 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 380 | self.texts.update(recognized) | Function or method call | Applies self.texts.update to recognized. | Runs when ProductionValidator.ocr_callback reaches the expression. | self.texts.update |
| 381 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 382 | key = ( | Assignment / annotation | Updates key from (data['stamp']['sec'], data['stamp']['nanosec']). | Evaluated in ProductionValidator.ocr_callback; state changes may affect later calls. | key |
| 383 | data["stamp"]["sec"], | Statement / continuation | Contributes data["stamp"]["sec"], to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.ocr_callback; effects depend on adjacent lines. | Enclosing construct |
| 384 | data["stamp"]["nanosec"], | Statement / continuation | Contributes data["stamp"]["nanosec"], to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.ocr_callback; effects depend on adjacent lines. | Enclosing construct |
| 385 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 386 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 387 | self.stamps["ocr_results"].add(key) | Function or method call | Applies self.stamps['ocr_results'].add to key. | Runs when ProductionValidator.ocr_callback reaches the expression. | self.stamps['ocr_results'].add |
| 388 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 389 | for field in ( | Iteration | Binds field for members of ('frame_age_seconds', 'inference_seconds', 'processing_seconds', 'result_latency_seconds'). | Repeats the enclosed operations in ProductionValidator.ocr_callback. | Loop body |
| 390 | "frame_age_seconds", | Statement / continuation | Contributes "frame_age_seconds", to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.ocr_callback; effects depend on adjacent lines. | Enclosing construct |
| 391 | "inference_seconds", | Statement / continuation | Contributes "inference_seconds", to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.ocr_callback; effects depend on adjacent lines. | Enclosing construct |
| 392 | "processing_seconds", | Statement / continuation | Contributes "processing_seconds", to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.ocr_callback; effects depend on adjacent lines. | Enclosing construct |
| 393 | "result_latency_seconds", | Statement / continuation | Contributes "result_latency_seconds", to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.ocr_callback; effects depend on adjacent lines. | Enclosing construct |
| 394 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.ocr_callback; effects depend on adjacent lines. | Enclosing construct |
| 395 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 396 | value = data[field] | Assignment / annotation | Updates value from data[field]. | Evaluated in ProductionValidator.ocr_callback; state changes may affect later calls. | value |
| 397 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 398 | assert math.isfinite(value) | Assertion | Checks math.isfinite(value). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 399 | assert value &gt;= 0 | Assertion | Checks value &gt;= 0. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 400 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 401 | self.timings[ | Function or method call | Applies self.timings['ocr_' + field].append to value * 1000. | Runs when ProductionValidator.ocr_callback reaches the expression. | self.timings['ocr_' + field].append |
| 402 | "ocr_" + field | Statement / continuation | Contributes "ocr_" + field to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.ocr_callback; effects depend on adjacent lines. | Enclosing construct |
| 403 | ].append(value * 1000) | Statement / continuation | Contributes ].append(value * 1000) to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.ocr_callback; effects depend on adjacent lines. | Enclosing construct |
| 404 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 405 | self.ocr_records.append(data) | Function or method call | Applies self.ocr_records.append to data. | Runs when ProductionValidator.ocr_callback reaches the expression. | self.ocr_records.append |
| 406 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 407 | except Exception as error: | Statement / continuation | Contributes except Exception as error: to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.ocr_callback; effects depend on adjacent lines. | Enclosing construct |
| 408 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 409 | self.fail("ocr_results", error) | Function or method call | Applies self.fail to 'ocr_results', error. | Runs when ProductionValidator.ocr_callback reaches the expression. | self.fail |
| 410 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 411 | def required_topics(self): | Function definition | Binds required_topics with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | required_topics |
| 412 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 413 | names = [ | Assignment / annotation | Updates names from ['camera', 'yolo_results', 'yolo_image']. | Evaluated in ProductionValidator.required_topics; state changes may affect later calls. | names |
| 414 | "camera", | Statement / continuation | Contributes "camera", to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.required_topics; effects depend on adjacent lines. | Enclosing construct |
| 415 | "yolo_results", | Statement / continuation | Contributes "yolo_results", to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.required_topics; effects depend on adjacent lines. | Enclosing construct |
| 416 | "yolo_image", | Statement / continuation | Contributes "yolo_image", to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.required_topics; effects depend on adjacent lines. | Enclosing construct |
| 417 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 418 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 419 | if self.combined: | Conditional | Checks self.combined. | Only the matching branch executes in ProductionValidator.required_topics. | Branch body |
| 420 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 421 | names.extend([ | Function or method call | Applies names.extend to ['ocr_results', 'ocr_image']. | Runs when ProductionValidator.required_topics reaches the expression. | names.extend |
| 422 | "ocr_results", | Statement / continuation | Contributes "ocr_results", to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.required_topics; effects depend on adjacent lines. | Enclosing construct |
| 423 | "ocr_image", | Statement / continuation | Contributes "ocr_image", to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.required_topics; effects depend on adjacent lines. | Enclosing construct |
| 424 | ]) | Statement / continuation | Contributes ]) to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.required_topics; effects depend on adjacent lines. | Enclosing construct |
| 425 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 426 | return names | Return | Exits with names. | Control and any result return to the caller. | Caller |
| 427 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 428 | def ready(self): | Function definition | Binds ready with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | ready |
| 429 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 430 | return all( | Return | Exits with all((self.counts[name] &gt; 0 for name in self.required_topics())). | Control and any result return to the caller. | Caller |
| 431 | self.counts[name] &gt; 0 | Statement / continuation | Contributes self.counts[name] &gt; 0 to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.ready; effects depend on adjacent lines. | Enclosing construct |
| 432 | for name in self.required_topics() | Function or method call | Applies self.required_topics to the configured arguments. | Runs when ProductionValidator.ready reaches the expression. | self.required_topics |
| 433 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 434 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 435 | def begin_measurement(self): | Function definition | Binds begin_measurement with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | begin_measurement |
| 436 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 437 | self.counts.clear() | Function or method call | Applies self.counts.clear to the configured arguments. | Runs when ProductionValidator.begin_measurement reaches the expression. | self.counts.clear |
| 438 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 439 | self.classes.clear() | Function or method call | Applies self.classes.clear to the configured arguments. | Runs when ProductionValidator.begin_measurement reaches the expression. | self.classes.clear |
| 440 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 441 | self.texts.clear() | Function or method call | Applies self.texts.clear to the configured arguments. | Runs when ProductionValidator.begin_measurement reaches the expression. | self.texts.clear |
| 442 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 443 | self.timings.clear() | Function or method call | Applies self.timings.clear to the configured arguments. | Runs when ProductionValidator.begin_measurement reaches the expression. | self.timings.clear |
| 444 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 445 | self.stamps.clear() | Function or method call | Applies self.stamps.clear to the configured arguments. | Runs when ProductionValidator.begin_measurement reaches the expression. | self.stamps.clear |
| 446 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 447 | self.samples.clear() | Function or method call | Applies self.samples.clear to the configured arguments. | Runs when ProductionValidator.begin_measurement reaches the expression. | self.samples.clear |
| 448 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 449 | self.yolo_records.clear() | Function or method call | Applies self.yolo_records.clear to the configured arguments. | Runs when ProductionValidator.begin_measurement reaches the expression. | self.yolo_records.clear |
| 450 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 451 | self.ocr_records.clear() | Function or method call | Applies self.ocr_records.clear to the configured arguments. | Runs when ProductionValidator.begin_measurement reaches the expression. | self.ocr_records.clear |
| 452 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 453 | self.measuring = True | Assignment / annotation | Updates self.measuring from True. | Evaluated in ProductionValidator.begin_measurement; state changes may affect later calls. | self.measuring |
| 454 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 455 | def report(self, duration, directory): | Function definition | Binds report with arguments self, duration, directory . | Defines the callable during module or class initialization; body runs on invocation. | report |
| 456 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 457 | checks = {} | Assignment / annotation | Updates checks from {}. | Evaluated in ProductionValidator.report; state changes may affect later calls. | checks |
| 458 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 459 | rates = { | Assignment / annotation | Updates rates from {name: self.counts[name] / duration for name in self.required_topics()}. | Evaluated in ProductionValidator.report; state changes may affect later calls. | rates |
| 460 | name: self.counts[name] / duration | Statement / continuation | Contributes name: self.counts[name] / duration to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.report; effects depend on adjacent lines. | Enclosing construct |
| 461 | for name in self.required_topics() | Function or method call | Applies self.required_topics to the configured arguments. | Runs when ProductionValidator.report reaches the expression. | self.required_topics |
| 462 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 463 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 464 | checks["no_validation_errors"] = ( | Assignment / annotation | Updates checks['no_validation_errors'] from len(self.errors) == 0. | Evaluated in ProductionValidator.report; state changes may affect later calls. | checks['no_validation_errors'] |
| 465 | len(self.errors) == 0 | Function or method call | Applies len to self.errors. | Runs when ProductionValidator.report reaches the expression. | len |
| 466 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 467 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 468 | checks["camera_rate"] = ( | Assignment / annotation | Updates checks['camera_rate'] from rates['camera'] &gt;= 5.0. | Evaluated in ProductionValidator.report; state changes may affect later calls. | checks['camera_rate'] |
| 469 | rates["camera"] &gt;= 5.0 | Statement / continuation | Contributes rates["camera"] &gt;= 5.0 to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.report; effects depend on adjacent lines. | Enclosing construct |
| 470 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 471 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 472 | checks["yolo_result_rate"] = ( | Assignment / annotation | Updates checks['yolo_result_rate'] from rates['yolo_results'] &gt;= 2.5. | Evaluated in ProductionValidator.report; state changes may affect later calls. | checks['yolo_result_rate'] |
| 473 | rates["yolo_results"] &gt;= 2.5 | Statement / continuation | Contributes rates["yolo_results"] &gt;= 2.5 to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.report; effects depend on adjacent lines. | Enclosing construct |
| 474 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 475 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 476 | checks["yolo_image_rate"] = ( | Assignment / annotation | Updates checks['yolo_image_rate'] from rates['yolo_image'] &gt;= 2.0. | Evaluated in ProductionValidator.report; state changes may affect later calls. | checks['yolo_image_rate'] |
| 477 | rates["yolo_image"] &gt;= 2.0 | Statement / continuation | Contributes rates["yolo_image"] &gt;= 2.0 to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.report; effects depend on adjacent lines. | Enclosing construct |
| 478 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 479 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 480 | checks["bus_detected"] = ( | Assignment / annotation | Updates checks['bus_detected'] from self.classes['bus'] &gt; 0. | Evaluated in ProductionValidator.report; state changes may affect later calls. | checks['bus_detected'] |
| 481 | self.classes["bus"] &gt; 0 | Statement / continuation | Contributes self.classes["bus"] &gt; 0 to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.report; effects depend on adjacent lines. | Enclosing construct |
| 482 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 483 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 484 | checks["person_detected"] = ( | Assignment / annotation | Updates checks['person_detected'] from self.classes['person'] &gt; 0. | Evaluated in ProductionValidator.report; state changes may affect later calls. | checks['person_detected'] |
| 485 | self.classes["person"] &gt; 0 | Statement / continuation | Contributes self.classes["person"] &gt; 0 to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.report; effects depend on adjacent lines. | Enclosing construct |
| 486 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 487 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 488 | checks["unique_yolo_result_stamps"] = ( | Assignment / annotation | Updates checks['unique_yolo_result_stamps'] from len(self.stamps['yolo_results']) == self.counts['yolo_results']. | Evaluated in ProductionValidator.report; state changes may affect later calls. | checks['unique_yolo_result_stamps'] |
| 489 | len(self.stamps["yolo_results"]) | Function or method call | Applies len to self.stamps['yolo_results']. | Runs when ProductionValidator.report reaches the expression. | len |
| 490 | == self.counts["yolo_results"] | Statement / continuation | Contributes == self.counts["yolo_results"] to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.report; effects depend on adjacent lines. | Enclosing construct |
| 491 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 492 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 493 | yolo_matches = ( | Assignment / annotation | Updates yolo_matches from self.stamps['yolo_results'] & self.stamps['yolo_image']. | Evaluated in ProductionValidator.report; state changes may affect later calls. | yolo_matches |
| 494 | self.stamps["yolo_results"] | Statement / continuation | Contributes self.stamps["yolo_results"] to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.report; effects depend on adjacent lines. | Enclosing construct |
| 495 | & self.stamps["yolo_image"] | Statement / continuation | Contributes & self.stamps["yolo_image"] to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.report; effects depend on adjacent lines. | Enclosing construct |
| 496 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 497 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 498 | checks["yolo_timestamp_matches"] = ( | Assignment / annotation | Updates checks['yolo_timestamp_matches'] from len(yolo_matches) &gt;= 10. | Evaluated in ProductionValidator.report; state changes may affect later calls. | checks['yolo_timestamp_matches'] |
| 499 | len(yolo_matches) &gt;= 10 | Function or method call | Applies len to yolo_matches. | Runs when ProductionValidator.report reaches the expression. | len |
| 500 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 501 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 502 | checks["yolo_camera_timestamp_matches"] = ( | Assignment / annotation | Updates checks['yolo_camera_timestamp_matches'] from len(self.stamps['yolo_results'] & self.stamps['camera']) &gt;= 10. | Evaluated in ProductionValidator.report; state changes may affect later calls. | checks['yolo_camera_timestamp_matches'] |
| 503 | len( | Function or method call | Applies len to self.stamps['yolo_results'] & self.stamps['camera']. | Runs when ProductionValidator.report reaches the expression. | len |
| 504 | self.stamps["yolo_results"] | Statement / continuation | Contributes self.stamps["yolo_results"] to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.report; effects depend on adjacent lines. | Enclosing construct |
| 505 | & self.stamps["camera"] | Statement / continuation | Contributes & self.stamps["camera"] to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.report; effects depend on adjacent lines. | Enclosing construct |
| 506 | ) &gt;= 10 | Statement / continuation | Contributes ) &gt;= 10 to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.report; effects depend on adjacent lines. | Enclosing construct |
| 507 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 508 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 509 | if self.combined: | Conditional | Checks self.combined. | Only the matching branch executes in ProductionValidator.report. | Branch body |
| 510 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 511 | checks["ocr_result_rate"] = ( | Assignment / annotation | Updates checks['ocr_result_rate'] from rates['ocr_results'] &gt;= 0.2. | Evaluated in ProductionValidator.report; state changes may affect later calls. | checks['ocr_result_rate'] |
| 512 | rates["ocr_results"] &gt;= 0.2 | Statement / continuation | Contributes rates["ocr_results"] &gt;= 0.2 to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.report; effects depend on adjacent lines. | Enclosing construct |
| 513 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 514 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 515 | checks["ocr_image_rate"] = ( | Assignment / annotation | Updates checks['ocr_image_rate'] from rates['ocr_image'] &gt;= 0.2. | Evaluated in ProductionValidator.report; state changes may affect later calls. | checks['ocr_image_rate'] |
| 516 | rates["ocr_image"] &gt;= 0.2 | Statement / continuation | Contributes rates["ocr_image"] &gt;= 0.2 to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.report; effects depend on adjacent lines. | Enclosing construct |
| 517 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 518 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 519 | checks["expected_ocr_text"] = ( | Assignment / annotation | Updates checks['expected_ocr_text'] from EXPECTED_TEXT &lt;= self.texts. | Evaluated in ProductionValidator.report; state changes may affect later calls. | checks['expected_ocr_text'] |
| 520 | EXPECTED_TEXT &lt;= self.texts | Statement / continuation | Contributes EXPECTED_TEXT &lt;= self.texts to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.report; effects depend on adjacent lines. | Enclosing construct |
| 521 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 522 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 523 | checks["unique_ocr_result_stamps"] = ( | Assignment / annotation | Updates checks['unique_ocr_result_stamps'] from len(self.stamps['ocr_results']) == self.counts['ocr_results']. | Evaluated in ProductionValidator.report; state changes may affect later calls. | checks['unique_ocr_result_stamps'] |
| 524 | len(self.stamps["ocr_results"]) | Function or method call | Applies len to self.stamps['ocr_results']. | Runs when ProductionValidator.report reaches the expression. | len |
| 525 | == self.counts["ocr_results"] | Statement / continuation | Contributes == self.counts["ocr_results"] to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.report; effects depend on adjacent lines. | Enclosing construct |
| 526 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 527 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 528 | checks["ocr_timestamp_matches"] = ( | Assignment / annotation | Updates checks['ocr_timestamp_matches'] from len(self.stamps['ocr_results'] & self.stamps['ocr_image']) &gt;= 3. | Evaluated in ProductionValidator.report; state changes may affect later calls. | checks['ocr_timestamp_matches'] |
| 529 | len( | Function or method call | Applies len to self.stamps['ocr_results'] & self.stamps['ocr_image']. | Runs when ProductionValidator.report reaches the expression. | len |
| 530 | self.stamps["ocr_results"] | Statement / continuation | Contributes self.stamps["ocr_results"] to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.report; effects depend on adjacent lines. | Enclosing construct |
| 531 | & self.stamps["ocr_image"] | Statement / continuation | Contributes & self.stamps["ocr_image"] to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.report; effects depend on adjacent lines. | Enclosing construct |
| 532 | ) &gt;= 3 | Statement / continuation | Contributes ) &gt;= 3 to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.report; effects depend on adjacent lines. | Enclosing construct |
| 533 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 534 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 535 | for name in self.required_topics(): | Iteration | Binds name for members of self.required_topics(). | Repeats the enclosed operations in ProductionValidator.report. | Loop body |
| 536 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 537 | print( | Function or method call | Applies print to f'{name}: {self.counts[name]} messages \| {rates[name]:.2f} Hz'. | Runs when ProductionValidator.report reaches the expression. | print |
| 538 | f"{name}: " | Statement / continuation | Contributes f"{name}: " to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.report; effects depend on adjacent lines. | Enclosing construct |
| 539 | f"{self.counts[name]} messages \| " | Statement / continuation | Contributes f"{self.counts[name]} messages \| " to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.report; effects depend on adjacent lines. | Enclosing construct |
| 540 | f"{rates[name]:.2f} Hz" | Statement / continuation | Contributes f"{rates[name]:.2f} Hz" to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.report; effects depend on adjacent lines. | Enclosing construct |
| 541 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 542 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 543 | for name, passed in checks.items(): | Iteration | Binds (name, passed) for members of checks.items(). | Repeats the enclosed operations in ProductionValidator.report. | Loop body |
| 544 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 545 | print( | Function or method call | Applies print to f'[{('PASS' if passed else 'FAIL')}] {name}'. | Runs when ProductionValidator.report reaches the expression. | print |
| 546 | f"[{'PASS' if passed else 'FAIL'}] " | Statement / continuation | Contributes f"[{'PASS' if passed else 'FAIL'}] " to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.report; effects depend on adjacent lines. | Enclosing construct |
| 547 | f"{name}" | Statement / continuation | Contributes f"{name}" to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.report; effects depend on adjacent lines. | Enclosing construct |
| 548 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 549 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 550 | timing_summary = { | Assignment / annotation | Updates timing_summary from {name: metric(values) for name, values in self.timings.items()}. | Evaluated in ProductionValidator.report; state changes may affect later calls. | timing_summary |
| 551 | name: metric(values) | Function or method call | Applies metric to values. | Runs when ProductionValidator.report reaches the expression. | metric |
| 552 | for name, values in self.timings.items() | Function or method call | Applies self.timings.items to the configured arguments. | Runs when ProductionValidator.report reaches the expression. | self.timings.items |
| 553 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 554 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 555 | for name, values in timing_summary.items(): | Iteration | Binds (name, values) for members of timing_summary.items(). | Repeats the enclosed operations in ProductionValidator.report. | Loop body |
| 556 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 557 | print( | Function or method call | Applies print to f'{name}: avg={values['average']:.2f} ms \| p95={values['p95']:.2f} ms \| max={values['maximum']:.2f} ms'. | Runs when ProductionValidator.report reaches the expression. | print |
| 558 | f"{name}: " | Statement / continuation | Contributes f"{name}: " to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.report; effects depend on adjacent lines. | Enclosing construct |
| 559 | f"avg={values['average']:.2f} ms \| " | Statement / continuation | Contributes f"avg={values['average']:.2f} ms \| " to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.report; effects depend on adjacent lines. | Enclosing construct |
| 560 | f"p95={values['p95']:.2f} ms \| " | Statement / continuation | Contributes f"p95={values['p95']:.2f} ms \| " to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.report; effects depend on adjacent lines. | Enclosing construct |
| 561 | f"max={values['maximum']:.2f} ms" | Statement / continuation | Contributes f"max={values['maximum']:.2f} ms" to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.report; effects depend on adjacent lines. | Enclosing construct |
| 562 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 563 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 564 | for name, image in self.samples.items(): | Iteration | Binds (name, image) for members of self.samples.items(). | Repeats the enclosed operations in ProductionValidator.report. | Loop body |
| 565 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 566 | assert cv2.imwrite( | Assertion | Checks cv2.imwrite(str(directory / f'{name}.png'), image). | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 567 | str(directory / f"{name}.png"), | Function or method call | Applies str to directory / f'{name}.png'. | Runs when ProductionValidator.report reaches the expression. | str |
| 568 | image, | Statement / continuation | Contributes image, to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.report; effects depend on adjacent lines. | Enclosing construct |
| 569 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 570 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 571 | success = all(checks.values()) | Assignment / annotation | Updates success from all(checks.values()). | Evaluated in ProductionValidator.report; state changes may affect later calls. | success |
| 572 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 573 | summary = { | Assignment / annotation | Updates summary from {'status': 'PASS' if success else 'FAIL', 'combined': self.combined, 'duration_seconds': duration, 'counts': dict(self.counts), 'rates_hz': rates, 'checks': ch…. | Evaluated in ProductionValidator.report; state changes may affect later calls. | summary |
| 574 | "status": "PASS" if success else "FAIL", | Statement / continuation | Contributes "status": "PASS" if success else "FAIL", to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.report; effects depend on adjacent lines. | Enclosing construct |
| 575 | "combined": self.combined, | Statement / continuation | Contributes "combined": self.combined, to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.report; effects depend on adjacent lines. | Enclosing construct |
| 576 | "duration_seconds": duration, | Statement / continuation | Contributes "duration_seconds": duration, to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.report; effects depend on adjacent lines. | Enclosing construct |
| 577 | "counts": dict(self.counts), | Function or method call | Applies dict to self.counts. | Runs when ProductionValidator.report reaches the expression. | dict |
| 578 | "rates_hz": rates, | Statement / continuation | Contributes "rates_hz": rates, to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.report; effects depend on adjacent lines. | Enclosing construct |
| 579 | "checks": checks, | Statement / continuation | Contributes "checks": checks, to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.report; effects depend on adjacent lines. | Enclosing construct |
| 580 | "timings_ms": timing_summary, | Statement / continuation | Contributes "timings_ms": timing_summary, to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.report; effects depend on adjacent lines. | Enclosing construct |
| 581 | "class_observations": dict(self.classes), | Function or method call | Applies dict to self.classes. | Runs when ProductionValidator.report reaches the expression. | dict |
| 582 | "recognized_text": sorted(self.texts), | Function or method call | Applies sorted to self.texts. | Runs when ProductionValidator.report reaches the expression. | sorted |
| 583 | "errors": self.errors, | Statement / continuation | Contributes "errors": self.errors, to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.report; effects depend on adjacent lines. | Enclosing construct |
| 584 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 585 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 586 | for filename, data in ( | Iteration | Binds (filename, data) for members of (('summary.json', summary), ('yolo_results.json', self.yolo_records), ('ocr_results.json', self.ocr_records)). | Repeats the enclosed operations in ProductionValidator.report. | Loop body |
| 587 | ("summary.json", summary), | Statement / continuation | Contributes ("summary.json", summary), to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.report; effects depend on adjacent lines. | Enclosing construct |
| 588 | ("yolo_results.json", self.yolo_records), | Statement / continuation | Contributes ("yolo_results.json", self.yolo_records), to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.report; effects depend on adjacent lines. | Enclosing construct |
| 589 | ("ocr_results.json", self.ocr_records), | Statement / continuation | Contributes ("ocr_results.json", self.ocr_records), to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.report; effects depend on adjacent lines. | Enclosing construct |
| 590 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.report; effects depend on adjacent lines. | Enclosing construct |
| 591 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 592 | (directory / filename).write_text( | Function or method call | Applies (directory / filename).write_text to json.dumps(data, indent=2, ensure_ascii=False, allow_nan=False) + '\\n'. | Runs when ProductionValidator.report reaches the expression. | (directory / filename).write_text |
| 593 | json.dumps( | Function or method call | Applies json.dumps to data. | Runs when ProductionValidator.report reaches the expression. | json.dumps |
| 594 | data, | Statement / continuation | Contributes data, to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.report; effects depend on adjacent lines. | Enclosing construct |
| 595 | indent=2, | Statement / continuation | Contributes indent=2, to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.report; effects depend on adjacent lines. | Enclosing construct |
| 596 | ensure_ascii=False, | Statement / continuation | Contributes ensure_ascii=False, to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.report; effects depend on adjacent lines. | Enclosing construct |
| 597 | allow_nan=False, | Statement / continuation | Contributes allow_nan=False, to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.report; effects depend on adjacent lines. | Enclosing construct |
| 598 | ) + "\\n", | Statement / continuation | Contributes ) + "\\n", to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.report; effects depend on adjacent lines. | Enclosing construct |
| 599 | encoding="utf-8", | Statement / continuation | Contributes encoding="utf-8", to the surrounding expression, declaration or configuration. | Interpreted in ProductionValidator.report; effects depend on adjacent lines. | Enclosing construct |
| 600 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 601 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 602 | print("YOLO classes:", dict(self.classes)) | Function or method call | Applies print to 'YOLO classes:', dict(self.classes). | Runs when ProductionValidator.report reaches the expression. | print |
| 603 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 604 | if self.combined: | Conditional | Checks self.combined. | Only the matching branch executes in ProductionValidator.report. | Branch body |
| 605 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 606 | print("OCR text:", sorted(self.texts)) | Function or method call | Applies print to 'OCR text:', sorted(self.texts). | Runs when ProductionValidator.report reaches the expression. | print |
| 607 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 608 | print("Reports:", directory) | Function or method call | Applies print to 'Reports:', directory. | Runs when ProductionValidator.report reaches the expression. | print |
| 609 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 610 | return summary | Return | Exits with summary. | Control and any result return to the caller. | Caller |
| 611 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 612 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 613 | def group_exists(process): | Function definition | Binds group_exists with arguments process . | Defines the callable during module or class initialization; body runs on invocation. | group_exists |
| 614 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 615 | process.poll() | Function or method call | Applies process.poll to the configured arguments. | Runs when group_exists reaches the expression. | process.poll |
| 616 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 617 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in group_exists; effects depend on adjacent lines. | Enclosing construct |
| 618 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 619 | os.killpg(process.pid, 0) | Function or method call | Applies os.killpg to process.pid, 0. | Runs when group_exists reaches the expression. | os.killpg |
| 620 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 621 | return True | Return | Exits with True. | Control and any result return to the caller. | Caller |
| 622 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 623 | except ProcessLookupError: | Statement / continuation | Contributes except ProcessLookupError: to the surrounding expression, declaration or configuration. | Interpreted in group_exists; effects depend on adjacent lines. | Enclosing construct |
| 624 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 625 | return False | Return | Exits with False. | Control and any result return to the caller. | Caller |
| 626 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 627 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 628 | def stop_launch(process): | Function definition | Binds stop_launch with arguments process . | Defines the callable during module or class initialization; body runs on invocation. | stop_launch |
| 629 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 630 | escalated = False | Assignment / annotation | Updates escalated from False. | Evaluated in stop_launch; state changes may affect later calls. | escalated |
| 631 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 632 | for sig, seconds in ( | Iteration | Binds (sig, seconds) for members of ((signal.SIGINT, 30), (signal.SIGTERM, 5), (signal.SIGKILL, 5)). | Repeats the enclosed operations in stop_launch. | Loop body |
| 633 | (signal.SIGINT, 30), | Statement / continuation | Contributes (signal.SIGINT, 30), to the surrounding expression, declaration or configuration. | Interpreted in stop_launch; effects depend on adjacent lines. | Enclosing construct |
| 634 | (signal.SIGTERM, 5), | Statement / continuation | Contributes (signal.SIGTERM, 5), to the surrounding expression, declaration or configuration. | Interpreted in stop_launch; effects depend on adjacent lines. | Enclosing construct |
| 635 | (signal.SIGKILL, 5), | Statement / continuation | Contributes (signal.SIGKILL, 5), to the surrounding expression, declaration or configuration. | Interpreted in stop_launch; effects depend on adjacent lines. | Enclosing construct |
| 636 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in stop_launch; effects depend on adjacent lines. | Enclosing construct |
| 637 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 638 | if not group_exists(process): | Conditional | Checks not group_exists(process). | Only the matching branch executes in stop_launch. | Branch body |
| 639 | break | Statement / continuation | Contributes break to the surrounding expression, declaration or configuration. | Interpreted in stop_launch; effects depend on adjacent lines. | Enclosing construct |
| 640 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 641 | if sig != signal.SIGINT: | Conditional | Checks sig != signal.SIGINT. | Only the matching branch executes in stop_launch. | Branch body |
| 642 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 643 | escalated = True | Assignment / annotation | Updates escalated from True. | Evaluated in stop_launch; state changes may affect later calls. | escalated |
| 644 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 645 | print( | Function or method call | Applies print to f'Stopping launch: {sig.name}'. | Runs when stop_launch reaches the expression. | print |
| 646 | f"Stopping launch: {sig.name}", | Statement / continuation | Contributes f"Stopping launch: {sig.name}", to the surrounding expression, declaration or configuration. | Interpreted in stop_launch; effects depend on adjacent lines. | Enclosing construct |
| 647 | flush=True, | Statement / continuation | Contributes flush=True, to the surrounding expression, declaration or configuration. | Interpreted in stop_launch; effects depend on adjacent lines. | Enclosing construct |
| 648 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 649 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 650 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in stop_launch; effects depend on adjacent lines. | Enclosing construct |
| 651 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 652 | os.killpg(process.pid, sig) | Function or method call | Applies os.killpg to process.pid, sig. | Runs when stop_launch reaches the expression. | os.killpg |
| 653 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 654 | except ProcessLookupError: | Statement / continuation | Contributes except ProcessLookupError: to the surrounding expression, declaration or configuration. | Interpreted in stop_launch; effects depend on adjacent lines. | Enclosing construct |
| 655 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 656 | break | Statement / continuation | Contributes break to the surrounding expression, declaration or configuration. | Interpreted in stop_launch; effects depend on adjacent lines. | Enclosing construct |
| 657 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 658 | deadline = time.monotonic() + seconds | Assignment / annotation | Updates deadline from time.monotonic() + seconds. | Evaluated in stop_launch; state changes may affect later calls. | deadline |
| 659 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 660 | while time.monotonic() &lt; deadline: | Conditional loop | Repeats while time.monotonic() &lt; deadline is true. | Runs until the guard changes or control exits. | Loop body |
| 661 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 662 | if not group_exists(process): | Conditional | Checks not group_exists(process). | Only the matching branch executes in stop_launch. | Branch body |
| 663 | break | Statement / continuation | Contributes break to the surrounding expression, declaration or configuration. | Interpreted in stop_launch; effects depend on adjacent lines. | Enclosing construct |
| 664 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 665 | time.sleep(0.2) | Function or method call | Applies time.sleep to 0.2. | Runs when stop_launch reaches the expression. | time.sleep |
| 666 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 667 | process.wait(timeout=5) | Function or method call | Applies process.wait to the configured arguments. | Runs when stop_launch reaches the expression. | process.wait |
| 668 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 669 | success = ( | Assignment / annotation | Updates success from not group_exists(process) and process.returncode == 0 and (not escalated). | Evaluated in stop_launch; state changes may affect later calls. | success |
| 670 | not group_exists(process) | Function or method call | Applies group_exists to process. | Runs when stop_launch reaches the expression. | group_exists |
| 671 | and process.returncode == 0 | Statement / continuation | Contributes and process.returncode == 0 to the surrounding expression, declaration or configuration. | Interpreted in stop_launch; effects depend on adjacent lines. | Enclosing construct |
| 672 | and not escalated | Statement / continuation | Contributes and not escalated to the surrounding expression, declaration or configuration. | Interpreted in stop_launch; effects depend on adjacent lines. | Enclosing construct |
| 673 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 674 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 675 | print( | Function or method call | Applies print to 'Launch exit code:', process.returncode. | Runs when stop_launch reaches the expression. | print |
| 676 | "Launch exit code:", | Statement / continuation | Contributes "Launch exit code:", to the surrounding expression, declaration or configuration. | Interpreted in stop_launch; effects depend on adjacent lines. | Enclosing construct |
| 677 | process.returncode, | Statement / continuation | Contributes process.returncode, to the surrounding expression, declaration or configuration. | Interpreted in stop_launch; effects depend on adjacent lines. | Enclosing construct |
| 678 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 679 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 680 | print( | Function or method call | Applies print to '[PASS] Clean launch shutdown' if success else '[FAIL] Launch shutdown'. | Runs when stop_launch reaches the expression. | print |
| 681 | "[PASS] Clean launch shutdown" | Statement / continuation | Contributes "[PASS] Clean launch shutdown" to the surrounding expression, declaration or configuration. | Interpreted in stop_launch; effects depend on adjacent lines. | Enclosing construct |
| 682 | if success | Statement / continuation | Contributes if success to the surrounding expression, declaration or configuration. | Interpreted in stop_launch; effects depend on adjacent lines. | Enclosing construct |
| 683 | else "[FAIL] Launch shutdown" | Statement / continuation | Contributes else "[FAIL] Launch shutdown" to the surrounding expression, declaration or configuration. | Interpreted in stop_launch; effects depend on adjacent lines. | Enclosing construct |
| 684 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 685 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 686 | return success | Return | Exits with success. | Control and any result return to the caller. | Caller |
| 687 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 688 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 689 | def run_test(name, combined, duration): | Function definition | Binds run_test with arguments name, combined, duration . | Defines the callable during module or class initialization; body runs on invocation. | run_test |
| 690 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 691 | directory = OUTPUT / name | Assignment / annotation | Updates directory from OUTPUT / name. | Evaluated in run_test; state changes may affect later calls. | directory |
| 692 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 693 | directory.mkdir( | Function or method call | Applies directory.mkdir to the configured arguments. | Runs when run_test reaches the expression. | directory.mkdir |
| 694 | parents=True, | Statement / continuation | Contributes parents=True, to the surrounding expression, declaration or configuration. | Interpreted in run_test; effects depend on adjacent lines. | Enclosing construct |
| 695 | exist_ok=False, | Statement / continuation | Contributes exist_ok=False, to the surrounding expression, declaration or configuration. | Interpreted in run_test; effects depend on adjacent lines. | Enclosing construct |
| 696 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 697 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 698 | if combined: | Conditional | Checks combined. | Only the matching branch executes in run_test. | Branch body |
| 699 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 700 | launch_file = ( | Assignment / annotation | Updates launch_file from 'combined_perception.launch.py'. | Evaluated in run_test; state changes may affect later calls. | launch_file |
| 701 | "combined_perception.launch.py" | Statement / continuation | Contributes "combined_perception.launch.py" to the surrounding expression, declaration or configuration. | Interpreted in run_test; effects depend on adjacent lines. | Enclosing construct |
| 702 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 703 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 704 | camera_source = ( | Assignment / annotation | Updates camera_source from Path.home() / 'booster_t2_validation/yolo/combined_fixtures'. | Evaluated in run_test; state changes may affect later calls. | camera_source |
| 705 | Path.home() | Function or method call | Applies Path.home to the configured arguments. | Runs when run_test reaches the expression. | Path.home |
| 706 | / "booster_t2_validation/yolo/combined_fixtures" | Statement / continuation | Contributes / "booster_t2_validation/yolo/combined_fixtures" to the surrounding expression, declaration or configuration. | Interpreted in run_test; effects depend on adjacent lines. | Enclosing construct |
| 707 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 708 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 709 | camera_mode = "sequence" | Assignment / annotation | Updates camera_mode from 'sequence'. | Evaluated in run_test; state changes may affect later calls. | camera_mode |
| 710 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 711 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in run_test; effects depend on adjacent lines. | Enclosing construct |
| 712 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 713 | launch_file = ( | Assignment / annotation | Updates launch_file from 'yolo_perception.launch.py'. | Evaluated in run_test; state changes may affect later calls. | launch_file |
| 714 | "yolo_perception.launch.py" | Statement / continuation | Contributes "yolo_perception.launch.py" to the surrounding expression, declaration or configuration. | Interpreted in run_test; effects depend on adjacent lines. | Enclosing construct |
| 715 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 716 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 717 | camera_source = ( | Assignment / annotation | Updates camera_source from ROOT / 'ros2_ws/src/booster_t2_perception/offline_pkg/06_TEST_IMAGES/yolo' / 'yolo_02_bus.jpg'. | Evaluated in run_test; state changes may affect later calls. | camera_source |
| 718 | ROOT | Statement / continuation | Contributes ROOT to the surrounding expression, declaration or configuration. | Interpreted in run_test; effects depend on adjacent lines. | Enclosing construct |
| 719 | / "ros2_ws/src/booster_t2_perception/offline_pkg/06_TEST_IMAGES/yolo" | Statement / continuation | Contributes / "ros2_ws/src/booster_t2_perception/offline_pkg/06_TEST_IMAGES/yolo" to the surrounding expression, declaration or configuration. | Interpreted in run_test; effects depend on adjacent lines. | Enclosing construct |
| 720 | / "yolo_02_bus.jpg" | Statement / continuation | Contributes / "yolo_02_bus.jpg" to the surrounding expression, declaration or configuration. | Interpreted in run_test; effects depend on adjacent lines. | Enclosing construct |
| 721 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 722 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 723 | camera_mode = "image" | Assignment / annotation | Updates camera_mode from 'image'. | Evaluated in run_test; state changes may affect later calls. | camera_mode |
| 724 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 725 | command = [ | Assignment / annotation | Updates command from ['ros2', 'launch', 'booster_t2_perception', launch_file, f'camera_mode:={camera_mode}', f'camera_source:={camera_source}', 'device:=cuda:0', f'model_path:={ROO…. | Evaluated in run_test; state changes may affect later calls. | command |
| 726 | "ros2", | Statement / continuation | Contributes "ros2", to the surrounding expression, declaration or configuration. | Interpreted in run_test; effects depend on adjacent lines. | Enclosing construct |
| 727 | "launch", | Statement / continuation | Contributes "launch", to the surrounding expression, declaration or configuration. | Interpreted in run_test; effects depend on adjacent lines. | Enclosing construct |
| 728 | "booster_t2_perception", | Statement / continuation | Contributes "booster_t2_perception", to the surrounding expression, declaration or configuration. | Interpreted in run_test; effects depend on adjacent lines. | Enclosing construct |
| 729 | launch_file, | Statement / continuation | Contributes launch_file, to the surrounding expression, declaration or configuration. | Interpreted in run_test; effects depend on adjacent lines. | Enclosing construct |
| 730 | f"camera_mode:={camera_mode}", | Statement / continuation | Contributes f"camera_mode:={camera_mode}", to the surrounding expression, declaration or configuration. | Interpreted in run_test; effects depend on adjacent lines. | Enclosing construct |
| 731 | f"camera_source:={camera_source}", | Statement / continuation | Contributes f"camera_source:={camera_source}", to the surrounding expression, declaration or configuration. | Interpreted in run_test; effects depend on adjacent lines. | Enclosing construct |
| 732 | "device:=cuda:0", | Statement / continuation | Contributes "device:=cuda:0", to the surrounding expression, declaration or configuration. | Interpreted in run_test; effects depend on adjacent lines. | Enclosing construct |
| 733 | f"model_path:={ROOT / 'ros2_ws/src/booster_t2_perception/offline_pkg/05_MODELS/yolov8n.pt'}", | Statement / continuation | Contributes f"model_path:={ROOT / 'ros2_ws/src/booster_t2_perception/offline_pkg/05_MODELS/yolov8n.pt'}", to the surrounding expression, declaration or configuration. | Interpreted in run_test; effects depend on adjacent lines. | Enclosing construct |
| 734 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 735 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 736 | log_path = directory / "launch.log" | Assignment / annotation | Updates log_path from directory / 'launch.log'. | Evaluated in run_test; state changes may affect later calls. | log_path |
| 737 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 738 | process = None | Assignment / annotation | Updates process from None. | Evaluated in run_test; state changes may affect later calls. | process |
| 739 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 740 | node = None | Assignment / annotation | Updates node from None. | Evaluated in run_test; state changes may affect later calls. | node |
| 741 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 742 | summary = {"status": "FAIL"} | Assignment / annotation | Updates summary from {'status': 'FAIL'}. | Evaluated in run_test; state changes may affect later calls. | summary |
| 743 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 744 | shutdown_ok = False | Assignment / annotation | Updates shutdown_ok from False. | Evaluated in run_test; state changes may affect later calls. | shutdown_ok |
| 745 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 746 | print("\\n========================================") | Function or method call | Applies print to '\\n========================================'. | Runs when run_test reaches the expression. | print |
| 747 | print("TEST:", name) | Function or method call | Applies print to 'TEST:', name. | Runs when run_test reaches the expression. | print |
| 748 | print("========================================") | Function or method call | Applies print to '========================================'. | Runs when run_test reaches the expression. | print |
| 749 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 750 | with log_path.open("w") as log: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 751 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 752 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in run_test; effects depend on adjacent lines. | Enclosing construct |
| 753 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 754 | process = subprocess.Popen( | API call | Invokes subprocess.Popen with the resolved arguments. | command, cwd=ROOT, stdout=log, stderr=subprocess.STDOUT, start_new_session=True. Runs in run_test. | subprocess.Popen |
| 755 | command, | Statement / continuation | Contributes command, to the surrounding expression, declaration or configuration. | Interpreted in run_test; effects depend on adjacent lines. | Enclosing construct |
| 756 | cwd=ROOT, | Statement / continuation | Contributes cwd=ROOT, to the surrounding expression, declaration or configuration. | Interpreted in run_test; effects depend on adjacent lines. | Enclosing construct |
| 757 | stdout=log, | Statement / continuation | Contributes stdout=log, to the surrounding expression, declaration or configuration. | Interpreted in run_test; effects depend on adjacent lines. | Enclosing construct |
| 758 | stderr=subprocess.STDOUT, | Statement / continuation | Contributes stderr=subprocess.STDOUT, to the surrounding expression, declaration or configuration. | Interpreted in run_test; effects depend on adjacent lines. | Enclosing construct |
| 759 | start_new_session=True, | Statement / continuation | Contributes start_new_session=True, to the surrounding expression, declaration or configuration. | Interpreted in run_test; effects depend on adjacent lines. | Enclosing construct |
| 760 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 761 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 762 | node = ProductionValidator(combined) | Assignment / annotation | Updates node from ProductionValidator(combined). | Evaluated in run_test; state changes may affect later calls. | node |
| 763 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 764 | print("Waiting for production topics") | Function or method call | Applies print to 'Waiting for production topics'. | Runs when run_test reaches the expression. | print |
| 765 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 766 | deadline = time.monotonic() + 90.0 | Assignment / annotation | Updates deadline from time.monotonic() + 90.0. | Evaluated in run_test; state changes may affect later calls. | deadline |
| 767 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 768 | while not node.ready(): | Conditional loop | Repeats while not node.ready() is true. | Runs until the guard changes or control exits. | Loop body |
| 769 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 770 | if process.poll() is not None: | Conditional | Checks process.poll() is not None. | Only the matching branch executes in run_test. | Branch body |
| 771 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 772 | raise RuntimeError( | Exception | Raises RuntimeError('Launch exited during startup'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 773 | "Launch exited during startup" | Statement / continuation | Contributes "Launch exited during startup" to the surrounding expression, declaration or configuration. | Interpreted in run_test; effects depend on adjacent lines. | Enclosing construct |
| 774 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 775 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 776 | if time.monotonic() &gt;= deadline: | Conditional | Checks time.monotonic() &gt;= deadline. | Only the matching branch executes in run_test. | Branch body |
| 777 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 778 | raise TimeoutError( | Exception | Raises TimeoutError('Production startup timed out'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 779 | "Production startup timed out" | Statement / continuation | Contributes "Production startup timed out" to the surrounding expression, declaration or configuration. | Interpreted in run_test; effects depend on adjacent lines. | Enclosing construct |
| 780 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 781 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 782 | rclpy.spin_once( | API call | Invokes rclpy.spin_once with the resolved arguments. | node, timeout_sec=0.1. Runs in run_test. | rclpy.spin_once |
| 783 | node, | Statement / continuation | Contributes node, to the surrounding expression, declaration or configuration. | Interpreted in run_test; effects depend on adjacent lines. | Enclosing construct |
| 784 | timeout_sec=0.1, | Statement / continuation | Contributes timeout_sec=0.1, to the surrounding expression, declaration or configuration. | Interpreted in run_test; effects depend on adjacent lines. | Enclosing construct |
| 785 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 786 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 787 | print("[PASS] All required topics ready") | Function or method call | Applies print to '[PASS] All required topics ready'. | Runs when run_test reaches the expression. | print |
| 788 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 789 | node.begin_measurement() | Function or method call | Applies node.begin_measurement to the configured arguments. | Runs when run_test reaches the expression. | node.begin_measurement |
| 790 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 791 | start = time.monotonic() | Assignment / annotation | Updates start from time.monotonic(). | Evaluated in run_test; state changes may affect later calls. | start |
| 792 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 793 | last_print = start | Assignment / annotation | Updates last_print from start. | Evaluated in run_test; state changes may affect later calls. | last_print |
| 794 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 795 | while ( | Conditional loop | Repeats while time.monotonic() - start &lt; duration is true. | Runs until the guard changes or control exits. | Loop body |
| 796 | time.monotonic() - start | Function or method call | Applies time.monotonic to the configured arguments. | Runs when run_test reaches the expression. | time.monotonic |
| 797 | &lt; duration | Statement / continuation | Contributes &lt; duration to the surrounding expression, declaration or configuration. | Interpreted in run_test; effects depend on adjacent lines. | Enclosing construct |
| 798 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in run_test; effects depend on adjacent lines. | Enclosing construct |
| 799 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 800 | if process.poll() is not None: | Conditional | Checks process.poll() is not None. | Only the matching branch executes in run_test. | Branch body |
| 801 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 802 | raise RuntimeError( | Exception | Raises RuntimeError('Launch exited during measurement'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 803 | "Launch exited during measurement" | Statement / continuation | Contributes "Launch exited during measurement" to the surrounding expression, declaration or configuration. | Interpreted in run_test; effects depend on adjacent lines. | Enclosing construct |
| 804 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 805 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 806 | rclpy.spin_once( | API call | Invokes rclpy.spin_once with the resolved arguments. | node, timeout_sec=0.1. Runs in run_test. | rclpy.spin_once |
| 807 | node, | Statement / continuation | Contributes node, to the surrounding expression, declaration or configuration. | Interpreted in run_test; effects depend on adjacent lines. | Enclosing construct |
| 808 | timeout_sec=0.1, | Statement / continuation | Contributes timeout_sec=0.1, to the surrounding expression, declaration or configuration. | Interpreted in run_test; effects depend on adjacent lines. | Enclosing construct |
| 809 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 810 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 811 | now = time.monotonic() | Assignment / annotation | Updates now from time.monotonic(). | Evaluated in run_test; state changes may affect later calls. | now |
| 812 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 813 | if now - last_print &gt;= 5.0: | Conditional | Checks now - last_print &gt;= 5.0. | Only the matching branch executes in run_test. | Branch body |
| 814 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 815 | print( | Function or method call | Applies print to f'Elapsed: {now - start:.1f}s \| Counts: {dict(node.counts)}'. | Runs when run_test reaches the expression. | print |
| 816 | f"Elapsed: {now-start:.1f}s \| " | Statement / continuation | Contributes f"Elapsed: {now-start:.1f}s \| " to the surrounding expression, declaration or configuration. | Interpreted in run_test; effects depend on adjacent lines. | Enclosing construct |
| 817 | f"Counts: {dict(node.counts)}", | Function or method call | Applies dict to node.counts. | Runs when run_test reaches the expression. | dict |
| 818 | flush=True, | Statement / continuation | Contributes flush=True, to the surrounding expression, declaration or configuration. | Interpreted in run_test; effects depend on adjacent lines. | Enclosing construct |
| 819 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 820 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 821 | last_print = now | Assignment / annotation | Updates last_print from now. | Evaluated in run_test; state changes may affect later calls. | last_print |
| 822 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 823 | elapsed = time.monotonic() - start | Assignment / annotation | Updates elapsed from time.monotonic() - start. | Evaluated in run_test; state changes may affect later calls. | elapsed |
| 824 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 825 | node.measuring = False | Assignment / annotation | Updates node.measuring from False. | Evaluated in run_test; state changes may affect later calls. | node.measuring |
| 826 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 827 | summary = node.report( | Assignment / annotation | Updates summary from node.report(elapsed, directory). | Evaluated in run_test; state changes may affect later calls. | summary |
| 828 | elapsed, | Statement / continuation | Contributes elapsed, to the surrounding expression, declaration or configuration. | Interpreted in run_test; effects depend on adjacent lines. | Enclosing construct |
| 829 | directory, | Statement / continuation | Contributes directory, to the surrounding expression, declaration or configuration. | Interpreted in run_test; effects depend on adjacent lines. | Enclosing construct |
| 830 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 831 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 832 | except Exception as error: | Statement / continuation | Contributes except Exception as error: to the surrounding expression, declaration or configuration. | Interpreted in run_test; effects depend on adjacent lines. | Enclosing construct |
| 833 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 834 | print(f"[FAIL] {error!r}") | Function or method call | Applies print to f'[FAIL] {error!r}'. | Runs when run_test reaches the expression. | print |
| 835 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 836 | summary["error"] = repr(error) | Assignment / annotation | Updates summary['error'] from repr(error). | Evaluated in run_test; state changes may affect later calls. | summary['error'] |
| 837 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 838 | finally: | Statement / continuation | Contributes finally: to the surrounding expression, declaration or configuration. | Interpreted in run_test; effects depend on adjacent lines. | Enclosing construct |
| 839 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 840 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in run_test; effects depend on adjacent lines. | Enclosing construct |
| 841 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 842 | if node is not None: | Conditional | Checks node is not None. | Only the matching branch executes in run_test. | Branch body |
| 843 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 844 | node.destroy_node() | Function or method call | Applies node.destroy_node to the configured arguments. | Runs when run_test reaches the expression. | node.destroy_node |
| 845 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 846 | finally: | Statement / continuation | Contributes finally: to the surrounding expression, declaration or configuration. | Interpreted in run_test; effects depend on adjacent lines. | Enclosing construct |
| 847 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 848 | if process is not None: | Conditional | Checks process is not None. | Only the matching branch executes in run_test. | Branch body |
| 849 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 850 | shutdown_ok = stop_launch( | Assignment / annotation | Updates shutdown_ok from stop_launch(process). | Evaluated in run_test; state changes may affect later calls. | shutdown_ok |
| 851 | process | Statement / continuation | Contributes process to the surrounding expression, declaration or configuration. | Interpreted in run_test; effects depend on adjacent lines. | Enclosing construct |
| 852 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 853 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 854 | log_text = log_path.read_text( | API call | Invokes log_path.read_text with the resolved arguments. | encoding='utf-8', errors='replace'. Runs in run_test. | log_path.read_text |
| 855 | encoding="utf-8", | Statement / continuation | Contributes encoding="utf-8", to the surrounding expression, declaration or configuration. | Interpreted in run_test; effects depend on adjacent lines. | Enclosing construct |
| 856 | errors="replace", | Statement / continuation | Contributes errors="replace", to the surrounding expression, declaration or configuration. | Interpreted in run_test; effects depend on adjacent lines. | Enclosing construct |
| 857 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 858 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 859 | log_ok = ( | Assignment / annotation | Updates log_ok from 'process has died' not in log_text and 'YOLO initialization failed' not in log_text and ('YOLO frame failed' not in log_text) and ('Annotation failed' not in l…. | Evaluated in run_test; state changes may affect later calls. | log_ok |
| 860 | "process has died" not in log_text | Statement / continuation | Contributes "process has died" not in log_text to the surrounding expression, declaration or configuration. | Interpreted in run_test; effects depend on adjacent lines. | Enclosing construct |
| 861 | and "YOLO initialization failed" not in log_text | Statement / continuation | Contributes and "YOLO initialization failed" not in log_text to the surrounding expression, declaration or configuration. | Interpreted in run_test; effects depend on adjacent lines. | Enclosing construct |
| 862 | and "YOLO frame failed" not in log_text | Statement / continuation | Contributes and "YOLO frame failed" not in log_text to the surrounding expression, declaration or configuration. | Interpreted in run_test; effects depend on adjacent lines. | Enclosing construct |
| 863 | and "Annotation failed" not in log_text | Statement / continuation | Contributes and "Annotation failed" not in log_text to the surrounding expression, declaration or configuration. | Interpreted in run_test; effects depend on adjacent lines. | Enclosing construct |
| 864 | and "[PASS] YOLO worker stopped" in log_text | Statement / continuation | Contributes and "[PASS] YOLO worker stopped" in log_text to the surrounding expression, declaration or configuration. | Interpreted in run_test; effects depend on adjacent lines. | Enclosing construct |
| 865 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 866 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 867 | summary["clean_shutdown"] = shutdown_ok | Assignment / annotation | Updates summary['clean_shutdown'] from shutdown_ok. | Evaluated in run_test; state changes may affect later calls. | summary['clean_shutdown'] |
| 868 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 869 | summary["launch_log_check"] = log_ok | Assignment / annotation | Updates summary['launch_log_check'] from log_ok. | Evaluated in run_test; state changes may affect later calls. | summary['launch_log_check'] |
| 870 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 871 | if not shutdown_ok or not log_ok: | Conditional | Checks not shutdown_ok or not log_ok. | Only the matching branch executes in run_test. | Branch body |
| 872 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 873 | summary["status"] = "FAIL" | Assignment / annotation | Updates summary['status'] from 'FAIL'. | Evaluated in run_test; state changes may affect later calls. | summary['status'] |
| 874 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 875 | (directory / "summary.json").write_text( | Function or method call | Applies (directory / 'summary.json').write_text to json.dumps(summary, indent=2, ensure_ascii=False, allow_nan=False) + '\\n'. | Runs when run_test reaches the expression. | (directory / 'summary.json').write_text |
| 876 | json.dumps( | Function or method call | Applies json.dumps to summary. | Runs when run_test reaches the expression. | json.dumps |
| 877 | summary, | Statement / continuation | Contributes summary, to the surrounding expression, declaration or configuration. | Interpreted in run_test; effects depend on adjacent lines. | Enclosing construct |
| 878 | indent=2, | Statement / continuation | Contributes indent=2, to the surrounding expression, declaration or configuration. | Interpreted in run_test; effects depend on adjacent lines. | Enclosing construct |
| 879 | ensure_ascii=False, | Statement / continuation | Contributes ensure_ascii=False, to the surrounding expression, declaration or configuration. | Interpreted in run_test; effects depend on adjacent lines. | Enclosing construct |
| 880 | allow_nan=False, | Statement / continuation | Contributes allow_nan=False, to the surrounding expression, declaration or configuration. | Interpreted in run_test; effects depend on adjacent lines. | Enclosing construct |
| 881 | ) + "\\n", | Statement / continuation | Contributes ) + "\\n", to the surrounding expression, declaration or configuration. | Interpreted in run_test; effects depend on adjacent lines. | Enclosing construct |
| 882 | encoding="utf-8", | Statement / continuation | Contributes encoding="utf-8", to the surrounding expression, declaration or configuration. | Interpreted in run_test; effects depend on adjacent lines. | Enclosing construct |
| 883 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 884 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 885 | print( | Function or method call | Applies print to f'[{summary['status']}] {name}'. | Runs when run_test reaches the expression. | print |
| 886 | f"[{summary['status']}] {name}" | Statement / continuation | Contributes f"[{summary['status']}] {name}" to the surrounding expression, declaration or configuration. | Interpreted in run_test; effects depend on adjacent lines. | Enclosing construct |
| 887 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 888 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 889 | return summary | Return | Exits with summary. | Control and any result return to the caller. | Caller |
| 890 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 891 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 892 | def main(): | Function definition | Binds main with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | main |
| 893 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 894 | interfaces = { | Assignment / annotation | Updates interfaces from {name for _, name in socket.if_nameindex()}. | Evaluated in main; state changes may affect later calls. | interfaces |
| 895 | name | Statement / continuation | Contributes name to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 896 | for _, name in socket.if_nameindex() | Function or method call | Applies socket.if_nameindex to the configured arguments. | Runs when main reaches the expression. | socket.if_nameindex |
| 897 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 898 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 899 | assert interfaces == {"lo"}, interfaces | Assertion | Checks interfaces == {'lo'}. | Raises AssertionError on false when assertions are enabled. | Test/caller |
| 900 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 901 | print("[PASS] Strict network isolation") | Function or method call | Applies print to '[PASS] Strict network isolation'. | Runs when main reaches the expression. | print |
| 902 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 903 | OUTPUT.mkdir( | Function or method call | Applies OUTPUT.mkdir to the configured arguments. | Runs when main reaches the expression. | OUTPUT.mkdir |
| 904 | parents=True, | Statement / continuation | Contributes parents=True, to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 905 | exist_ok=False, | Statement / continuation | Contributes exist_ok=False, to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 906 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 907 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 908 | results = {} | Assignment / annotation | Updates results from {}. | Evaluated in main; state changes may affect later calls. | results |
| 909 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 910 | rclpy.init() | Function or method call | Applies rclpy.init to the configured arguments. | Runs when main reaches the expression. | rclpy.init |
| 911 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 912 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 913 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 914 | results["yolo_only"] = run_test( | Assignment / annotation | Updates results['yolo_only'] from run_test('yolo_only', combined=False, duration=20.0). | Evaluated in main; state changes may affect later calls. | results['yolo_only'] |
| 915 | "yolo_only", | Statement / continuation | Contributes "yolo_only", to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 916 | combined=False, | Statement / continuation | Contributes combined=False, to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 917 | duration=20.0, | Statement / continuation | Contributes duration=20.0, to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 918 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 919 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 920 | if ( | Conditional | Checks results['yolo_only']['status'] == 'PASS'. | Only the matching branch executes in main. | Branch body |
| 921 | results["yolo_only"]["status"] | Statement / continuation | Contributes results["yolo_only"]["status"] to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 922 | == "PASS" | Statement / continuation | Contributes == "PASS" to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 923 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 924 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 925 | results["combined"] = run_test( | Assignment / annotation | Updates results['combined'] from run_test('combined', combined=True, duration=30.0). | Evaluated in main; state changes may affect later calls. | results['combined'] |
| 926 | "combined", | Statement / continuation | Contributes "combined", to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 927 | combined=True, | Statement / continuation | Contributes combined=True, to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 928 | duration=30.0, | Statement / continuation | Contributes duration=30.0, to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 929 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 930 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 931 | finally: | Statement / continuation | Contributes finally: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 932 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 933 | if rclpy.ok(): | Conditional | Checks rclpy.ok(). | Only the matching branch executes in main. | Branch body |
| 934 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 935 | rclpy.shutdown() | Function or method call | Applies rclpy.shutdown to the configured arguments. | Runs when main reaches the expression. | rclpy.shutdown |
| 936 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 937 | success = ( | Assignment / annotation | Updates success from len(results) == 2 and all((item['status'] == 'PASS' for item in results.values())). | Evaluated in main; state changes may affect later calls. | success |
| 938 | len(results) == 2 | Function or method call | Applies len to results. | Runs when main reaches the expression. | len |
| 939 | and all( | Function or method call | Applies all to (item['status'] == 'PASS' for item in results.values()). | Runs when main reaches the expression. | all |
| 940 | item["status"] == "PASS" | Statement / continuation | Contributes item["status"] == "PASS" to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 941 | for item in results.values() | Function or method call | Applies results.values to the configured arguments. | Runs when main reaches the expression. | results.values |
| 942 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 943 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 944 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 945 | summary = { | Assignment / annotation | Updates summary from {'status': 'PASS' if success else 'FAIL', 'network_isolated': True, 'tests': results}. | Evaluated in main; state changes may affect later calls. | summary |
| 946 | "status": "PASS" if success else "FAIL", | Statement / continuation | Contributes "status": "PASS" if success else "FAIL", to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 947 | "network_isolated": True, | Statement / continuation | Contributes "network_isolated": True, to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 948 | "tests": results, | Statement / continuation | Contributes "tests": results, to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 949 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 950 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 951 | (OUTPUT / "summary.json").write_text( | Function or method call | Applies (OUTPUT / 'summary.json').write_text to json.dumps(summary, indent=2, ensure_ascii=False, allow_nan=False) + '\\n'. | Runs when main reaches the expression. | (OUTPUT / 'summary.json').write_text |
| 952 | json.dumps( | Function or method call | Applies json.dumps to summary. | Runs when main reaches the expression. | json.dumps |
| 953 | summary, | Statement / continuation | Contributes summary, to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 954 | indent=2, | Statement / continuation | Contributes indent=2, to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 955 | ensure_ascii=False, | Statement / continuation | Contributes ensure_ascii=False, to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 956 | allow_nan=False, | Statement / continuation | Contributes allow_nan=False, to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 957 | ) + "\\n", | Statement / continuation | Contributes ) + "\\n", to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 958 | encoding="utf-8", | Statement / continuation | Contributes encoding="utf-8", to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 959 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 960 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 961 | lines = [ | Assignment / annotation | Updates lines from ['# Production Perception Verification', '', f'- Status: {summary['status']}', '- Network: strictly isolated', '', '\| Test \| Status \| Camera Hz \| YOLO Hz \| OCR…. | Evaluated in main; state changes may affect later calls. | lines |
| 962 | "# Production Perception Verification", | Statement / continuation | Contributes "# Production Perception Verification", to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 963 | "", | Statement / continuation | Contributes "", to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 964 | f"- Status: {summary['status']}", | Statement / continuation | Contributes f"- Status: {summary['status']}", to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 965 | "- Network: strictly isolated", | Statement / continuation | Contributes "- Network: strictly isolated", to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 966 | "", | Statement / continuation | Contributes "", to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 967 | "\| Test \| Status \| Camera Hz \| YOLO Hz \| OCR Hz \|", | Statement / continuation | Contributes "\| Test \| Status \| Camera Hz \| YOLO Hz \| OCR Hz \|", to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 968 | "\|---\|---\|---:\|---:\|---:\|", | Statement / continuation | Contributes "\|---\|---\|---:\|---:\|---:\|", to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 969 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 970 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 971 | for name, result in results.items(): | Iteration | Binds (name, result) for members of results.items(). | Repeats the enclosed operations in main. | Loop body |
| 972 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 973 | rates = result.get("rates_hz", {}) | Assignment / annotation | Updates rates from result.get('rates_hz', {}). | Evaluated in main; state changes may affect later calls. | rates |
| 974 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 975 | lines.append( | Function or method call | Applies lines.append to f'\| {name} \| {result['status']} \| {rates.get('camera', 0):.2f} \| {rates.get('yolo_results', 0):.2f} \| {rates.get('ocr_results', 0):.2f} \|'. | Runs when main reaches the expression. | lines.append |
| 976 | f"\| {name} " | Statement / continuation | Contributes f"\| {name} " to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 977 | f"\| {result['status']} " | Statement / continuation | Contributes f"\| {result['status']} " to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 978 | f"\| {rates.get('camera', 0):.2f} " | Function or method call | Applies rates.get to 'camera', 0. | Runs when main reaches the expression. | rates.get |
| 979 | f"\| {rates.get('yolo_results', 0):.2f} " | Function or method call | Applies rates.get to 'yolo_results', 0. | Runs when main reaches the expression. | rates.get |
| 980 | f"\| {rates.get('ocr_results', 0):.2f} \|" | Function or method call | Applies rates.get to 'ocr_results', 0. | Runs when main reaches the expression. | rates.get |
| 981 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 982 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 983 | (OUTPUT / "SUMMARY.md").write_text( | Function or method call | Applies (OUTPUT / 'SUMMARY.md').write_text to '\\n'.join(lines) + '\\n'. | Runs when main reaches the expression. | (OUTPUT / 'SUMMARY.md').write_text |
| 984 | "\\n".join(lines) + "\\n", | Function or method call | Applies '\\n'.join to lines. | Runs when main reaches the expression. | '\\n'.join |
| 985 | encoding="utf-8", | Statement / continuation | Contributes encoding="utf-8", to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 986 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 987 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 988 | print("\\n========================================") | Function or method call | Applies print to '\\n========================================'. | Runs when main reaches the expression. | print |
| 989 | print(" FINAL PRODUCTION VERIFICATION") | Function or method call | Applies print to ' FINAL PRODUCTION VERIFICATION'. | Runs when main reaches the expression. | print |
| 990 | print("========================================") | Function or method call | Applies print to '========================================'. | Runs when main reaches the expression. | print |
| 991 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 992 | for name, result in results.items(): | Iteration | Binds (name, result) for members of results.items(). | Repeats the enclosed operations in main. | Loop body |
| 993 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 994 | print(name, ":", result["status"]) | Function or method call | Applies print to name, ':', result['status']. | Runs when main reaches the expression. | print |
| 995 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 996 | print("Reports:", OUTPUT) | Function or method call | Applies print to 'Reports:', OUTPUT. | Runs when main reaches the expression. | print |
| 997 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 998 | print( | Function or method call | Applies print to '[PASS] PRODUCTION PERCEPTION VERIFICATION' if success else '[FAIL] PRODUCTION PERCEPTION VERIFICATION'. | Runs when main reaches the expression. | print |
| 999 | "[PASS] PRODUCTION PERCEPTION VERIFICATION" | Statement / continuation | Contributes "[PASS] PRODUCTION PERCEPTION VERIFICATION" to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 1000 | if success | Statement / continuation | Contributes if success to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 1001 | else "[FAIL] PRODUCTION PERCEPTION VERIFICATION" | Statement / continuation | Contributes else "[FAIL] PRODUCTION PERCEPTION VERIFICATION" to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 1002 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1003 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1004 | return 0 if success else 1 | Return | Exits with 0 if success else 1. | Control and any result return to the caller. | Caller |
| 1005 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1006 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1007 | if __name__ == "__main__": | Conditional | Checks __name__ == '__main__'. | Only the matching branch executes in module / file scope. | Branch body |
| 1008 | raise SystemExit(main()) | Exception | Raises SystemExit(main()). | Unwinds until a compatible handler catches it. | Exception handlers |


### Source group tools

<a id="f-98ede6c17422d9"></a>

#### 10.1166 Booster_T2/tools/booster_action_sequence.cpp

- Package and format — · cpp · mode depends on caller. 71 lines.
- Role booster action sequence — Project utility, simulated runtime, deployment or SDK inspection/motion probe.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/action_sequence_executor.hpp](part_074.md#f-1572ee944bd55d), [Booster_T2/include/booster_t2/action_sequence_formatter.hpp](part_074.md#f-f2beaad711a6ad), [Booster_T2/include/booster_t2/mock_action_sequence_backend.hpp](part_075.md#f-5a974703225b92).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <iostream>
    2  #include <string>
    3  
    4  #include "booster_t2/action_sequence_executor.hpp"
    5  #include "booster_t2/action_sequence_formatter.hpp"
    6  #include "booster_t2/mock_action_sequence_backend.hpp"
    7  
    8  int main(int argc, char** argv)
    9  {
   10      bool json = false;
   11  
   12      for (int i = 1; i < argc; ++i)
   13      {
   14          if (
   15              std::string(argv[i]) ==
   16              "--json")
   17          {
   18              json = true;
   19          }
   20      }
   21  
   22      auto sequence =
   23          booster_t2::
   24              makeDemoActionSequence();
   25  
   26      booster_t2::ActionValidationRequest request;
   27  
   28      request.hardware_enabled = true;
   29      request.commands_enabled = true;
   30      request.explicit_execute = true;
   31  
   32      request.service_available = true;
   33  
   34      request.mode_known = true;
   35      request.mode_acceptable = true;
   36  
   37      request.artifact_available = true;
   38      request.trajectory_id_available = true;
   39      request.configuration_verified = true;
   40  
   41      booster_t2::MockActionSequenceBackend backend;
   42      booster_t2::ActionSequenceExecutor executor;
   43  
   44      const auto result =
   45          executor.execute(
   46              sequence,
   47              request,
   48              backend);
   49  
   50      booster_t2::ActionSequenceFormatter formatter;
   51  
   52      if (json)
   53      {
   54          std::cout
   55              << formatter.toJson(result)
   56              << std::endl;
   57      }
   58      else
   59      {
   60          std::cout
   61              << formatter.toText(result);
   62      }
   63  
   64      return
   65          result.status ==
   66                  booster_t2::
   67                      ActionSequenceStatus::
   68                          COMPLETED
   69              ? 0
   70              : 1;
   71  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | #include "booster_t2/action_sequence_executor.hpp" | Preprocessor directive | Applies #include "booster_t2/action_sequence_executor.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include "booster_t2/action_sequence_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/action_sequence_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 | #include "booster_t2/mock_action_sequence_backend.hpp" | Preprocessor directive | Applies #include "booster_t2/mock_action_sequence_backend.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | int main(int argc, char** argv) | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | bool json = false; | Assignment / declaration | Sets or initializes state with bool json = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | for (int i = 1; i &lt; argc; ++i) | Branch, loop or handler | Controls the following block with for (int i = 1; i &lt; argc; ++i). | Can change which calls and state updates execute. | Enclosing implementation |
| 13 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 14 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 15 | std::string(argv[i]) == | Call, signature or argument list | Uses std::string in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::string |
| 16 | "--json") | Statement / continuation | Contributes "--json") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 | json = true; | Assignment / declaration | Sets or initializes state with json = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 19 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | auto sequence = | Statement / continuation | Contributes auto sequence = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | booster_t2:: | Statement / continuation | Contributes booster_t2:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | makeDemoActionSequence(); | Call, signature or argument list | Uses makeDemoActionSequence in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | makeDemoActionSequence |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | booster_t2::ActionValidationRequest request; | Statement / continuation | Contributes booster_t2::ActionValidationRequest request; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | request.hardware_enabled = true; | Assignment / declaration | Sets or initializes state with request.hardware_enabled = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 29 | request.commands_enabled = true; | Assignment / declaration | Sets or initializes state with request.commands_enabled = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 30 | request.explicit_execute = true; | Assignment / declaration | Sets or initializes state with request.explicit_execute = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | request.service_available = true; | Assignment / declaration | Sets or initializes state with request.service_available = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | request.mode_known = true; | Assignment / declaration | Sets or initializes state with request.mode_known = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 35 | request.mode_acceptable = true; | Assignment / declaration | Sets or initializes state with request.mode_acceptable = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | request.artifact_available = true; | Assignment / declaration | Sets or initializes state with request.artifact_available = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 38 | request.trajectory_id_available = true; | Assignment / declaration | Sets or initializes state with request.trajectory_id_available = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 39 | request.configuration_verified = true; | Assignment / declaration | Sets or initializes state with request.configuration_verified = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | booster_t2::MockActionSequenceBackend backend; | Statement / continuation | Contributes booster_t2::MockActionSequenceBackend backend; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | booster_t2::ActionSequenceExecutor executor; | Statement / continuation | Contributes booster_t2::ActionSequenceExecutor executor; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | const auto result = | Statement / continuation | Contributes const auto result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | executor.execute( | Call, signature or argument list | Uses executor.execute in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | executor.execute |
| 46 | sequence, | Statement / continuation | Contributes sequence, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | request, | Statement / continuation | Contributes request, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | backend); | Statement / continuation | Contributes backend); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | booster_t2::ActionSequenceFormatter formatter; | Statement / continuation | Contributes booster_t2::ActionSequenceFormatter formatter; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | if (json) | Branch, loop or handler | Controls the following block with if (json). | Can change which calls and state updates execute. | Enclosing implementation |
| 53 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 54 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | &lt;&lt; formatter.toJson(result) | Call, signature or argument list | Uses formatter.toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.toJson |
| 56 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 57 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 58 | else | Branch, loop or handler | Controls the following block with else. | Can change which calls and state updates execute. | Enclosing implementation |
| 59 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 60 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | &lt;&lt; formatter.toText(result); | Call, signature or argument list | Uses formatter.toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.toText |
| 62 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | return | Statement / continuation | Contributes return to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | result.status == | Statement / continuation | Contributes result.status == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 | booster_t2:: | Statement / continuation | Contributes booster_t2:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 | ActionSequenceStatus:: | Statement / continuation | Contributes ActionSequenceStatus:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | COMPLETED | Statement / continuation | Contributes COMPLETED to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | ? 0 | Statement / continuation | Contributes ? 0 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | : 1; | Statement / continuation | Contributes : 1; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-335185bc95ac0c"></a>

#### 10.1167 Booster_T2/tools/booster_action_validator.cpp

- Package and format — · cpp · mode depends on caller. 63 lines.
- Role booster action validator — Project utility, simulated runtime, deployment or SDK inspection/motion probe.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/action_validation_formatter.hpp](part_074.md#f-f92280cbe3eee7), [Booster_T2/include/booster_t2/action_validation_service.hpp](part_074.md#f-c82f54df7664e7).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <iostream>
    2  #include <string>
    3  
    4  #include "booster_t2/action_validation_formatter.hpp"
    5  #include "booster_t2/action_validation_service.hpp"
    6  
    7  int main(int argc, char** argv)
    8  {
    9      bool json = false;
   10  
   11      for (int i = 1; i < argc; ++i)
   12      {
   13          if (
   14              std::string(argv[i]) ==
   15              "--json")
   16          {
   17              json = true;
   18          }
   19      }
   20  
   21      booster_t2::ActionValidationRequest request;
   22  
   23      request.action =
   24          booster_t2::ExtendedAction::GET_UP_V1;
   25  
   26      request.hardware_enabled = true;
   27      request.commands_enabled = true;
   28      request.explicit_execute = true;
   29  
   30      request.service_available = true;
   31  
   32      request.mode_known = true;
   33      request.mode_acceptable = true;
   34  
   35      request.artifact_available = false;
   36      request.trajectory_id_available = false;
   37  
   38      request.configuration_verified = false;
   39  
   40      booster_t2::ActionValidationService service;
   41  
   42      const auto result =
   43          service.evaluate(request);
   44  
   45      booster_t2::ActionValidationFormatter formatter;
   46  
   47      if (json)
   48      {
   49          std::cout
   50              << formatter.toJson(result)
   51              << std::endl;
   52      }
   53      else
   54      {
   55          std::cout
   56              << formatter.toText(result);
   57      }
   58  
   59      return
   60          result.authorized
   61              ? 0
   62              : 1;
   63  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | #include "booster_t2/action_validation_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/action_validation_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include "booster_t2/action_validation_service.hpp" | Preprocessor directive | Applies #include "booster_t2/action_validation_service.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | int main(int argc, char** argv) | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | bool json = false; | Assignment / declaration | Sets or initializes state with bool json = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | for (int i = 1; i &lt; argc; ++i) | Branch, loop or handler | Controls the following block with for (int i = 1; i &lt; argc; ++i). | Can change which calls and state updates execute. | Enclosing implementation |
| 12 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 14 | std::string(argv[i]) == | Call, signature or argument list | Uses std::string in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::string |
| 15 | "--json") | Statement / continuation | Contributes "--json") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 17 | json = true; | Assignment / declaration | Sets or initializes state with json = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 18 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 19 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | booster_t2::ActionValidationRequest request; | Statement / continuation | Contributes booster_t2::ActionValidationRequest request; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | request.action = | Statement / continuation | Contributes request.action = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | booster_t2::ExtendedAction::GET_UP_V1; | Statement / continuation | Contributes booster_t2::ExtendedAction::GET_UP_V1; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | request.hardware_enabled = true; | Assignment / declaration | Sets or initializes state with request.hardware_enabled = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 27 | request.commands_enabled = true; | Assignment / declaration | Sets or initializes state with request.commands_enabled = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 28 | request.explicit_execute = true; | Assignment / declaration | Sets or initializes state with request.explicit_execute = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | request.service_available = true; | Assignment / declaration | Sets or initializes state with request.service_available = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | request.mode_known = true; | Assignment / declaration | Sets or initializes state with request.mode_known = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 33 | request.mode_acceptable = true; | Assignment / declaration | Sets or initializes state with request.mode_acceptable = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | request.artifact_available = false; | Assignment / declaration | Sets or initializes state with request.artifact_available = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 36 | request.trajectory_id_available = false; | Assignment / declaration | Sets or initializes state with request.trajectory_id_available = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | request.configuration_verified = false; | Assignment / declaration | Sets or initializes state with request.configuration_verified = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | booster_t2::ActionValidationService service; | Statement / continuation | Contributes booster_t2::ActionValidationService service; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | const auto result = | Statement / continuation | Contributes const auto result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | service.evaluate(request); | Call, signature or argument list | Uses service.evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.evaluate |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | booster_t2::ActionValidationFormatter formatter; | Statement / continuation | Contributes booster_t2::ActionValidationFormatter formatter; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | if (json) | Branch, loop or handler | Controls the following block with if (json). | Can change which calls and state updates execute. | Enclosing implementation |
| 48 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 49 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | &lt;&lt; formatter.toJson(result) | Call, signature or argument list | Uses formatter.toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.toJson |
| 51 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 52 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 53 | else | Branch, loop or handler | Controls the following block with else. | Can change which calls and state updates execute. | Enclosing implementation |
| 54 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 55 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | &lt;&lt; formatter.toText(result); | Call, signature or argument list | Uses formatter.toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.toText |
| 57 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | return | Statement / continuation | Contributes return to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | result.authorized | Statement / continuation | Contributes result.authorized to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | ? 0 | Statement / continuation | Contributes ? 0 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | : 1; | Statement / continuation | Contributes : 1; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-bec2c6847b67cd"></a>

#### 10.1168 Booster_T2/tools/booster_app.cpp

- Package and format — · cpp · mode depends on caller. 116 lines.
- Role booster app — Project utility, simulated runtime, deployment or SDK inspection/motion probe.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/application.hpp](part_074.md#f-c5b00b3181e157), [Booster_T2/include/booster_t2/config_loader.hpp](part_075.md#f-5bd36cbef09891).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <iostream>
    2  #include <string>
    3  
    4  #include "booster_t2/application.hpp"
    5  #include "booster_t2/config_loader.hpp"
    6  
    7  int main(int argc, char** argv)
    8  {
    9      if (argc < 2)
   10      {
   11          std::cerr
   12              << "Usage: "
   13              << argv[0]
   14              << " <mock|real-readonly|real-command>"
   15              << std::endl;
   16  
   17          return 1;
   18      }
   19  
   20      const auto profile =
   21          booster_t2::profileFromString(
   22              argv[1]);
   23  
   24      if (
   25          profile ==
   26          booster_t2::StartupProfile::UNKNOWN)
   27      {
   28          std::cerr
   29              << "Unknown profile: "
   30              << argv[1]
   31              << std::endl;
   32  
   33          return 1;
   34      }
   35  
   36      booster_t2::ConfigLoader loader;
   37  
   38      booster_t2::ProfileConfig config;
   39  
   40      std::string error;
   41  
   42      if (!loader.load(
   43              "../config/booster_profiles.conf",
   44              profile,
   45              config,
   46              error))
   47      {
   48          std::cerr
   49              << "configuration error: "
   50              << error
   51              << std::endl;
   52  
   53          return 1;
   54      }
   55  
   56      booster_t2::ApplicationFactory factory;
   57  
   58      auto app =
   59          factory.create(config);
   60  
   61      std::cout
   62          << "profile="
   63          << booster_t2::toString(app.profile)
   64          << std::endl;
   65  
   66      std::cout
   67          << "startup_status="
   68          << booster_t2::toString(app.status)
   69          << std::endl;
   70  
   71      std::cout
   72          << "message="
   73          << app.message
   74          << std::endl;
   75  
   76      std::cout
   77          << "robot_backend="
   78          << (app.robot ? "created" : "not-created")
   79          << std::endl;
   80  
   81      std::cout
   82          << "command_interface="
   83          << (app.command ? "available" : "not-available")
   84          << std::endl;
   85  
   86      if (app.command)
   87      {
   88          std::cout
   89              << "commands_enabled="
   90              << app.command->commandsEnabled()
   91              << std::endl;
   92      }
   93  
   94      /*
   95       * Exit codes:
   96       *
   97       * 0 = usable now
   98       * 2 = hardware pending
   99       * 3 = real command blocked
  100       */
  101  
  102      switch (app.status)
  103      {
  104          case booster_t2::StartupStatus::READY:
  105              return 0;
  106  
  107          case booster_t2::StartupStatus::HARDWARE_PENDING:
  108              return 2;
  109  
  110          case booster_t2::StartupStatus::COMMAND_PROFILE_BLOCKED:
  111              return 3;
  112  
  113          default:
  114              return 1;
  115      }
  116  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | #include "booster_t2/application.hpp" | Preprocessor directive | Applies #include "booster_t2/application.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include "booster_t2/config_loader.hpp" | Preprocessor directive | Applies #include "booster_t2/config_loader.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | int main(int argc, char** argv) | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | if (argc &lt; 2) | Branch, loop or handler | Controls the following block with if (argc &lt; 2). | Can change which calls and state updates execute. | Enclosing implementation |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | &lt;&lt; "Usage: " | JSX or markup | Contributes &lt;&lt; "Usage: " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 13 | &lt;&lt; argv[0] | JSX or markup | Contributes &lt;&lt; argv[0] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 14 | &lt;&lt; " &lt;mock\|real-readonly\|real-command&gt;" | JSX or markup | Contributes &lt;&lt; " &lt;mock\|real-readonly\|real-command&gt;" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 15 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 18 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | const auto profile = | Statement / continuation | Contributes const auto profile = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | booster_t2::profileFromString( | Call, signature or argument list | Uses booster_t2::profileFromString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | booster_t2::profileFromString |
| 22 | argv[1]); | Statement / continuation | Contributes argv[1]); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 25 | profile == | Statement / continuation | Contributes profile == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | booster_t2::StartupProfile::UNKNOWN) | Statement / continuation | Contributes booster_t2::StartupProfile::UNKNOWN) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 28 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | &lt;&lt; "Unknown profile: " | JSX or markup | Contributes &lt;&lt; "Unknown profile: " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 30 | &lt;&lt; argv[1] | JSX or markup | Contributes &lt;&lt; argv[1] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 31 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 34 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | booster_t2::ConfigLoader loader; | Statement / continuation | Contributes booster_t2::ConfigLoader loader; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | booster_t2::ProfileConfig config; | Statement / continuation | Contributes booster_t2::ProfileConfig config; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | std::string error; | Statement / continuation | Contributes std::string error; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | if (!loader.load( | Branch, loop or handler | Controls the following block with if (!loader.load(. | Can change which calls and state updates execute. | Enclosing implementation |
| 43 | "../config/booster_profiles.conf", | Statement / continuation | Contributes "../config/booster_profiles.conf", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | profile, | Statement / continuation | Contributes profile, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | config, | Statement / continuation | Contributes config, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | error)) | Statement / continuation | Contributes error)) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 48 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | &lt;&lt; "configuration error: " | JSX or markup | Contributes &lt;&lt; "configuration error: " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 50 | &lt;&lt; error | JSX or markup | Contributes &lt;&lt; error to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 51 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 54 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 | booster_t2::ApplicationFactory factory; | Statement / continuation | Contributes booster_t2::ApplicationFactory factory; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | auto app = | Statement / continuation | Contributes auto app = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | factory.create(config); | Call, signature or argument list | Uses factory.create in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | factory.create |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | &lt;&lt; "profile=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "profile=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 63 | &lt;&lt; booster_t2::toString(app.profile) | Call, signature or argument list | Uses booster_t2::toString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | booster_t2::toString |
| 64 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 | &lt;&lt; "startup_status=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "startup_status=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 68 | &lt;&lt; booster_t2::toString(app.status) | Call, signature or argument list | Uses booster_t2::toString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | booster_t2::toString |
| 69 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 | &lt;&lt; "message=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "message=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 73 | &lt;&lt; app.message | JSX or markup | Contributes &lt;&lt; app.message to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 74 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 | &lt;&lt; "robot_backend=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "robot_backend=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 78 | &lt;&lt; (app.robot ? "created" : "not-created") | JSX or markup | Contributes &lt;&lt; (app.robot ? "created" : "not-created") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 79 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 80 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 81 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 82 | &lt;&lt; "command_interface=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "command_interface=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 83 | &lt;&lt; (app.command ? "available" : "not-available") | JSX or markup | Contributes &lt;&lt; (app.command ? "available" : "not-available") to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 84 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 | if (app.command) | Branch, loop or handler | Controls the following block with if (app.command). | Can change which calls and state updates execute. | Enclosing implementation |
| 87 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 88 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 89 | &lt;&lt; "commands_enabled=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "commands_enabled=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 90 | &lt;&lt; app.command-&gt;commandsEnabled() | Call, signature or argument list | Uses &gt;commandsEnabled in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | &gt;commandsEnabled |
| 91 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 92 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 93 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 94 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 95 | * Exit codes: | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 96 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 97 | * 0 = usable now | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 98 | * 2 = hardware pending | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 99 | * 3 = real command blocked | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 100 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 101 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 102 | switch (app.status) | Branch, loop or handler | Controls the following block with switch (app.status). | Can change which calls and state updates execute. | Enclosing implementation |
| 103 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 104 | case booster_t2::StartupStatus::READY: | Branch, loop or handler | Controls the following block with case booster_t2::StartupStatus::READY:. | Can change which calls and state updates execute. | Enclosing implementation |
| 105 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 106 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 107 | case booster_t2::StartupStatus::HARDWARE_PENDING: | Branch, loop or handler | Controls the following block with case booster_t2::StartupStatus::HARDWARE_PENDING:. | Can change which calls and state updates execute. | Enclosing implementation |
| 108 | return 2; | Control transfer | Executes return 2; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 109 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 110 | case booster_t2::StartupStatus::COMMAND_PROFILE_BLOCKED: | Branch, loop or handler | Controls the following block with case booster_t2::StartupStatus::COMMAND_PROFILE_BLOCKED:. | Can change which calls and state updates execute. | Enclosing implementation |
| 111 | return 3; | Control transfer | Executes return 3; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 112 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 113 | default: | Statement / continuation | Contributes default: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 114 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 115 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 116 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-83e2272701c0a8"></a>

#### 10.1169 Booster_T2/tools/booster_arm_state.cpp

- Package and format — · cpp · mode depends on caller. 50 lines.
- Role booster arm state — Project utility, simulated runtime, deployment or SDK inspection/motion probe.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/arm_state_formatter.hpp](part_074.md#f-7640f7f3f90aea), [Booster_T2/include/booster_t2/arm_state_service.hpp](part_074.md#f-934312b0bc9e21), [Booster_T2/include/booster_t2/mock_arm_state_source.hpp](part_075.md#f-52e40df4752307).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <iostream>
    2  #include <string>
    3  
    4  #include "booster_t2/arm_state_formatter.hpp"
    5  #include "booster_t2/arm_state_service.hpp"
    6  #include "booster_t2/mock_arm_state_source.hpp"
    7  
    8  int main(int argc, char** argv)
    9  {
   10      bool json = false;
   11  
   12      for (int i = 1; i < argc; ++i)
   13      {
   14          if (
   15              std::string(argv[i]) ==
   16              "--json")
   17          {
   18              json = true;
   19          }
   20      }
   21  
   22      booster_t2::MockArmStateSource source;
   23  
   24      booster_t2::ArmStateService service;
   25  
   26      booster_t2::ArmState state;
   27  
   28      service.read(
   29          source,
   30          state);
   31  
   32      booster_t2::ArmStateFormatter formatter;
   33  
   34      if (json)
   35      {
   36          std::cout
   37              << formatter.toJson(state)
   38              << std::endl;
   39      }
   40      else
   41      {
   42          std::cout
   43              << formatter.toText(state);
   44      }
   45  
   46      return
   47          state.valid
   48              ? 0
   49              : 1;
   50  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | #include "booster_t2/arm_state_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/arm_state_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include "booster_t2/arm_state_service.hpp" | Preprocessor directive | Applies #include "booster_t2/arm_state_service.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 | #include "booster_t2/mock_arm_state_source.hpp" | Preprocessor directive | Applies #include "booster_t2/mock_arm_state_source.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | int main(int argc, char** argv) | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | bool json = false; | Assignment / declaration | Sets or initializes state with bool json = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | for (int i = 1; i &lt; argc; ++i) | Branch, loop or handler | Controls the following block with for (int i = 1; i &lt; argc; ++i). | Can change which calls and state updates execute. | Enclosing implementation |
| 13 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 14 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 15 | std::string(argv[i]) == | Call, signature or argument list | Uses std::string in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::string |
| 16 | "--json") | Statement / continuation | Contributes "--json") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 | json = true; | Assignment / declaration | Sets or initializes state with json = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 19 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | booster_t2::MockArmStateSource source; | Statement / continuation | Contributes booster_t2::MockArmStateSource source; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | booster_t2::ArmStateService service; | Statement / continuation | Contributes booster_t2::ArmStateService service; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | booster_t2::ArmState state; | Statement / continuation | Contributes booster_t2::ArmState state; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | service.read( | Call, signature or argument list | Uses service.read in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.read |
| 29 | source, | Statement / continuation | Contributes source, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | state); | Statement / continuation | Contributes state); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | booster_t2::ArmStateFormatter formatter; | Statement / continuation | Contributes booster_t2::ArmStateFormatter formatter; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | if (json) | Branch, loop or handler | Controls the following block with if (json). | Can change which calls and state updates execute. | Enclosing implementation |
| 35 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 36 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | &lt;&lt; formatter.toJson(state) | Call, signature or argument list | Uses formatter.toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.toJson |
| 38 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 39 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 40 | else | Branch, loop or handler | Controls the following block with else. | Can change which calls and state updates execute. | Enclosing implementation |
| 41 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | &lt;&lt; formatter.toText(state); | Call, signature or argument list | Uses formatter.toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.toText |
| 44 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | return | Statement / continuation | Contributes return to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | state.valid | Statement / continuation | Contributes state.valid to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | ? 0 | Statement / continuation | Contributes ? 0 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | : 1; | Statement / continuation | Contributes : 1; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-2071fabbbebfca"></a>

#### 10.1170 Booster_T2/tools/booster_builtin_action.cpp

- Package and format — · cpp · mode depends on caller. 58 lines.
- Role booster builtin action — Project utility, simulated runtime, deployment or SDK inspection/motion probe.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/builtin_action_formatter.hpp](part_075.md#f-7d66c2d83c3f25), [Booster_T2/include/booster_t2/builtin_action_service.hpp](part_075.md#f-1b9ec43d2fd040), [Booster_T2/include/booster_t2/mock_builtin_action_controller.hpp](part_075.md#f-fca04a407e59f9).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <iostream>
    2  #include <string>
    3  
    4  #include "booster_t2/builtin_action_formatter.hpp"
    5  #include "booster_t2/builtin_action_service.hpp"
    6  #include "booster_t2/mock_builtin_action_controller.hpp"
    7  
    8  int main(int argc, char** argv)
    9  {
   10      bool json = false;
   11  
   12      for (int i = 1; i < argc; ++i)
   13      {
   14          if (
   15              std::string(argv[i]) ==
   16              "--json")
   17          {
   18              json = true;
   19          }
   20      }
   21  
   22      booster_t2::BuiltinActionRequest request;
   23  
   24      request.type =
   25          booster_t2::BuiltinActionType::WAVE_HAND;
   26  
   27      request.enable_hardware = true;
   28      request.enable_commands = true;
   29      request.explicit_execute = true;
   30  
   31      booster_t2::MockBuiltinActionController controller;
   32      booster_t2::BuiltinActionService service;
   33  
   34      const auto result =
   35          service.execute(
   36              controller,
   37              request);
   38  
   39      booster_t2::BuiltinActionFormatter formatter;
   40  
   41      if (json)
   42      {
   43          std::cout
   44              << formatter.toJson(result)
   45              << std::endl;
   46      }
   47      else
   48      {
   49          std::cout
   50              << formatter.toText(result);
   51      }
   52  
   53      return
   54          result.status ==
   55                  booster_t2::BuiltinActionStatus::SUCCESS
   56              ? 0
   57              : 1;
   58  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | #include "booster_t2/builtin_action_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/builtin_action_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include "booster_t2/builtin_action_service.hpp" | Preprocessor directive | Applies #include "booster_t2/builtin_action_service.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 | #include "booster_t2/mock_builtin_action_controller.hpp" | Preprocessor directive | Applies #include "booster_t2/mock_builtin_action_controller.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | int main(int argc, char** argv) | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | bool json = false; | Assignment / declaration | Sets or initializes state with bool json = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | for (int i = 1; i &lt; argc; ++i) | Branch, loop or handler | Controls the following block with for (int i = 1; i &lt; argc; ++i). | Can change which calls and state updates execute. | Enclosing implementation |
| 13 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 14 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 15 | std::string(argv[i]) == | Call, signature or argument list | Uses std::string in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::string |
| 16 | "--json") | Statement / continuation | Contributes "--json") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 | json = true; | Assignment / declaration | Sets or initializes state with json = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 19 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | booster_t2::BuiltinActionRequest request; | Statement / continuation | Contributes booster_t2::BuiltinActionRequest request; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | request.type = | Statement / continuation | Contributes request.type = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | booster_t2::BuiltinActionType::WAVE_HAND; | Statement / continuation | Contributes booster_t2::BuiltinActionType::WAVE_HAND; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | request.enable_hardware = true; | Assignment / declaration | Sets or initializes state with request.enable_hardware = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 28 | request.enable_commands = true; | Assignment / declaration | Sets or initializes state with request.enable_commands = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 29 | request.explicit_execute = true; | Assignment / declaration | Sets or initializes state with request.explicit_execute = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | booster_t2::MockBuiltinActionController controller; | Statement / continuation | Contributes booster_t2::MockBuiltinActionController controller; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | booster_t2::BuiltinActionService service; | Statement / continuation | Contributes booster_t2::BuiltinActionService service; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | const auto result = | Statement / continuation | Contributes const auto result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | service.execute( | Call, signature or argument list | Uses service.execute in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.execute |
| 36 | controller, | Statement / continuation | Contributes controller, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | request); | Statement / continuation | Contributes request); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | booster_t2::BuiltinActionFormatter formatter; | Statement / continuation | Contributes booster_t2::BuiltinActionFormatter formatter; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | if (json) | Branch, loop or handler | Controls the following block with if (json). | Can change which calls and state updates execute. | Enclosing implementation |
| 42 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 43 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | &lt;&lt; formatter.toJson(result) | Call, signature or argument list | Uses formatter.toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.toJson |
| 45 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 46 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 47 | else | Branch, loop or handler | Controls the following block with else. | Can change which calls and state updates execute. | Enclosing implementation |
| 48 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 49 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | &lt;&lt; formatter.toText(result); | Call, signature or argument list | Uses formatter.toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.toText |
| 51 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | return | Statement / continuation | Contributes return to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | result.status == | Statement / continuation | Contributes result.status == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | booster_t2::BuiltinActionStatus::SUCCESS | Statement / continuation | Contributes booster_t2::BuiltinActionStatus::SUCCESS to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | ? 0 | Statement / continuation | Contributes ? 0 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | : 1; | Statement / continuation | Contributes : 1; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-1f068066658173"></a>

#### 10.1171 Booster_T2/tools/booster_dexterous_hand.cpp

- Package and format — · cpp · mode depends on caller. 65 lines.
- Role booster dexterous hand — Project utility, simulated runtime, deployment or SDK inspection/motion probe.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/dexterous_hand_formatter.hpp](part_075.md#f-37e65d90f1263a), [Booster_T2/include/booster_t2/dexterous_hand_service.hpp](part_075.md#f-a3770a818da147), [Booster_T2/include/booster_t2/mock_dexterous_hand_controller.hpp](part_075.md#f-91e8d58bde12ab).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <iostream>
    2  #include <string>
    3  
    4  #include "booster_t2/dexterous_hand_formatter.hpp"
    5  #include "booster_t2/dexterous_hand_service.hpp"
    6  #include "booster_t2/mock_dexterous_hand_controller.hpp"
    7  
    8  int main(int argc, char** argv)
    9  {
   10      bool json = false;
   11  
   12      for (int i = 1; i < argc; ++i)
   13      {
   14          if (
   15              std::string(argv[i]) ==
   16              "--json")
   17          {
   18              json = true;
   19          }
   20      }
   21  
   22      booster_t2::DexterousRequest request;
   23  
   24      request.command =
   25          booster_t2::
   26              makeOfficialInspireGraspProfile(
   27                  booster_t2::DexterousSide::RIGHT);
   28  
   29      request.hardware_enabled = true;
   30      request.commands_enabled = true;
   31      request.explicit_execute = true;
   32      request.service_available = true;
   33      request.hand_catalog_available = true;
   34      request.compatible_hand_confirmed = true;
   35      request.mode_query_valid = true;
   36      request.damping_mode = false;
   37  
   38      booster_t2::MockDexterousHandController controller;
   39      booster_t2::DexterousHandService service;
   40  
   41      const auto result =
   42          service.execute(
   43              controller,
   44              request);
   45  
   46      booster_t2::DexterousHandFormatter formatter;
   47  
   48      if (json)
   49      {
   50          std::cout
   51              << formatter.toJson(result)
   52              << std::endl;
   53      }
   54      else
   55      {
   56          std::cout
   57              << formatter.toText(result);
   58      }
   59  
   60      return
   61          result.status ==
   62                  booster_t2::DexterousStatus::SUCCESS
   63              ? 0
   64              : 1;
   65  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | #include "booster_t2/dexterous_hand_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/dexterous_hand_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include "booster_t2/dexterous_hand_service.hpp" | Preprocessor directive | Applies #include "booster_t2/dexterous_hand_service.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 | #include "booster_t2/mock_dexterous_hand_controller.hpp" | Preprocessor directive | Applies #include "booster_t2/mock_dexterous_hand_controller.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | int main(int argc, char** argv) | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | bool json = false; | Assignment / declaration | Sets or initializes state with bool json = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | for (int i = 1; i &lt; argc; ++i) | Branch, loop or handler | Controls the following block with for (int i = 1; i &lt; argc; ++i). | Can change which calls and state updates execute. | Enclosing implementation |
| 13 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 14 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 15 | std::string(argv[i]) == | Call, signature or argument list | Uses std::string in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::string |
| 16 | "--json") | Statement / continuation | Contributes "--json") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 | json = true; | Assignment / declaration | Sets or initializes state with json = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 19 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | booster_t2::DexterousRequest request; | Statement / continuation | Contributes booster_t2::DexterousRequest request; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | request.command = | Statement / continuation | Contributes request.command = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | booster_t2:: | Statement / continuation | Contributes booster_t2:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | makeOfficialInspireGraspProfile( | Call, signature or argument list | Uses makeOfficialInspireGraspProfile in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | makeOfficialInspireGraspProfile |
| 27 | booster_t2::DexterousSide::RIGHT); | Statement / continuation | Contributes booster_t2::DexterousSide::RIGHT); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | request.hardware_enabled = true; | Assignment / declaration | Sets or initializes state with request.hardware_enabled = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 30 | request.commands_enabled = true; | Assignment / declaration | Sets or initializes state with request.commands_enabled = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 31 | request.explicit_execute = true; | Assignment / declaration | Sets or initializes state with request.explicit_execute = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 32 | request.service_available = true; | Assignment / declaration | Sets or initializes state with request.service_available = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 33 | request.hand_catalog_available = true; | Assignment / declaration | Sets or initializes state with request.hand_catalog_available = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 34 | request.compatible_hand_confirmed = true; | Assignment / declaration | Sets or initializes state with request.compatible_hand_confirmed = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 35 | request.mode_query_valid = true; | Assignment / declaration | Sets or initializes state with request.mode_query_valid = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 36 | request.damping_mode = false; | Assignment / declaration | Sets or initializes state with request.damping_mode = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | booster_t2::MockDexterousHandController controller; | Statement / continuation | Contributes booster_t2::MockDexterousHandController controller; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | booster_t2::DexterousHandService service; | Statement / continuation | Contributes booster_t2::DexterousHandService service; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | const auto result = | Statement / continuation | Contributes const auto result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | service.execute( | Call, signature or argument list | Uses service.execute in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.execute |
| 43 | controller, | Statement / continuation | Contributes controller, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | request); | Statement / continuation | Contributes request); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | booster_t2::DexterousHandFormatter formatter; | Statement / continuation | Contributes booster_t2::DexterousHandFormatter formatter; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | if (json) | Branch, loop or handler | Controls the following block with if (json). | Can change which calls and state updates execute. | Enclosing implementation |
| 49 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 50 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | &lt;&lt; formatter.toJson(result) | Call, signature or argument list | Uses formatter.toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.toJson |
| 52 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 53 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 54 | else | Branch, loop or handler | Controls the following block with else. | Can change which calls and state updates execute. | Enclosing implementation |
| 55 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 56 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | &lt;&lt; formatter.toText(result); | Call, signature or argument list | Uses formatter.toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.toText |
| 58 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | return | Statement / continuation | Contributes return to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | result.status == | Statement / continuation | Contributes result.status == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | booster_t2::DexterousStatus::SUCCESS | Statement / continuation | Contributes booster_t2::DexterousStatus::SUCCESS to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 | ? 0 | Statement / continuation | Contributes ? 0 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | : 1; | Statement / continuation | Contributes : 1; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-96a6f25f8bd78c"></a>

#### 10.1172 Booster_T2/tools/booster_diagnostics.cpp

- Package and format — · cpp · mode depends on caller. 61 lines.
- Role booster diagnostics — Project utility, simulated runtime, deployment or SDK inspection/motion probe.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/diagnostics.hpp](part_075.md#f-40c10200704f03), [Booster_T2/include/booster_t2/health_monitor.hpp](part_075.md#f-5ff034d18536ef), [Booster_T2/include/booster_t2/mock_state_source.hpp](part_076.md#f-82c21391adc352), [Booster_T2/include/booster_t2/state_store.hpp](part_076.md#f-76d7ca1632c363).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <iostream>
    2  #include <string>
    3  
    4  #include "booster_t2/diagnostics.hpp"
    5  #include "booster_t2/health_monitor.hpp"
    6  #include "booster_t2/mock_state_source.hpp"
    7  #include "booster_t2/state_store.hpp"
    8  
    9  int main(int argc, char** argv)
   10  {
   11      bool json_output = false;
   12  
   13      for (int i = 1; i < argc; ++i)
   14      {
   15          if (std::string(argv[i]) == "--json")
   16          {
   17              json_output = true;
   18          }
   19      }
   20  
   21      booster_t2::StateStore store;
   22  
   23      booster_t2::MockStateSource source(store);
   24  
   25      source.publishTestState();
   26  
   27      const auto state =
   28          store.snapshot();
   29  
   30      booster_t2::HealthMonitor monitor;
   31  
   32      const uint64_t now_ns =
   33          1200000000ULL;
   34  
   35      const auto health =
   36          monitor.evaluate(
   37              state,
   38              now_ns);
   39  
   40      booster_t2::DiagnosticsBuilder builder;
   41  
   42      const auto snapshot =
   43          builder.build(
   44              state,
   45              health,
   46              now_ns);
   47  
   48      if (json_output)
   49      {
   50          std::cout
   51              << builder.toJson(snapshot)
   52              << std::endl;
   53      }
   54      else
   55      {
   56          std::cout
   57              << builder.toText(snapshot);
   58      }
   59  
   60      return 0;
   61  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | #include "booster_t2/diagnostics.hpp" | Preprocessor directive | Applies #include "booster_t2/diagnostics.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include "booster_t2/health_monitor.hpp" | Preprocessor directive | Applies #include "booster_t2/health_monitor.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 | #include "booster_t2/mock_state_source.hpp" | Preprocessor directive | Applies #include "booster_t2/mock_state_source.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 | #include "booster_t2/state_store.hpp" | Preprocessor directive | Applies #include "booster_t2/state_store.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | int main(int argc, char** argv) | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | bool json_output = false; | Assignment / declaration | Sets or initializes state with bool json_output = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | for (int i = 1; i &lt; argc; ++i) | Branch, loop or handler | Controls the following block with for (int i = 1; i &lt; argc; ++i). | Can change which calls and state updates execute. | Enclosing implementation |
| 14 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 15 | if (std::string(argv[i]) == "--json") | Branch, loop or handler | Controls the following block with if (std::string(argv[i]) == "--json"). | Can change which calls and state updates execute. | Enclosing implementation |
| 16 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 17 | json_output = true; | Assignment / declaration | Sets or initializes state with json_output = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 18 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 19 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | booster_t2::StateStore store; | Statement / continuation | Contributes booster_t2::StateStore store; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | booster_t2::MockStateSource source(store); | Call, signature or argument list | Uses source in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | source |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | source.publishTestState(); | Call, signature or argument list | Uses source.publishTestState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | source.publishTestState |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | const auto state = | Statement / continuation | Contributes const auto state = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | store.snapshot(); | Call, signature or argument list | Uses store.snapshot in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | store.snapshot |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | booster_t2::HealthMonitor monitor; | Statement / continuation | Contributes booster_t2::HealthMonitor monitor; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | const uint64_t now_ns = | Statement / continuation | Contributes const uint64_t now_ns = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | 1200000000ULL; | Statement / continuation | Contributes 1200000000ULL; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | const auto health = | Statement / continuation | Contributes const auto health = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | monitor.evaluate( | Call, signature or argument list | Uses monitor.evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | monitor.evaluate |
| 37 | state, | Statement / continuation | Contributes state, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | now_ns); | Statement / continuation | Contributes now_ns); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | booster_t2::DiagnosticsBuilder builder; | Statement / continuation | Contributes booster_t2::DiagnosticsBuilder builder; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | const auto snapshot = | Statement / continuation | Contributes const auto snapshot = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | builder.build( | Call, signature or argument list | Uses builder.build in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | builder.build |
| 44 | state, | Statement / continuation | Contributes state, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | health, | Statement / continuation | Contributes health, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | now_ns); | Statement / continuation | Contributes now_ns); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | if (json_output) | Branch, loop or handler | Controls the following block with if (json_output). | Can change which calls and state updates execute. | Enclosing implementation |
| 49 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 50 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | &lt;&lt; builder.toJson(snapshot) | Call, signature or argument list | Uses builder.toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | builder.toJson |
| 52 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 53 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 54 | else | Branch, loop or handler | Controls the following block with else. | Can change which calls and state updates execute. | Enclosing implementation |
| 55 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 56 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | &lt;&lt; builder.toText(snapshot); | Call, signature or argument list | Uses builder.toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | builder.toText |
| 58 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 61 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-3e469612b44c8a"></a>

#### 10.1173 Booster_T2/tools/booster_discover.cpp

- Package and format — · cpp · mode depends on caller. 129 lines.
- Role booster discover — Project utility, simulated runtime, deployment or SDK inspection/motion probe.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/config_loader.hpp](part_075.md#f-5bd36cbef09891), [Booster_T2/include/booster_t2/discovery_formatter.hpp](part_075.md#f-7f161c823f2637), [Booster_T2/include/booster_t2/discovery_service.hpp](part_075.md#f-d832b04501c7c8).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <iostream>
    2  #include <string>
    3  
    4  #include "booster_t2/config_loader.hpp"
    5  #include "booster_t2/discovery_formatter.hpp"
    6  #include "booster_t2/discovery_service.hpp"
    7  
    8  int main(int argc, char** argv)
    9  {
   10      if (argc < 2)
   11      {
   12          std::cerr
   13              << "Usage: "
   14              << argv[0]
   15              << " <mock|real-readonly|real-command> [--json]"
   16              << std::endl;
   17  
   18          return 1;
   19      }
   20  
   21      const auto profile =
   22          booster_t2::profileFromString(
   23              argv[1]);
   24  
   25      if (
   26          profile ==
   27          booster_t2::StartupProfile::UNKNOWN)
   28      {
   29          std::cerr
   30              << "Unknown profile"
   31              << std::endl;
   32  
   33          return 1;
   34      }
   35  
   36      bool json_output = false;
   37  
   38      for (int i = 2; i < argc; ++i)
   39      {
   40          if (
   41              std::string(argv[i]) ==
   42              "--json")
   43          {
   44              json_output = true;
   45          }
   46      }
   47  
   48      booster_t2::ConfigLoader loader;
   49  
   50      booster_t2::ProfileConfig config;
   51  
   52      std::string error;
   53  
   54      if (!loader.load(
   55              "../config/booster_profiles.conf",
   56              profile,
   57              config,
   58              error))
   59      {
   60          std::cerr
   61              << error
   62              << std::endl;
   63  
   64          return 1;
   65      }
   66  
   67      booster_t2::DiscoveryOptions options;
   68  
   69      options.network_interface =
   70          config.robot.network_interface;
   71  
   72      options.robot_name =
   73          config.robot.robot_name;
   74  
   75      options.domain_id =
   76          config.robot.domain_id;
   77  
   78      options.timeout_ms =
   79          3000;
   80  
   81      /*
   82       * CRITICAL:
   83       *
   84       * Real hardware discovery remains disabled
   85       * in the current development environment.
   86       */
   87  
   88      options.enable_hardware =
   89          false;
   90  
   91      booster_t2::DiscoveryService service;
   92  
   93      auto result =
   94          service.discover(
   95              profile,
   96              options);
   97  
   98      booster_t2::DiscoveryFormatter formatter;
   99  
  100      if (json_output)
  101      {
  102          std::cout
  103              << formatter.toJson(result)
  104              << std::endl;
  105      }
  106      else
  107      {
  108          std::cout
  109              << formatter.toText(result);
  110      }
  111  
  112      switch (result.status)
  113      {
  114          case booster_t2::DiscoveryStatus::FOUND:
  115              return 0;
  116  
  117          case booster_t2::DiscoveryStatus::HARDWARE_PENDING:
  118              return 2;
  119  
  120          case booster_t2::DiscoveryStatus::TIMEOUT:
  121              return 3;
  122  
  123          case booster_t2::DiscoveryStatus::NOT_FOUND:
  124              return 4;
  125  
  126          default:
  127              return 1;
  128      }
  129  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | #include "booster_t2/config_loader.hpp" | Preprocessor directive | Applies #include "booster_t2/config_loader.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include "booster_t2/discovery_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/discovery_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 | #include "booster_t2/discovery_service.hpp" | Preprocessor directive | Applies #include "booster_t2/discovery_service.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | int main(int argc, char** argv) | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | if (argc &lt; 2) | Branch, loop or handler | Controls the following block with if (argc &lt; 2). | Can change which calls and state updates execute. | Enclosing implementation |
| 11 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 12 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | &lt;&lt; "Usage: " | JSX or markup | Contributes &lt;&lt; "Usage: " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 14 | &lt;&lt; argv[0] | JSX or markup | Contributes &lt;&lt; argv[0] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 15 | &lt;&lt; " &lt;mock\|real-readonly\|real-command&gt; [--json]" | JSX or markup | Contributes &lt;&lt; " &lt;mock\|real-readonly\|real-command&gt; [--json]" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 16 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 19 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | const auto profile = | Statement / continuation | Contributes const auto profile = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | booster_t2::profileFromString( | Call, signature or argument list | Uses booster_t2::profileFromString in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | booster_t2::profileFromString |
| 23 | argv[1]); | Statement / continuation | Contributes argv[1]); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 26 | profile == | Statement / continuation | Contributes profile == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | booster_t2::StartupProfile::UNKNOWN) | Statement / continuation | Contributes booster_t2::StartupProfile::UNKNOWN) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 29 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | &lt;&lt; "Unknown profile" | JSX or markup | Contributes &lt;&lt; "Unknown profile" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 31 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 34 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | bool json_output = false; | Assignment / declaration | Sets or initializes state with bool json_output = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | for (int i = 2; i &lt; argc; ++i) | Branch, loop or handler | Controls the following block with for (int i = 2; i &lt; argc; ++i). | Can change which calls and state updates execute. | Enclosing implementation |
| 39 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 40 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 41 | std::string(argv[i]) == | Call, signature or argument list | Uses std::string in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::string |
| 42 | "--json") | Statement / continuation | Contributes "--json") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 44 | json_output = true; | Assignment / declaration | Sets or initializes state with json_output = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 45 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 46 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 47 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 48 | booster_t2::ConfigLoader loader; | Statement / continuation | Contributes booster_t2::ConfigLoader loader; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | booster_t2::ProfileConfig config; | Statement / continuation | Contributes booster_t2::ProfileConfig config; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | std::string error; | Statement / continuation | Contributes std::string error; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | if (!loader.load( | Branch, loop or handler | Controls the following block with if (!loader.load(. | Can change which calls and state updates execute. | Enclosing implementation |
| 55 | "../config/booster_profiles.conf", | Statement / continuation | Contributes "../config/booster_profiles.conf", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | profile, | Statement / continuation | Contributes profile, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | config, | Statement / continuation | Contributes config, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | error)) | Statement / continuation | Contributes error)) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 60 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | &lt;&lt; error | JSX or markup | Contributes &lt;&lt; error to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 62 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 65 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | booster_t2::DiscoveryOptions options; | Statement / continuation | Contributes booster_t2::DiscoveryOptions options; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 | options.network_interface = | Statement / continuation | Contributes options.network_interface = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | config.robot.network_interface; | Statement / continuation | Contributes config.robot.network_interface; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 | options.robot_name = | Statement / continuation | Contributes options.robot_name = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 | config.robot.robot_name; | Statement / continuation | Contributes config.robot.robot_name; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 | options.domain_id = | Statement / continuation | Contributes options.domain_id = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 | config.robot.domain_id; | Statement / continuation | Contributes config.robot.domain_id; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 78 | options.timeout_ms = | Statement / continuation | Contributes options.timeout_ms = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 79 | 3000; | Statement / continuation | Contributes 3000; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 81 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 82 | * CRITICAL: | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 83 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 | * Real hardware discovery remains disabled | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 85 | * in the current development environment. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 86 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 87 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 88 | options.enable_hardware = | Statement / continuation | Contributes options.enable_hardware = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 89 | false; | Statement / continuation | Contributes false; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 90 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 91 | booster_t2::DiscoveryService service; | Statement / continuation | Contributes booster_t2::DiscoveryService service; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | auto result = | Statement / continuation | Contributes auto result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 94 | service.discover( | Call, signature or argument list | Uses service.discover in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.discover |
| 95 | profile, | Statement / continuation | Contributes profile, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 96 | options); | Statement / continuation | Contributes options); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 | booster_t2::DiscoveryFormatter formatter; | Statement / continuation | Contributes booster_t2::DiscoveryFormatter formatter; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 99 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 100 | if (json_output) | Branch, loop or handler | Controls the following block with if (json_output). | Can change which calls and state updates execute. | Enclosing implementation |
| 101 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 102 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 103 | &lt;&lt; formatter.toJson(result) | Call, signature or argument list | Uses formatter.toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.toJson |
| 104 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 105 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 106 | else | Branch, loop or handler | Controls the following block with else. | Can change which calls and state updates execute. | Enclosing implementation |
| 107 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 108 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 109 | &lt;&lt; formatter.toText(result); | Call, signature or argument list | Uses formatter.toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.toText |
| 110 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 111 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 112 | switch (result.status) | Branch, loop or handler | Controls the following block with switch (result.status). | Can change which calls and state updates execute. | Enclosing implementation |
| 113 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 114 | case booster_t2::DiscoveryStatus::FOUND: | Branch, loop or handler | Controls the following block with case booster_t2::DiscoveryStatus::FOUND:. | Can change which calls and state updates execute. | Enclosing implementation |
| 115 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 116 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 117 | case booster_t2::DiscoveryStatus::HARDWARE_PENDING: | Branch, loop or handler | Controls the following block with case booster_t2::DiscoveryStatus::HARDWARE_PENDING:. | Can change which calls and state updates execute. | Enclosing implementation |
| 118 | return 2; | Control transfer | Executes return 2; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 119 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 120 | case booster_t2::DiscoveryStatus::TIMEOUT: | Branch, loop or handler | Controls the following block with case booster_t2::DiscoveryStatus::TIMEOUT:. | Can change which calls and state updates execute. | Enclosing implementation |
| 121 | return 3; | Control transfer | Executes return 3; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 122 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 123 | case booster_t2::DiscoveryStatus::NOT_FOUND: | Branch, loop or handler | Controls the following block with case booster_t2::DiscoveryStatus::NOT_FOUND:. | Can change which calls and state updates execute. | Enclosing implementation |
| 124 | return 4; | Control transfer | Executes return 4; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 125 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 126 | default: | Statement / continuation | Contributes default: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 127 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 128 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 129 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-2397164b415038"></a>

#### 10.1174 Booster_T2/tools/booster_end_effector_capability.cpp

- Package and format — · cpp · mode depends on caller. 75 lines.
- Role booster end effector capability — Project utility, simulated runtime, deployment or SDK inspection/motion probe.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/end_effector_formatter.hpp](part_075.md#f-cbbc6b172109ba), [Booster_T2/include/booster_t2/end_effector_service.hpp](part_075.md#f-9ec96c3fe28d96).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <iostream>
    2  #include <string>
    3  
    4  #include "booster_t2/end_effector_formatter.hpp"
    5  #include "booster_t2/end_effector_service.hpp"
    6  
    7  int main(int argc, char** argv)
    8  {
    9      bool json = false;
   10  
   11      booster_t2::EndEffectorOperation operation =
   12          booster_t2::EndEffectorOperation::
   13              SINGLE_HAND_CARTESIAN_MOVE;
   14  
   15      for (int i = 1; i < argc; ++i)
   16      {
   17          const std::string arg =
   18              argv[i];
   19  
   20          if (arg == "--json")
   21          {
   22              json = true;
   23          }
   24          else if (arg == "--single")
   25          {
   26              operation =
   27                  booster_t2::EndEffectorOperation::
   28                      SINGLE_HAND_CARTESIAN_MOVE;
   29          }
   30          else if (arg == "--dual")
   31          {
   32              operation =
   33                  booster_t2::EndEffectorOperation::
   34                      DUAL_HAND_CARTESIAN_MOVE;
   35          }
   36          else if (arg == "--stop")
   37          {
   38              operation =
   39                  booster_t2::EndEffectorOperation::
   40                      STOP_CARTESIAN_MOVE;
   41          }
   42          else if (arg == "--gripper")
   43          {
   44              operation =
   45                  booster_t2::EndEffectorOperation::
   46                      GRIPPER_CONTROL;
   47          }
   48          else if (arg == "--dexterous")
   49          {
   50              operation =
   51                  booster_t2::EndEffectorOperation::
   52                      DEXTEROUS_HAND_CONTROL;
   53          }
   54      }
   55  
   56      booster_t2::EndEffectorService service;
   57      booster_t2::EndEffectorFormatter formatter;
   58  
   59      const auto capability =
   60          service.queryT2(operation);
   61  
   62      if (json)
   63      {
   64          std::cout
   65              << formatter.toJson(capability)
   66              << std::endl;
   67      }
   68      else
   69      {
   70          std::cout
   71              << formatter.toText(capability);
   72      }
   73  
   74      return 0;
   75  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | #include "booster_t2/end_effector_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/end_effector_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include "booster_t2/end_effector_service.hpp" | Preprocessor directive | Applies #include "booster_t2/end_effector_service.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | int main(int argc, char** argv) | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | bool json = false; | Assignment / declaration | Sets or initializes state with bool json = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | booster_t2::EndEffectorOperation operation = | Statement / continuation | Contributes booster_t2::EndEffectorOperation operation = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | booster_t2::EndEffectorOperation:: | Statement / continuation | Contributes booster_t2::EndEffectorOperation:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | SINGLE_HAND_CARTESIAN_MOVE; | Statement / continuation | Contributes SINGLE_HAND_CARTESIAN_MOVE; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | for (int i = 1; i &lt; argc; ++i) | Branch, loop or handler | Controls the following block with for (int i = 1; i &lt; argc; ++i). | Can change which calls and state updates execute. | Enclosing implementation |
| 16 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 17 | const std::string arg = | Statement / continuation | Contributes const std::string arg = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | argv[i]; | Statement / continuation | Contributes argv[i]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | if (arg == "--json") | Branch, loop or handler | Controls the following block with if (arg == "--json"). | Can change which calls and state updates execute. | Enclosing implementation |
| 21 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 22 | json = true; | Assignment / declaration | Sets or initializes state with json = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 23 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 24 | else if (arg == "--single") | Branch, loop or handler | Controls the following block with else if (arg == "--single"). | Can change which calls and state updates execute. | Enclosing implementation |
| 25 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 26 | operation = | Statement / continuation | Contributes operation = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | booster_t2::EndEffectorOperation:: | Statement / continuation | Contributes booster_t2::EndEffectorOperation:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | SINGLE_HAND_CARTESIAN_MOVE; | Statement / continuation | Contributes SINGLE_HAND_CARTESIAN_MOVE; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 30 | else if (arg == "--dual") | Branch, loop or handler | Controls the following block with else if (arg == "--dual"). | Can change which calls and state updates execute. | Enclosing implementation |
| 31 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 32 | operation = | Statement / continuation | Contributes operation = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | booster_t2::EndEffectorOperation:: | Statement / continuation | Contributes booster_t2::EndEffectorOperation:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | DUAL_HAND_CARTESIAN_MOVE; | Statement / continuation | Contributes DUAL_HAND_CARTESIAN_MOVE; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 36 | else if (arg == "--stop") | Branch, loop or handler | Controls the following block with else if (arg == "--stop"). | Can change which calls and state updates execute. | Enclosing implementation |
| 37 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 38 | operation = | Statement / continuation | Contributes operation = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | booster_t2::EndEffectorOperation:: | Statement / continuation | Contributes booster_t2::EndEffectorOperation:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | STOP_CARTESIAN_MOVE; | Statement / continuation | Contributes STOP_CARTESIAN_MOVE; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 | else if (arg == "--gripper") | Branch, loop or handler | Controls the following block with else if (arg == "--gripper"). | Can change which calls and state updates execute. | Enclosing implementation |
| 43 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 44 | operation = | Statement / continuation | Contributes operation = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | booster_t2::EndEffectorOperation:: | Statement / continuation | Contributes booster_t2::EndEffectorOperation:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | GRIPPER_CONTROL; | Statement / continuation | Contributes GRIPPER_CONTROL; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 48 | else if (arg == "--dexterous") | Branch, loop or handler | Controls the following block with else if (arg == "--dexterous"). | Can change which calls and state updates execute. | Enclosing implementation |
| 49 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 50 | operation = | Statement / continuation | Contributes operation = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | booster_t2::EndEffectorOperation:: | Statement / continuation | Contributes booster_t2::EndEffectorOperation:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | DEXTEROUS_HAND_CONTROL; | Statement / continuation | Contributes DEXTEROUS_HAND_CONTROL; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 54 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 55 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 56 | booster_t2::EndEffectorService service; | Statement / continuation | Contributes booster_t2::EndEffectorService service; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | booster_t2::EndEffectorFormatter formatter; | Statement / continuation | Contributes booster_t2::EndEffectorFormatter formatter; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | const auto capability = | Statement / continuation | Contributes const auto capability = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | service.queryT2(operation); | Call, signature or argument list | Uses service.queryT2 in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.queryT2 |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | if (json) | Branch, loop or handler | Controls the following block with if (json). | Can change which calls and state updates execute. | Enclosing implementation |
| 63 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 64 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | &lt;&lt; formatter.toJson(capability) | Call, signature or argument list | Uses formatter.toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.toJson |
| 66 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 67 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 68 | else | Branch, loop or handler | Controls the following block with else. | Can change which calls and state updates execute. | Enclosing implementation |
| 69 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 70 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | &lt;&lt; formatter.toText(capability); | Call, signature or argument list | Uses formatter.toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.toText |
| 72 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 75 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-f680ead15cb1a0"></a>

#### 10.1175 Booster_T2/tools/booster_extended_action_catalog.cpp

- Package and format — · cpp · mode depends on caller. 37 lines.
- Role booster extended action catalog — Project utility, simulated runtime, deployment or SDK inspection/motion probe.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/extended_action_capability.hpp](part_075.md#f-f21c40e66d9bef), [Booster_T2/include/booster_t2/extended_action_formatter.hpp](part_075.md#f-9cfba88704e5ff).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <iostream>
    2  #include <string>
    3  
    4  #include "booster_t2/extended_action_capability.hpp"
    5  #include "booster_t2/extended_action_formatter.hpp"
    6  
    7  int main(int argc, char** argv)
    8  {
    9      bool json = false;
   10  
   11      for (int i = 1; i < argc; ++i)
   12      {
   13          if (std::string(argv[i]) == "--json")
   14          {
   15              json = true;
   16          }
   17      }
   18  
   19      const auto catalog =
   20          booster_t2::makeT2ExtendedActionCatalog();
   21  
   22      booster_t2::ExtendedActionFormatter formatter;
   23  
   24      if (json)
   25      {
   26          std::cout
   27              << formatter.toJson(catalog)
   28              << std::endl;
   29      }
   30      else
   31      {
   32          std::cout
   33              << formatter.toText(catalog);
   34      }
   35  
   36      return 0;
   37  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | #include "booster_t2/extended_action_capability.hpp" | Preprocessor directive | Applies #include "booster_t2/extended_action_capability.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include "booster_t2/extended_action_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/extended_action_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | int main(int argc, char** argv) | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | bool json = false; | Assignment / declaration | Sets or initializes state with bool json = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | for (int i = 1; i &lt; argc; ++i) | Branch, loop or handler | Controls the following block with for (int i = 1; i &lt; argc; ++i). | Can change which calls and state updates execute. | Enclosing implementation |
| 12 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 | if (std::string(argv[i]) == "--json") | Branch, loop or handler | Controls the following block with if (std::string(argv[i]) == "--json"). | Can change which calls and state updates execute. | Enclosing implementation |
| 14 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 15 | json = true; | Assignment / declaration | Sets or initializes state with json = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 16 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 17 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | const auto catalog = | Statement / continuation | Contributes const auto catalog = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | booster_t2::makeT2ExtendedActionCatalog(); | Call, signature or argument list | Uses booster_t2::makeT2ExtendedActionCatalog in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | booster_t2::makeT2ExtendedActionCatalog |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | booster_t2::ExtendedActionFormatter formatter; | Statement / continuation | Contributes booster_t2::ExtendedActionFormatter formatter; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | if (json) | Branch, loop or handler | Controls the following block with if (json). | Can change which calls and state updates execute. | Enclosing implementation |
| 25 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 26 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | &lt;&lt; formatter.toJson(catalog) | Call, signature or argument list | Uses formatter.toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.toJson |
| 28 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 29 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 30 | else | Branch, loop or handler | Controls the following block with else. | Can change which calls and state updates execute. | Enclosing implementation |
| 31 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 32 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | &lt;&lt; formatter.toText(catalog); | Call, signature or argument list | Uses formatter.toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.toText |
| 34 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 37 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-4fd0e6ee77565e"></a>

#### 10.1176 Booster_T2/tools/booster_gamepad_device_probe.cpp

- Package and format — · cpp · mode depends on caller. 120 lines.
- Role booster gamepad device probe — Project utility, simulated runtime, deployment or SDK inspection/motion probe.
- Entry CMake compilation unit.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <cerrno>
    2  #include <cstring>
    3  #include <fcntl.h>
    4  #include <iostream>
    5  #include <string>
    6  
    7  #include <linux/joystick.h>
    8  #include <sys/ioctl.h>
    9  #include <unistd.h>
   10  
   11  int main(
   12      int argc,
   13      char** argv)
   14  {
   15      const std::string device =
   16          argc >= 2
   17              ? argv[1]
   18              : "/dev/input/js0";
   19  
   20      std::cout
   21          << "============================================================\n"
   22          << " BOOSTER T2 SECTION 29 GAMEPAD DEVICE PROBE\n"
   23          << " READ-ONLY DEVICE DISCOVERY\n"
   24          << " NO ROBOT MOTION\n"
   25          << "============================================================\n"
   26          << "device="
   27          << device
   28          << "\n"
   29          << "robot_motion_enabled=false\n"
   30          << "Move_called=false\n"
   31          << "MoveCommand_called=false\n"
   32          << "ChangeMode_called=false\n"
   33          << "motion_commands_sent=0\n"
   34          << "============================================================"
   35          << std::endl;
   36  
   37      const int fd =
   38          ::open(
   39              device.c_str(),
   40              O_RDONLY |
   41              O_NONBLOCK);
   42  
   43      if (fd < 0)
   44      {
   45          std::cout
   46              << "[REAL TEST NOT READY] "
   47              << "Cannot open gamepad: "
   48              << std::strerror(errno)
   49              << std::endl;
   50  
   51          return 2;
   52      }
   53  
   54      unsigned char axes = 0;
   55      unsigned char buttons = 0;
   56  
   57      char name[128] = {};
   58  
   59      const int axes_rc =
   60          ioctl(
   61              fd,
   62              JSIOCGAXES,
   63              &axes);
   64  
   65      const int buttons_rc =
   66          ioctl(
   67              fd,
   68              JSIOCGBUTTONS,
   69              &buttons);
   70  
   71      const int name_rc =
   72          ioctl(
   73              fd,
   74              JSIOCGNAME(sizeof(name)),
   75              name);
   76  
   77      std::cout
   78          << "axes_ioctl_rc="
   79          << axes_rc
   80          << "\n"
   81          << "buttons_ioctl_rc="
   82          << buttons_rc
   83          << "\n"
   84          << "name_ioctl_rc="
   85          << name_rc
   86          << "\n"
   87          << "axes="
   88          << static_cast<int>(axes)
   89          << "\n"
   90          << "buttons="
   91          << static_cast<int>(buttons)
   92          << "\n"
   93          << "name="
   94          << (
   95              name_rc >= 0
   96                  ? name
   97                  : "")
   98          << "\n"
   99          << "motion_commands_sent=0"
  100          << std::endl;
  101  
  102      ::close(fd);
  103  
  104      if (
  105          axes_rc < 0 ||
  106          buttons_rc < 0)
  107      {
  108          std::cout
  109              << "[REVIEW] Gamepad metadata query failed"
  110              << std::endl;
  111  
  112          return 3;
  113      }
  114  
  115      std::cout
  116          << "[PASS] gamepad read-only discovery"
  117          << std::endl;
  118  
  119      return 0;
  120  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;cerrno&gt; | Preprocessor directive | Applies #include &lt;cerrno&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;cstring&gt; | Preprocessor directive | Applies #include &lt;cstring&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 | #include &lt;fcntl.h&gt; | Preprocessor directive | Applies #include &lt;fcntl.h&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | #include &lt;linux/joystick.h&gt; | Preprocessor directive | Applies #include &lt;linux/joystick.h&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 8 | #include &lt;sys/ioctl.h&gt; | Preprocessor directive | Applies #include &lt;sys/ioctl.h&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 9 | #include &lt;unistd.h&gt; | Preprocessor directive | Applies #include &lt;unistd.h&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | int main( | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 12 | int argc, | Statement / continuation | Contributes int argc, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | char** argv) | Statement / continuation | Contributes char** argv) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 15 | const std::string device = | Statement / continuation | Contributes const std::string device = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | argc &gt;= 2 | Statement / continuation | Contributes argc &gt;= 2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | ? argv[1] | Statement / continuation | Contributes ? argv[1] to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | : "/dev/input/js0"; | Statement / continuation | Contributes : "/dev/input/js0"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | &lt;&lt; "============================================================\\n" | JSX or markup | Contributes &lt;&lt; "============================================================\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 22 | &lt;&lt; " BOOSTER T2 SECTION 29 GAMEPAD DEVICE PROBE\\n" | JSX or markup | Contributes &lt;&lt; " BOOSTER T2 SECTION 29 GAMEPAD DEVICE PROBE\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 23 | &lt;&lt; " READ-ONLY DEVICE DISCOVERY\\n" | JSX or markup | Contributes &lt;&lt; " READ-ONLY DEVICE DISCOVERY\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 24 | &lt;&lt; " NO ROBOT MOTION\\n" | JSX or markup | Contributes &lt;&lt; " NO ROBOT MOTION\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 25 | &lt;&lt; "============================================================\\n" | JSX or markup | Contributes &lt;&lt; "============================================================\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 26 | &lt;&lt; "device=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "device=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 27 | &lt;&lt; device | JSX or markup | Contributes &lt;&lt; device to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 28 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 29 | &lt;&lt; "robot_motion_enabled=false\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "robot_motion_enabled=false\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 30 | &lt;&lt; "Move_called=false\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "Move_called=false\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 31 | &lt;&lt; "MoveCommand_called=false\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "MoveCommand_called=false\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 32 | &lt;&lt; "ChangeMode_called=false\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "ChangeMode_called=false\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 33 | &lt;&lt; "motion_commands_sent=0\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "motion_commands_sent=0\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 34 | &lt;&lt; "============================================================" | JSX or markup | Contributes &lt;&lt; "============================================================" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 35 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | const int fd = | Statement / continuation | Contributes const int fd = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | ::open( | Call, signature or argument list | Uses ::open in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ::open |
| 39 | device.c_str(), | Call, signature or argument list | Uses device.c_str in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | device.c_str |
| 40 | O_RDONLY \| | Statement / continuation | Contributes O_RDONLY \| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | O_NONBLOCK); | Statement / continuation | Contributes O_NONBLOCK); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | if (fd &lt; 0) | Branch, loop or handler | Controls the following block with if (fd &lt; 0). | Can change which calls and state updates execute. | Enclosing implementation |
| 44 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 45 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | &lt;&lt; "[REAL TEST NOT READY] " | JSX or markup | Contributes &lt;&lt; "[REAL TEST NOT READY] " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 47 | &lt;&lt; "Cannot open gamepad: " | JSX or markup | Contributes &lt;&lt; "Cannot open gamepad: " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 48 | &lt;&lt; std::strerror(errno) | Call, signature or argument list | Uses std::strerror in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::strerror |
| 49 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | return 2; | Control transfer | Executes return 2; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 52 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | unsigned char axes = 0; | Assignment / declaration | Sets or initializes state with unsigned char axes = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 55 | unsigned char buttons = 0; | Assignment / declaration | Sets or initializes state with unsigned char buttons = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | char name[128] = {}; | Assignment / declaration | Sets or initializes state with char name[128] = {};. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | const int axes_rc = | Statement / continuation | Contributes const int axes_rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | ioctl( | Call, signature or argument list | Uses ioctl in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ioctl |
| 61 | fd, | Statement / continuation | Contributes fd, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | JSIOCGAXES, | Statement / continuation | Contributes JSIOCGAXES, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 | &axes); | Statement / continuation | Contributes &axes); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 | const int buttons_rc = | Statement / continuation | Contributes const int buttons_rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 | ioctl( | Call, signature or argument list | Uses ioctl in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ioctl |
| 67 | fd, | Statement / continuation | Contributes fd, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | JSIOCGBUTTONS, | Statement / continuation | Contributes JSIOCGBUTTONS, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | &buttons); | Statement / continuation | Contributes &buttons); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | const int name_rc = | Statement / continuation | Contributes const int name_rc = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 | ioctl( | Call, signature or argument list | Uses ioctl in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ioctl |
| 73 | fd, | Statement / continuation | Contributes fd, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | JSIOCGNAME(sizeof(name)), | Call, signature or argument list | Uses JSIOCGNAME in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | JSIOCGNAME |
| 75 | name); | Statement / continuation | Contributes name); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 | &lt;&lt; "axes_ioctl_rc=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "axes_ioctl_rc=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 79 | &lt;&lt; axes_rc | JSX or markup | Contributes &lt;&lt; axes_rc to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 80 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 81 | &lt;&lt; "buttons_ioctl_rc=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "buttons_ioctl_rc=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 82 | &lt;&lt; buttons_rc | JSX or markup | Contributes &lt;&lt; buttons_rc to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 83 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 84 | &lt;&lt; "name_ioctl_rc=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "name_ioctl_rc=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 85 | &lt;&lt; name_rc | JSX or markup | Contributes &lt;&lt; name_rc to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 86 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 87 | &lt;&lt; "axes=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "axes=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 88 | &lt;&lt; static_cast&lt;int&gt;(axes) | Call, signature or argument list | Uses int&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | int&gt; |
| 89 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 90 | &lt;&lt; "buttons=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "buttons=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 91 | &lt;&lt; static_cast&lt;int&gt;(buttons) | Call, signature or argument list | Uses int&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | int&gt; |
| 92 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 93 | &lt;&lt; "name=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "name=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 94 | &lt;&lt; ( | JSX or markup | Contributes &lt;&lt; ( to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 95 | name_rc &gt;= 0 | Statement / continuation | Contributes name_rc &gt;= 0 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 96 | ? name | Statement / continuation | Contributes ? name to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 97 | : "") | Statement / continuation | Contributes : "") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 98 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 99 | &lt;&lt; "motion_commands_sent=0" | Assignment / declaration | Sets or initializes state with &lt;&lt; "motion_commands_sent=0". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 100 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 101 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 102 | ::close(fd); | Call, signature or argument list | Uses ::close in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ::close |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 105 | axes_rc &lt; 0 \|\| | Statement / continuation | Contributes axes_rc &lt; 0 \|\| to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 106 | buttons_rc &lt; 0) | Statement / continuation | Contributes buttons_rc &lt; 0) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 107 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 108 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 109 | &lt;&lt; "[REVIEW] Gamepad metadata query failed" | JSX or markup | Contributes &lt;&lt; "[REVIEW] Gamepad metadata query failed" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 110 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 111 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 112 | return 3; | Control transfer | Executes return 3; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 113 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 114 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 115 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 116 | &lt;&lt; "[PASS] gamepad read-only discovery" | JSX or markup | Contributes &lt;&lt; "[PASS] gamepad read-only discovery" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 117 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 118 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 119 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 120 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-fd1a32d43cc296"></a>

#### 10.1177 Booster_T2/tools/booster_gamepad_map.cpp

- Package and format — · cpp · mode depends on caller. 150 lines.
- Role booster gamepad map — Project utility, simulated runtime, deployment or SDK inspection/motion probe.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/gamepad_teleop_evaluator.hpp](part_075.md#f-4a962894e88b87), [Booster_T2/include/booster_t2/gamepad_teleop_formatter.hpp](part_075.md#f-59f02e489b0ab2), [Booster_T2/include/booster_t2/gamepad_teleop_mapper.hpp](part_075.md#f-1b4be73280c790).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <iostream>
    2  #include <string>
    3  
    4  #include <booster/robot/common/robot_shared.hpp>
    5  
    6  #include "booster_t2/gamepad_teleop_evaluator.hpp"
    7  #include "booster_t2/gamepad_teleop_formatter.hpp"
    8  #include "booster_t2/gamepad_teleop_mapper.hpp"
    9  
   10  int main(
   11      int argc,
   12      char** argv)
   13  {
   14      using namespace booster_t2;
   15  
   16      if (argc < 2)
   17      {
   18          std::cout
   19              << "Usage: "
   20              << argv[0]
   21              << " <forward|backward|left|right|yaw-left|yaw-right|combined|neutral|deadman-off|disconnect|read-error> [--json]"
   22              << std::endl;
   23  
   24          return 1;
   25      }
   26  
   27      const std::string scenario =
   28          argv[1];
   29  
   30      bool json = false;
   31  
   32      for (
   33          int i = 2;
   34          i < argc;
   35          ++i)
   36      {
   37          if (
   38              std::string(argv[i]) ==
   39              "--json")
   40          {
   41              json = true;
   42          }
   43      }
   44  
   45      GamepadState state;
   46  
   47      state.connected = true;
   48      state.read_ok = true;
   49      state.deadman_pressed = true;
   50  
   51      if (scenario == "forward")
   52      {
   53          state.axis_vx = -1.0F;
   54      }
   55      else if (scenario == "backward")
   56      {
   57          state.axis_vx = 1.0F;
   58      }
   59      else if (scenario == "left")
   60      {
   61          state.axis_vy = 1.0F;
   62      }
   63      else if (scenario == "right")
   64      {
   65          state.axis_vy = -1.0F;
   66      }
   67      else if (scenario == "yaw-left")
   68      {
   69          state.axis_vyaw = 1.0F;
   70      }
   71      else if (scenario == "yaw-right")
   72      {
   73          state.axis_vyaw = -1.0F;
   74      }
   75      else if (scenario == "combined")
   76      {
   77          state.axis_vx = -1.0F;
   78          state.axis_vy = 1.0F;
   79          state.axis_vyaw = 1.0F;
   80      }
   81      else if (scenario == "neutral")
   82      {
   83      }
   84      else if (scenario == "deadman-off")
   85      {
   86          state.deadman_pressed = false;
   87      }
   88      else if (scenario == "disconnect")
   89      {
   90          state.connected = false;
   91      }
   92      else if (scenario == "read-error")
   93      {
   94          state.read_ok = false;
   95      }
   96      else
   97      {
   98          std::cerr
   99              << "[FAIL] Unknown scenario"
  100              << std::endl;
  101  
  102          return 1;
  103      }
  104  
  105      GamepadTeleopMapper mapper;
  106  
  107      auto mapped =
  108          mapper.map(state);
  109  
  110      LocomotionSupervisorContext context;
  111  
  112      context.enable_hardware = true;
  113      context.enable_commands = true;
  114      context.explicit_execute = true;
  115      context.operator_deadman =
  116          state.deadman_pressed;
  117  
  118      context.service_available = true;
  119      context.state_fresh = true;
  120      context.mode_query_valid = true;
  121  
  122      context.current_mode =
  123          static_cast<int>(
  124              booster::robot::RobotMode::kWalking);
  125  
  126      GamepadTeleopEvaluator evaluator;
  127  
  128      const auto decision =
  129          evaluator.evaluate(
  130              mapped,
  131              context);
  132  
  133      GamepadTeleopFormatter formatter;
  134  
  135      if (json)
  136      {
  137          std::cout
  138              << formatter.toJson(
  139                     decision)
  140              << std::endl;
  141      }
  142      else
  143      {
  144          std::cout
  145              << formatter.toText(
  146                     decision);
  147      }
  148  
  149      return 0;
  150  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | #include &lt;booster/robot/common/robot_shared.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/common/robot_shared.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | #include "booster_t2/gamepad_teleop_evaluator.hpp" | Preprocessor directive | Applies #include "booster_t2/gamepad_teleop_evaluator.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 | #include "booster_t2/gamepad_teleop_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/gamepad_teleop_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 8 | #include "booster_t2/gamepad_teleop_mapper.hpp" | Preprocessor directive | Applies #include "booster_t2/gamepad_teleop_mapper.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | int main( | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 11 | int argc, | Statement / continuation | Contributes int argc, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | char** argv) | Statement / continuation | Contributes char** argv) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 14 | using namespace booster_t2; | Type, namespace or function declaration | Introduces using namespace booster_t2;. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | if (argc &lt; 2) | Branch, loop or handler | Controls the following block with if (argc &lt; 2). | Can change which calls and state updates execute. | Enclosing implementation |
| 17 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | &lt;&lt; "Usage: " | JSX or markup | Contributes &lt;&lt; "Usage: " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 20 | &lt;&lt; argv[0] | JSX or markup | Contributes &lt;&lt; argv[0] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 21 | &lt;&lt; " &lt;forward\|backward\|left\|right\|yaw-left\|yaw-right\|combined\|neutral\|deadman-off\|disconnect\|read-error&gt; [--json]" | JSX or markup | Contributes &lt;&lt; " &lt;forward\|backward\|left\|right\|yaw-left\|yaw-right\|combined\|neutral\|deadman-off\|disconnect\|read-error&gt; [--json]" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 22 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 25 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | const std::string scenario = | Statement / continuation | Contributes const std::string scenario = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | argv[1]; | Statement / continuation | Contributes argv[1]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | bool json = false; | Assignment / declaration | Sets or initializes state with bool json = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | for ( | Branch, loop or handler | Controls the following block with for (. | Can change which calls and state updates execute. | Enclosing implementation |
| 33 | int i = 2; | Assignment / declaration | Sets or initializes state with int i = 2;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 34 | i &lt; argc; | Statement / continuation | Contributes i &lt; argc; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | ++i) | Statement / continuation | Contributes ++i) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 37 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 38 | std::string(argv[i]) == | Call, signature or argument list | Uses std::string in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::string |
| 39 | "--json") | Statement / continuation | Contributes "--json") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 41 | json = true; | Assignment / declaration | Sets or initializes state with json = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 42 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 43 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | GamepadState state; | Statement / continuation | Contributes GamepadState state; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | state.connected = true; | Assignment / declaration | Sets or initializes state with state.connected = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 48 | state.read_ok = true; | Assignment / declaration | Sets or initializes state with state.read_ok = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 49 | state.deadman_pressed = true; | Assignment / declaration | Sets or initializes state with state.deadman_pressed = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | if (scenario == "forward") | Branch, loop or handler | Controls the following block with if (scenario == "forward"). | Can change which calls and state updates execute. | Enclosing implementation |
| 52 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 53 | state.axis_vx = -1.0F; | Assignment / declaration | Sets or initializes state with state.axis_vx = -1.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 54 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 55 | else if (scenario == "backward") | Branch, loop or handler | Controls the following block with else if (scenario == "backward"). | Can change which calls and state updates execute. | Enclosing implementation |
| 56 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 57 | state.axis_vx = 1.0F; | Assignment / declaration | Sets or initializes state with state.axis_vx = 1.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 58 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 59 | else if (scenario == "left") | Branch, loop or handler | Controls the following block with else if (scenario == "left"). | Can change which calls and state updates execute. | Enclosing implementation |
| 60 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 61 | state.axis_vy = 1.0F; | Assignment / declaration | Sets or initializes state with state.axis_vy = 1.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 62 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 63 | else if (scenario == "right") | Branch, loop or handler | Controls the following block with else if (scenario == "right"). | Can change which calls and state updates execute. | Enclosing implementation |
| 64 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 65 | state.axis_vy = -1.0F; | Assignment / declaration | Sets or initializes state with state.axis_vy = -1.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 66 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 67 | else if (scenario == "yaw-left") | Branch, loop or handler | Controls the following block with else if (scenario == "yaw-left"). | Can change which calls and state updates execute. | Enclosing implementation |
| 68 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 69 | state.axis_vyaw = 1.0F; | Assignment / declaration | Sets or initializes state with state.axis_vyaw = 1.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 70 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 71 | else if (scenario == "yaw-right") | Branch, loop or handler | Controls the following block with else if (scenario == "yaw-right"). | Can change which calls and state updates execute. | Enclosing implementation |
| 72 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 73 | state.axis_vyaw = -1.0F; | Assignment / declaration | Sets or initializes state with state.axis_vyaw = -1.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 74 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 75 | else if (scenario == "combined") | Branch, loop or handler | Controls the following block with else if (scenario == "combined"). | Can change which calls and state updates execute. | Enclosing implementation |
| 76 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 77 | state.axis_vx = -1.0F; | Assignment / declaration | Sets or initializes state with state.axis_vx = -1.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 78 | state.axis_vy = 1.0F; | Assignment / declaration | Sets or initializes state with state.axis_vy = 1.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 79 | state.axis_vyaw = 1.0F; | Assignment / declaration | Sets or initializes state with state.axis_vyaw = 1.0F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 80 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 81 | else if (scenario == "neutral") | Branch, loop or handler | Controls the following block with else if (scenario == "neutral"). | Can change which calls and state updates execute. | Enclosing implementation |
| 82 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 83 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 84 | else if (scenario == "deadman-off") | Branch, loop or handler | Controls the following block with else if (scenario == "deadman-off"). | Can change which calls and state updates execute. | Enclosing implementation |
| 85 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 86 | state.deadman_pressed = false; | Assignment / declaration | Sets or initializes state with state.deadman_pressed = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 87 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 88 | else if (scenario == "disconnect") | Branch, loop or handler | Controls the following block with else if (scenario == "disconnect"). | Can change which calls and state updates execute. | Enclosing implementation |
| 89 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 90 | state.connected = false; | Assignment / declaration | Sets or initializes state with state.connected = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 91 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 92 | else if (scenario == "read-error") | Branch, loop or handler | Controls the following block with else if (scenario == "read-error"). | Can change which calls and state updates execute. | Enclosing implementation |
| 93 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 94 | state.read_ok = false; | Assignment / declaration | Sets or initializes state with state.read_ok = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 95 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 96 | else | Branch, loop or handler | Controls the following block with else. | Can change which calls and state updates execute. | Enclosing implementation |
| 97 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 98 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 99 | &lt;&lt; "[FAIL] Unknown scenario" | JSX or markup | Contributes &lt;&lt; "[FAIL] Unknown scenario" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 100 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 101 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 102 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 103 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 104 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 105 | GamepadTeleopMapper mapper; | Statement / continuation | Contributes GamepadTeleopMapper mapper; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 106 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 107 | auto mapped = | Statement / continuation | Contributes auto mapped = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 108 | mapper.map(state); | Call, signature or argument list | Uses mapper.map in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | mapper.map |
| 109 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 110 | LocomotionSupervisorContext context; | Statement / continuation | Contributes LocomotionSupervisorContext context; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 111 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 112 | context.enable_hardware = true; | Assignment / declaration | Sets or initializes state with context.enable_hardware = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 113 | context.enable_commands = true; | Assignment / declaration | Sets or initializes state with context.enable_commands = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 114 | context.explicit_execute = true; | Assignment / declaration | Sets or initializes state with context.explicit_execute = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 115 | context.operator_deadman = | Statement / continuation | Contributes context.operator_deadman = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 116 | state.deadman_pressed; | Statement / continuation | Contributes state.deadman_pressed; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 117 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 118 | context.service_available = true; | Assignment / declaration | Sets or initializes state with context.service_available = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 119 | context.state_fresh = true; | Assignment / declaration | Sets or initializes state with context.state_fresh = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 120 | context.mode_query_valid = true; | Assignment / declaration | Sets or initializes state with context.mode_query_valid = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 121 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 122 | context.current_mode = | Statement / continuation | Contributes context.current_mode = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 123 | static_cast&lt;int&gt;( | Call, signature or argument list | Uses int&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | int&gt; |
| 124 | booster::robot::RobotMode::kWalking); | Statement / continuation | Contributes booster::robot::RobotMode::kWalking); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 125 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 126 | GamepadTeleopEvaluator evaluator; | Statement / continuation | Contributes GamepadTeleopEvaluator evaluator; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 127 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 128 | const auto decision = | Statement / continuation | Contributes const auto decision = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 129 | evaluator.evaluate( | Call, signature or argument list | Uses evaluator.evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | evaluator.evaluate |
| 130 | mapped, | Statement / continuation | Contributes mapped, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 131 | context); | Statement / continuation | Contributes context); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 132 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 133 | GamepadTeleopFormatter formatter; | Statement / continuation | Contributes GamepadTeleopFormatter formatter; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 134 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 135 | if (json) | Branch, loop or handler | Controls the following block with if (json). | Can change which calls and state updates execute. | Enclosing implementation |
| 136 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 137 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 138 | &lt;&lt; formatter.toJson( | Call, signature or argument list | Uses formatter.toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.toJson |
| 139 | decision) | Statement / continuation | Contributes decision) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 140 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 141 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 142 | else | Branch, loop or handler | Controls the following block with else. | Can change which calls and state updates execute. | Enclosing implementation |
| 143 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 144 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 145 | &lt;&lt; formatter.toText( | Call, signature or argument list | Uses formatter.toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.toText |
| 146 | decision); | Statement / continuation | Contributes decision); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 147 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 148 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 149 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 150 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-06bc28b634f08b"></a>

#### 10.1178 Booster_T2/tools/booster_gripper.cpp

- Package and format — · cpp · mode depends on caller. 70 lines.
- Role booster gripper — Project utility, simulated runtime, deployment or SDK inspection/motion probe.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/gripper_formatter.hpp](part_075.md#f-42dd1f31ef342b), [Booster_T2/include/booster_t2/gripper_service.hpp](part_075.md#f-f4aaecd7508214), [Booster_T2/include/booster_t2/mock_gripper_controller.hpp](part_075.md#f-5041279cf4097c).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <iostream>
    2  #include <string>
    3  
    4  #include "booster_t2/gripper_formatter.hpp"
    5  #include "booster_t2/gripper_service.hpp"
    6  #include "booster_t2/mock_gripper_controller.hpp"
    7  
    8  int main(int argc, char** argv)
    9  {
   10      bool json = false;
   11  
   12      for (int i = 1; i < argc; ++i)
   13      {
   14          if (
   15              std::string(argv[i]) ==
   16              "--json")
   17          {
   18              json = true;
   19          }
   20      }
   21  
   22      booster_t2::GripperRequest request;
   23  
   24      request.command.side =
   25          booster_t2::GripperSide::RIGHT;
   26  
   27      request.command.mode =
   28          booster_t2::GripperMode::POSITION;
   29  
   30      request.command.position = 500;
   31      request.command.force = 200;
   32      request.command.speed = 200;
   33  
   34      request.hardware_enabled = true;
   35      request.commands_enabled = true;
   36      request.explicit_execute = true;
   37      request.service_available = true;
   38      request.hand_catalog_available = true;
   39      request.compatible_gripper_confirmed = true;
   40      request.mode_query_valid = true;
   41      request.damping_mode = false;
   42  
   43      booster_t2::MockGripperController controller;
   44      booster_t2::GripperService service;
   45  
   46      const auto result =
   47          service.execute(
   48              controller,
   49              request);
   50  
   51      booster_t2::GripperFormatter formatter;
   52  
   53      if (json)
   54      {
   55          std::cout
   56              << formatter.toJson(result)
   57              << std::endl;
   58      }
   59      else
   60      {
   61          std::cout
   62              << formatter.toText(result);
   63      }
   64  
   65      return
   66          result.status ==
   67                  booster_t2::GripperStatus::SUCCESS
   68              ? 0
   69              : 1;
   70  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | #include "booster_t2/gripper_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/gripper_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include "booster_t2/gripper_service.hpp" | Preprocessor directive | Applies #include "booster_t2/gripper_service.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 | #include "booster_t2/mock_gripper_controller.hpp" | Preprocessor directive | Applies #include "booster_t2/mock_gripper_controller.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | int main(int argc, char** argv) | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | bool json = false; | Assignment / declaration | Sets or initializes state with bool json = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | for (int i = 1; i &lt; argc; ++i) | Branch, loop or handler | Controls the following block with for (int i = 1; i &lt; argc; ++i). | Can change which calls and state updates execute. | Enclosing implementation |
| 13 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 14 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 15 | std::string(argv[i]) == | Call, signature or argument list | Uses std::string in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::string |
| 16 | "--json") | Statement / continuation | Contributes "--json") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 | json = true; | Assignment / declaration | Sets or initializes state with json = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 19 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | booster_t2::GripperRequest request; | Statement / continuation | Contributes booster_t2::GripperRequest request; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | request.command.side = | Statement / continuation | Contributes request.command.side = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | booster_t2::GripperSide::RIGHT; | Statement / continuation | Contributes booster_t2::GripperSide::RIGHT; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | request.command.mode = | Statement / continuation | Contributes request.command.mode = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | booster_t2::GripperMode::POSITION; | Statement / continuation | Contributes booster_t2::GripperMode::POSITION; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | request.command.position = 500; | Assignment / declaration | Sets or initializes state with request.command.position = 500;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 31 | request.command.force = 200; | Assignment / declaration | Sets or initializes state with request.command.force = 200;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 32 | request.command.speed = 200; | Assignment / declaration | Sets or initializes state with request.command.speed = 200;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | request.hardware_enabled = true; | Assignment / declaration | Sets or initializes state with request.hardware_enabled = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 35 | request.commands_enabled = true; | Assignment / declaration | Sets or initializes state with request.commands_enabled = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 36 | request.explicit_execute = true; | Assignment / declaration | Sets or initializes state with request.explicit_execute = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 37 | request.service_available = true; | Assignment / declaration | Sets or initializes state with request.service_available = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 38 | request.hand_catalog_available = true; | Assignment / declaration | Sets or initializes state with request.hand_catalog_available = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 39 | request.compatible_gripper_confirmed = true; | Assignment / declaration | Sets or initializes state with request.compatible_gripper_confirmed = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 40 | request.mode_query_valid = true; | Assignment / declaration | Sets or initializes state with request.mode_query_valid = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 41 | request.damping_mode = false; | Assignment / declaration | Sets or initializes state with request.damping_mode = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | booster_t2::MockGripperController controller; | Statement / continuation | Contributes booster_t2::MockGripperController controller; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | booster_t2::GripperService service; | Statement / continuation | Contributes booster_t2::GripperService service; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | const auto result = | Statement / continuation | Contributes const auto result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | service.execute( | Call, signature or argument list | Uses service.execute in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.execute |
| 48 | controller, | Statement / continuation | Contributes controller, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | request); | Statement / continuation | Contributes request); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | booster_t2::GripperFormatter formatter; | Statement / continuation | Contributes booster_t2::GripperFormatter formatter; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | if (json) | Branch, loop or handler | Controls the following block with if (json). | Can change which calls and state updates execute. | Enclosing implementation |
| 54 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 55 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | &lt;&lt; formatter.toJson(result) | Call, signature or argument list | Uses formatter.toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.toJson |
| 57 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 58 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 59 | else | Branch, loop or handler | Controls the following block with else. | Can change which calls and state updates execute. | Enclosing implementation |
| 60 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 61 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | &lt;&lt; formatter.toText(result); | Call, signature or argument list | Uses formatter.toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.toText |
| 63 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 | return | Statement / continuation | Contributes return to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 | result.status == | Statement / continuation | Contributes result.status == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 | booster_t2::GripperStatus::SUCCESS | Statement / continuation | Contributes booster_t2::GripperStatus::SUCCESS to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | ? 0 | Statement / continuation | Contributes ? 0 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | : 1; | Statement / continuation | Contributes : 1; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-3969b0f057f4cb"></a>

#### 10.1179 Booster_T2/tools/booster_head_control.cpp

- Package and format — · cpp · mode depends on caller. 59 lines.
- Role booster head control — Project utility, simulated runtime, deployment or SDK inspection/motion probe.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/head_control_formatter.hpp](part_075.md#f-b52c20f481ff24), [Booster_T2/include/booster_t2/head_control_service.hpp](part_075.md#f-87c40baf0d9425).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <iostream>
    2  #include <string>
    3  
    4  #include "booster_t2/head_control_formatter.hpp"
    5  #include "booster_t2/head_control_service.hpp"
    6  
    7  int main(int argc, char** argv)
    8  {
    9      bool json = false;
   10  
   11      for (int i = 1; i < argc; ++i)
   12      {
   13          if (
   14              std::string(argv[i]) ==
   15              "--json")
   16          {
   17              json = true;
   18          }
   19      }
   20  
   21      booster_t2::HeadCommandRequest request;
   22  
   23      request.type =
   24          booster_t2::HeadCommandType::
   25              POSITION_WITH_TIME;
   26  
   27      request.pitch_rad = 0.10F;
   28      request.yaw_rad = 0.15F;
   29      request.time_millis = 1000;
   30  
   31      request.enable_hardware = true;
   32      request.enable_commands = true;
   33      request.explicit_execute = true;
   34  
   35      booster_t2::HeadControlService service;
   36  
   37      const auto result =
   38          service.executeMock(request);
   39  
   40      booster_t2::HeadControlFormatter formatter;
   41  
   42      if (json)
   43      {
   44          std::cout
   45              << formatter.toJson(result)
   46              << std::endl;
   47      }
   48      else
   49      {
   50          std::cout
   51              << formatter.toText(result);
   52      }
   53  
   54      return
   55          result.status ==
   56                  booster_t2::HeadCommandStatus::SUCCESS
   57              ? 0
   58              : 1;
   59  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | #include "booster_t2/head_control_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/head_control_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include "booster_t2/head_control_service.hpp" | Preprocessor directive | Applies #include "booster_t2/head_control_service.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | int main(int argc, char** argv) | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | bool json = false; | Assignment / declaration | Sets or initializes state with bool json = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | for (int i = 1; i &lt; argc; ++i) | Branch, loop or handler | Controls the following block with for (int i = 1; i &lt; argc; ++i). | Can change which calls and state updates execute. | Enclosing implementation |
| 12 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 14 | std::string(argv[i]) == | Call, signature or argument list | Uses std::string in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::string |
| 15 | "--json") | Statement / continuation | Contributes "--json") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 17 | json = true; | Assignment / declaration | Sets or initializes state with json = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 18 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 19 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | booster_t2::HeadCommandRequest request; | Statement / continuation | Contributes booster_t2::HeadCommandRequest request; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | request.type = | Statement / continuation | Contributes request.type = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | booster_t2::HeadCommandType:: | Statement / continuation | Contributes booster_t2::HeadCommandType:: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | POSITION_WITH_TIME; | Statement / continuation | Contributes POSITION_WITH_TIME; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | request.pitch_rad = 0.10F; | Assignment / declaration | Sets or initializes state with request.pitch_rad = 0.10F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 28 | request.yaw_rad = 0.15F; | Assignment / declaration | Sets or initializes state with request.yaw_rad = 0.15F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 29 | request.time_millis = 1000; | Assignment / declaration | Sets or initializes state with request.time_millis = 1000;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | request.enable_hardware = true; | Assignment / declaration | Sets or initializes state with request.enable_hardware = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 32 | request.enable_commands = true; | Assignment / declaration | Sets or initializes state with request.enable_commands = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 33 | request.explicit_execute = true; | Assignment / declaration | Sets or initializes state with request.explicit_execute = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | booster_t2::HeadControlService service; | Statement / continuation | Contributes booster_t2::HeadControlService service; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | const auto result = | Statement / continuation | Contributes const auto result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | service.executeMock(request); | Call, signature or argument list | Uses service.executeMock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.executeMock |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | booster_t2::HeadControlFormatter formatter; | Statement / continuation | Contributes booster_t2::HeadControlFormatter formatter; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | if (json) | Branch, loop or handler | Controls the following block with if (json). | Can change which calls and state updates execute. | Enclosing implementation |
| 43 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 44 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | &lt;&lt; formatter.toJson(result) | Call, signature or argument list | Uses formatter.toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.toJson |
| 46 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 47 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 48 | else | Branch, loop or handler | Controls the following block with else. | Can change which calls and state updates execute. | Enclosing implementation |
| 49 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 50 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | &lt;&lt; formatter.toText(result); | Call, signature or argument list | Uses formatter.toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.toText |
| 52 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | return | Statement / continuation | Contributes return to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | result.status == | Statement / continuation | Contributes result.status == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | booster_t2::HeadCommandStatus::SUCCESS | Statement / continuation | Contributes booster_t2::HeadCommandStatus::SUCCESS to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | ? 0 | Statement / continuation | Contributes ? 0 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | : 1; | Statement / continuation | Contributes : 1; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-568589e4e406b0"></a>

#### 10.1180 Booster_T2/tools/booster_imu.cpp

- Package and format — · cpp · mode depends on caller. 66 lines.
- Role booster imu — Project utility, simulated runtime, deployment or SDK inspection/motion probe.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/imu_formatter.hpp](part_075.md#f-5bc658e010c99a), [Booster_T2/include/booster_t2/imu_monitor.hpp](part_075.md#f-1c4a1bb03e568b), [Booster_T2/include/booster_t2/imu_service.hpp](part_075.md#f-70a85e39a78feb), [Booster_T2/include/booster_t2/imu_validator.hpp](part_075.md#f-efae96ae2fe425).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <iostream>
    2  #include <string>
    3  
    4  #include "booster_t2/imu_formatter.hpp"
    5  #include "booster_t2/imu_monitor.hpp"
    6  #include "booster_t2/imu_service.hpp"
    7  #include "booster_t2/imu_validator.hpp"
    8  
    9  int main(int argc, char** argv)
   10  {
   11      bool json = false;
   12  
   13      if (
   14          argc >= 2 &&
   15          std::string(argv[1]) ==
   16              "--json")
   17      {
   18          json = true;
   19      }
   20  
   21      booster_t2::ImuService service;
   22  
   23      const auto sample =
   24          service.read(
   25              booster_t2::StartupProfile::MOCK);
   26  
   27      booster_t2::ImuMonitor monitor(
   28          1000000000ULL);
   29  
   30      const auto status =
   31          monitor.evaluate(
   32              sample,
   33              1200000000ULL);
   34  
   35      booster_t2::ImuValidator validator;
   36  
   37      const auto validation =
   38          validator.validate(sample);
   39  
   40      booster_t2::ImuFormatter formatter;
   41  
   42      if (json)
   43      {
   44          std::cout
   45              << formatter.toJson(
   46                     sample,
   47                     status,
   48                     validation)
   49              << std::endl;
   50      }
   51      else
   52      {
   53          std::cout
   54              << formatter.toText(
   55                     sample,
   56                     status,
   57                     validation);
   58      }
   59  
   60      return
   61          status.health ==
   62                      booster_t2::ImuHealth::OK &&
   63                  validation.overall_valid
   64              ? 0
   65              : 1;
   66  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | #include "booster_t2/imu_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/imu_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include "booster_t2/imu_monitor.hpp" | Preprocessor directive | Applies #include "booster_t2/imu_monitor.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 | #include "booster_t2/imu_service.hpp" | Preprocessor directive | Applies #include "booster_t2/imu_service.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 | #include "booster_t2/imu_validator.hpp" | Preprocessor directive | Applies #include "booster_t2/imu_validator.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | int main(int argc, char** argv) | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | bool json = false; | Assignment / declaration | Sets or initializes state with bool json = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 14 | argc &gt;= 2 && | Statement / continuation | Contributes argc &gt;= 2 && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | std::string(argv[1]) == | Call, signature or argument list | Uses std::string in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::string |
| 16 | "--json") | Statement / continuation | Contributes "--json") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 | json = true; | Assignment / declaration | Sets or initializes state with json = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 19 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | booster_t2::ImuService service; | Statement / continuation | Contributes booster_t2::ImuService service; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | const auto sample = | Statement / continuation | Contributes const auto sample = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | service.read( | Call, signature or argument list | Uses service.read in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.read |
| 25 | booster_t2::StartupProfile::MOCK); | Statement / continuation | Contributes booster_t2::StartupProfile::MOCK); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | booster_t2::ImuMonitor monitor( | Call, signature or argument list | Uses monitor in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | monitor |
| 28 | 1000000000ULL); | Statement / continuation | Contributes 1000000000ULL); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | const auto status = | Statement / continuation | Contributes const auto status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | monitor.evaluate( | Call, signature or argument list | Uses monitor.evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | monitor.evaluate |
| 32 | sample, | Statement / continuation | Contributes sample, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | 1200000000ULL); | Statement / continuation | Contributes 1200000000ULL); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | booster_t2::ImuValidator validator; | Statement / continuation | Contributes booster_t2::ImuValidator validator; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | const auto validation = | Statement / continuation | Contributes const auto validation = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | validator.validate(sample); | Call, signature or argument list | Uses validator.validate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | validator.validate |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | booster_t2::ImuFormatter formatter; | Statement / continuation | Contributes booster_t2::ImuFormatter formatter; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | if (json) | Branch, loop or handler | Controls the following block with if (json). | Can change which calls and state updates execute. | Enclosing implementation |
| 43 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 44 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | &lt;&lt; formatter.toJson( | Call, signature or argument list | Uses formatter.toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.toJson |
| 46 | sample, | Statement / continuation | Contributes sample, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | status, | Statement / continuation | Contributes status, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | validation) | Statement / continuation | Contributes validation) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 50 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 51 | else | Branch, loop or handler | Controls the following block with else. | Can change which calls and state updates execute. | Enclosing implementation |
| 52 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 53 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | &lt;&lt; formatter.toText( | Call, signature or argument list | Uses formatter.toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.toText |
| 55 | sample, | Statement / continuation | Contributes sample, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | status, | Statement / continuation | Contributes status, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | validation); | Statement / continuation | Contributes validation); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | return | Statement / continuation | Contributes return to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | status.health == | Statement / continuation | Contributes status.health == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | booster_t2::ImuHealth::OK && | Statement / continuation | Contributes booster_t2::ImuHealth::OK && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 | validation.overall_valid | Statement / continuation | Contributes validation.overall_valid to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | ? 0 | Statement / continuation | Contributes ? 0 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | : 1; | Statement / continuation | Contributes : 1; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-100fcfdf229fa9"></a>

#### 10.1181 Booster_T2/tools/booster_keyboard_map.cpp

- Package and format — · cpp · mode depends on caller. 115 lines.
- Role booster keyboard map — Project utility, simulated runtime, deployment or SDK inspection/motion probe.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/keyboard_teleop_evaluator.hpp](part_075.md#f-3d7638e3965126), [Booster_T2/include/booster_t2/keyboard_teleop_formatter.hpp](part_075.md#f-b450c234b6580c), [Booster_T2/include/booster_t2/keyboard_teleop_mapper.hpp](part_075.md#f-a66c543dcdb0e4).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <iostream>
    2  #include <string>
    3  
    4  #include <booster/robot/common/robot_shared.hpp>
    5  
    6  #include "booster_t2/keyboard_teleop_evaluator.hpp"
    7  #include "booster_t2/keyboard_teleop_formatter.hpp"
    8  #include "booster_t2/keyboard_teleop_mapper.hpp"
    9  
   10  int main(
   11      int argc,
   12      char** argv)
   13  {
   14      using namespace booster_t2;
   15  
   16      if (argc < 2)
   17      {
   18          std::cout
   19              << "Usage: "
   20              << argv[0]
   21              << " <w|s|a|d|q|e|space|esc> [--json]"
   22              << std::endl;
   23  
   24          return 1;
   25      }
   26  
   27      const std::string token =
   28          argv[1];
   29  
   30      bool json = false;
   31  
   32      for (
   33          int i = 2;
   34          i < argc;
   35          ++i)
   36      {
   37          if (
   38              std::string(argv[i]) ==
   39              "--json")
   40          {
   41              json = true;
   42          }
   43      }
   44  
   45      char key = '\0';
   46  
   47      if (token == "space")
   48      {
   49          key = ' ';
   50      }
   51      else if (token == "esc")
   52      {
   53          key = 27;
   54      }
   55      else if (token.size() == 1)
   56      {
   57          key = token[0];
   58      }
   59      else
   60      {
   61          std::cerr
   62              << "[FAIL] Invalid key token"
   63              << std::endl;
   64  
   65          return 1;
   66      }
   67  
   68      KeyboardTeleopMapper mapper;
   69  
   70      const auto event =
   71          mapper.map(key);
   72  
   73      LocomotionSupervisorContext context;
   74  
   75      context.enable_hardware = true;
   76      context.enable_commands = true;
   77      context.explicit_execute = true;
   78      context.operator_deadman = true;
   79      context.service_available = true;
   80      context.state_fresh = true;
   81      context.mode_query_valid = true;
   82  
   83      context.current_mode =
   84          static_cast<int>(
   85              booster::robot::RobotMode::kWalking);
   86  
   87      KeyboardTeleopEvaluator evaluator;
   88  
   89      const auto decision =
   90          evaluator.evaluate(
   91              event,
   92              context);
   93  
   94      KeyboardTeleopFormatter formatter;
   95  
   96      if (json)
   97      {
   98          std::cout
   99              << formatter.toJson(
  100                     decision)
  101              << std::endl;
  102      }
  103      else
  104      {
  105          std::cout
  106              << formatter.toText(
  107                     decision);
  108      }
  109  
  110      return
  111          event.action ==
  112              KeyboardTeleopAction::INVALID
  113              ? 2
  114              : 0;
  115  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | #include &lt;booster/robot/common/robot_shared.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/common/robot_shared.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | #include "booster_t2/keyboard_teleop_evaluator.hpp" | Preprocessor directive | Applies #include "booster_t2/keyboard_teleop_evaluator.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 | #include "booster_t2/keyboard_teleop_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/keyboard_teleop_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 8 | #include "booster_t2/keyboard_teleop_mapper.hpp" | Preprocessor directive | Applies #include "booster_t2/keyboard_teleop_mapper.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | int main( | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 11 | int argc, | Statement / continuation | Contributes int argc, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | char** argv) | Statement / continuation | Contributes char** argv) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 14 | using namespace booster_t2; | Type, namespace or function declaration | Introduces using namespace booster_t2;. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | if (argc &lt; 2) | Branch, loop or handler | Controls the following block with if (argc &lt; 2). | Can change which calls and state updates execute. | Enclosing implementation |
| 17 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | &lt;&lt; "Usage: " | JSX or markup | Contributes &lt;&lt; "Usage: " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 20 | &lt;&lt; argv[0] | JSX or markup | Contributes &lt;&lt; argv[0] to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 21 | &lt;&lt; " &lt;w\|s\|a\|d\|q\|e\|space\|esc&gt; [--json]" | JSX or markup | Contributes &lt;&lt; " &lt;w\|s\|a\|d\|q\|e\|space\|esc&gt; [--json]" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 22 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 25 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | const std::string token = | Statement / continuation | Contributes const std::string token = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | argv[1]; | Statement / continuation | Contributes argv[1]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | bool json = false; | Assignment / declaration | Sets or initializes state with bool json = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | for ( | Branch, loop or handler | Controls the following block with for (. | Can change which calls and state updates execute. | Enclosing implementation |
| 33 | int i = 2; | Assignment / declaration | Sets or initializes state with int i = 2;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 34 | i &lt; argc; | Statement / continuation | Contributes i &lt; argc; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | ++i) | Statement / continuation | Contributes ++i) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 37 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 38 | std::string(argv[i]) == | Call, signature or argument list | Uses std::string in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::string |
| 39 | "--json") | Statement / continuation | Contributes "--json") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 41 | json = true; | Assignment / declaration | Sets or initializes state with json = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 42 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 43 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | char key = '\\0'; | Assignment / declaration | Sets or initializes state with char key = '\\0';. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | if (token == "space") | Branch, loop or handler | Controls the following block with if (token == "space"). | Can change which calls and state updates execute. | Enclosing implementation |
| 48 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 49 | key = ' '; | Assignment / declaration | Sets or initializes state with key = ' ';. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 50 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 51 | else if (token == "esc") | Branch, loop or handler | Controls the following block with else if (token == "esc"). | Can change which calls and state updates execute. | Enclosing implementation |
| 52 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 53 | key = 27; | Assignment / declaration | Sets or initializes state with key = 27;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 54 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 55 | else if (token.size() == 1) | Branch, loop or handler | Controls the following block with else if (token.size() == 1). | Can change which calls and state updates execute. | Enclosing implementation |
| 56 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 57 | key = token[0]; | Assignment / declaration | Sets or initializes state with key = token[0];. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 58 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 59 | else | Branch, loop or handler | Controls the following block with else. | Can change which calls and state updates execute. | Enclosing implementation |
| 60 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 61 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | &lt;&lt; "[FAIL] Invalid key token" | JSX or markup | Contributes &lt;&lt; "[FAIL] Invalid key token" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 63 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 66 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 67 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 68 | KeyboardTeleopMapper mapper; | Statement / continuation | Contributes KeyboardTeleopMapper mapper; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | const auto event = | Statement / continuation | Contributes const auto event = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | mapper.map(key); | Call, signature or argument list | Uses mapper.map in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | mapper.map |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 | LocomotionSupervisorContext context; | Statement / continuation | Contributes LocomotionSupervisorContext context; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 | context.enable_hardware = true; | Assignment / declaration | Sets or initializes state with context.enable_hardware = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 76 | context.enable_commands = true; | Assignment / declaration | Sets or initializes state with context.enable_commands = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 77 | context.explicit_execute = true; | Assignment / declaration | Sets or initializes state with context.explicit_execute = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 78 | context.operator_deadman = true; | Assignment / declaration | Sets or initializes state with context.operator_deadman = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 79 | context.service_available = true; | Assignment / declaration | Sets or initializes state with context.service_available = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 80 | context.state_fresh = true; | Assignment / declaration | Sets or initializes state with context.state_fresh = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 81 | context.mode_query_valid = true; | Assignment / declaration | Sets or initializes state with context.mode_query_valid = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 | context.current_mode = | Statement / continuation | Contributes context.current_mode = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 | static_cast&lt;int&gt;( | Call, signature or argument list | Uses int&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | int&gt; |
| 85 | booster::robot::RobotMode::kWalking); | Statement / continuation | Contributes booster::robot::RobotMode::kWalking); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 86 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 87 | KeyboardTeleopEvaluator evaluator; | Statement / continuation | Contributes KeyboardTeleopEvaluator evaluator; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 | const auto decision = | Statement / continuation | Contributes const auto decision = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 90 | evaluator.evaluate( | Call, signature or argument list | Uses evaluator.evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | evaluator.evaluate |
| 91 | event, | Statement / continuation | Contributes event, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 92 | context); | Statement / continuation | Contributes context); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 93 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 94 | KeyboardTeleopFormatter formatter; | Statement / continuation | Contributes KeyboardTeleopFormatter formatter; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 95 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 96 | if (json) | Branch, loop or handler | Controls the following block with if (json). | Can change which calls and state updates execute. | Enclosing implementation |
| 97 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 98 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 99 | &lt;&lt; formatter.toJson( | Call, signature or argument list | Uses formatter.toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.toJson |
| 100 | decision) | Statement / continuation | Contributes decision) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 101 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 102 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 103 | else | Branch, loop or handler | Controls the following block with else. | Can change which calls and state updates execute. | Enclosing implementation |
| 104 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 105 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 106 | &lt;&lt; formatter.toText( | Call, signature or argument list | Uses formatter.toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.toText |
| 107 | decision); | Statement / continuation | Contributes decision); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 108 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 109 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 110 | return | Statement / continuation | Contributes return to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 111 | event.action == | Statement / continuation | Contributes event.action == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 112 | KeyboardTeleopAction::INVALID | Statement / continuation | Contributes KeyboardTeleopAction::INVALID to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 113 | ? 2 | Statement / continuation | Contributes ? 2 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 114 | : 0; | Statement / continuation | Contributes : 0; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 115 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-750406533660a8"></a>

#### 10.1182 Booster_T2/tools/booster_keyboard_teleop.cpp

- Package and format — · cpp · mode depends on caller. 174 lines.
- Role booster keyboard teleop — Project utility, simulated runtime, deployment or SDK inspection/motion probe.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/keyboard_teleop_evaluator.hpp](part_075.md#f-3d7638e3965126), [Booster_T2/include/booster_t2/keyboard_teleop_formatter.hpp](part_075.md#f-b450c234b6580c), [Booster_T2/include/booster_t2/keyboard_teleop_mapper.hpp](part_075.md#f-a66c543dcdb0e4).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <iostream>
    2  
    3  #include <termios.h>
    4  #include <unistd.h>
    5  
    6  #include <booster/robot/common/robot_shared.hpp>
    7  
    8  #include "booster_t2/keyboard_teleop_evaluator.hpp"
    9  #include "booster_t2/keyboard_teleop_formatter.hpp"
   10  #include "booster_t2/keyboard_teleop_mapper.hpp"
   11  
   12  namespace {
   13  
   14  class TerminalRawMode
   15  {
   16  public:
   17      TerminalRawMode()
   18      {
   19          if (!isatty(STDIN_FILENO))
   20          {
   21              return;
   22          }
   23  
   24          if (
   25              tcgetattr(
   26                  STDIN_FILENO,
   27                  &original_) != 0)
   28          {
   29              return;
   30          }
   31  
   32          termios raw =
   33              original_;
   34  
   35          raw.c_lflag &=
   36              static_cast<tcflag_t>(
   37                  ~(ICANON | ECHO));
   38  
   39          raw.c_cc[VMIN] = 1;
   40          raw.c_cc[VTIME] = 0;
   41  
   42          if (
   43              tcsetattr(
   44                  STDIN_FILENO,
   45                  TCSANOW,
   46                  &raw) == 0)
   47          {
   48              active_ = true;
   49          }
   50      }
   51  
   52      ~TerminalRawMode()
   53      {
   54          restore();
   55      }
   56  
   57      void restore()
   58      {
   59          if (active_)
   60          {
   61              tcsetattr(
   62                  STDIN_FILENO,
   63                  TCSANOW,
   64                  &original_);
   65  
   66              active_ = false;
   67          }
   68      }
   69  
   70  private:
   71      termios original_{};
   72      bool active_ = false;
   73  };
   74  
   75  }  // namespace
   76  
   77  int main()
   78  {
   79      using namespace booster_t2;
   80  
   81      std::cout
   82          << "============================================================\n"
   83          << " BOOSTER T2 KEYBOARD TELEOP — MOCK MODE\n"
   84          << " NO ROBOT COMMANDS ARE SENT\n"
   85          << "============================================================\n"
   86          << " W/S     forward/backward\n"
   87          << " A/D     left/right\n"
   88          << " Q/E     yaw left/right\n"
   89          << " SPACE   stop\n"
   90          << " X/ESC   stop and quit\n"
   91          << "============================================================\n"
   92          << std::flush;
   93  
   94      KeyboardTeleopMapper mapper;
   95      KeyboardTeleopEvaluator evaluator;
   96      KeyboardTeleopFormatter formatter;
   97  
   98      /*
   99       * Synthetic authorized context.
  100       * This executable has no B1LocoClient and cannot move hardware.
  101       */
  102      LocomotionSupervisorContext context;
  103  
  104      context.enable_hardware = true;
  105      context.enable_commands = true;
  106      context.explicit_execute = true;
  107      context.operator_deadman = true;
  108      context.service_available = true;
  109      context.state_fresh = true;
  110      context.mode_query_valid = true;
  111  
  112      context.current_mode =
  113          static_cast<int>(
  114              booster::robot::RobotMode::kWalking);
  115  
  116      TerminalRawMode terminal;
  117  
  118      while (true)
  119      {
  120          char key = '\0';
  121  
  122          const ssize_t n =
  123              ::read(
  124                  STDIN_FILENO,
  125                  &key,
  126                  1);
  127  
  128          if (n != 1)
  129          {
  130              std::cout
  131                  << "\n[STOP] input unavailable"
  132                  << std::endl;
  133  
  134              break;
  135          }
  136  
  137          const auto event =
  138              mapper.map(key);
  139  
  140          const auto decision =
  141              evaluator.evaluate(
  142                  event,
  143                  context);
  144  
  145          if (
  146              event.action !=
  147              KeyboardTeleopAction::INVALID)
  148          {
  149              std::cout
  150                  << "\n"
  151                  << formatter.toText(
  152                         decision)
  153                  << std::flush;
  154          }
  155  
  156          if (decision.stop_required)
  157          {
  158              std::cout
  159                  << "mock_zero_command=(0,0,0)\n"
  160                  << std::flush;
  161          }
  162  
  163          if (decision.quit_requested)
  164          {
  165              break;
  166          }
  167      }
  168  
  169      std::cout
  170          << "\n[PASS] mock keyboard teleop closed with zero-stop intent"
  171          << std::endl;
  172  
  173      return 0;
  174  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | #include &lt;termios.h&gt; | Preprocessor directive | Applies #include &lt;termios.h&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 | #include &lt;unistd.h&gt; | Preprocessor directive | Applies #include &lt;unistd.h&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | #include &lt;booster/robot/common/robot_shared.hpp&gt; | Preprocessor directive | Applies #include &lt;booster/robot/common/robot_shared.hpp&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | #include "booster_t2/keyboard_teleop_evaluator.hpp" | Preprocessor directive | Applies #include "booster_t2/keyboard_teleop_evaluator.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 9 | #include "booster_t2/keyboard_teleop_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/keyboard_teleop_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 10 | #include "booster_t2/keyboard_teleop_mapper.hpp" | Preprocessor directive | Applies #include "booster_t2/keyboard_teleop_mapper.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | namespace { | Type, namespace or function declaration | Introduces namespace {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | class TerminalRawMode | Type, namespace or function declaration | Introduces class TerminalRawMode. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 15 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 16 | public: | Statement / continuation | Contributes public: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | TerminalRawMode() | Call, signature or argument list | Uses TerminalRawMode in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | TerminalRawMode |
| 18 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 19 | if (!isatty(STDIN_FILENO)) | Branch, loop or handler | Controls the following block with if (!isatty(STDIN_FILENO)). | Can change which calls and state updates execute. | Enclosing implementation |
| 20 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 | return; | Statement / continuation | Contributes return; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 25 | tcgetattr( | Call, signature or argument list | Uses tcgetattr in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | tcgetattr |
| 26 | STDIN_FILENO, | Statement / continuation | Contributes STDIN_FILENO, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | &original_) != 0) | Statement / continuation | Contributes &original_) != 0) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 29 | return; | Statement / continuation | Contributes return; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | termios raw = | Statement / continuation | Contributes termios raw = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | original_; | Statement / continuation | Contributes original_; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | raw.c_lflag &= | Statement / continuation | Contributes raw.c_lflag &= to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | static_cast&lt;tcflag_t&gt;( | Call, signature or argument list | Uses tcflag_t&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | tcflag_t&gt; |
| 37 | ~(ICANON \| ECHO)); | Statement / continuation | Contributes ~(ICANON \| ECHO)); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | raw.c_cc[VMIN] = 1; | Assignment / declaration | Sets or initializes state with raw.c_cc[VMIN] = 1;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 40 | raw.c_cc[VTIME] = 0; | Assignment / declaration | Sets or initializes state with raw.c_cc[VTIME] = 0;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 43 | tcsetattr( | Call, signature or argument list | Uses tcsetattr in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | tcsetattr |
| 44 | STDIN_FILENO, | Statement / continuation | Contributes STDIN_FILENO, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | TCSANOW, | Statement / continuation | Contributes TCSANOW, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | &raw) == 0) | Statement / continuation | Contributes &raw) == 0) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 48 | active_ = true; | Assignment / declaration | Sets or initializes state with active_ = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 49 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 50 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | ~TerminalRawMode() | Call, signature or argument list | Uses TerminalRawMode in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | TerminalRawMode |
| 53 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 54 | restore(); | Call, signature or argument list | Uses restore in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | restore |
| 55 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | void restore() | Call, signature or argument list | Uses restore in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | restore |
| 58 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 59 | if (active_) | Branch, loop or handler | Controls the following block with if (active_). | Can change which calls and state updates execute. | Enclosing implementation |
| 60 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 61 | tcsetattr( | Call, signature or argument list | Uses tcsetattr in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | tcsetattr |
| 62 | STDIN_FILENO, | Statement / continuation | Contributes STDIN_FILENO, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 | TCSANOW, | Statement / continuation | Contributes TCSANOW, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | &original_); | Statement / continuation | Contributes &original_); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | active_ = false; | Assignment / declaration | Sets or initializes state with active_ = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 67 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 68 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | private: | Statement / continuation | Contributes private: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | termios original_{}; | Statement / continuation | Contributes termios original_{}; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 | bool active_ = false; | Assignment / declaration | Sets or initializes state with bool active_ = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 73 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 | }  // namespace | Statement / continuation | Contributes } // namespace to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 | int main() | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 78 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 79 | using namespace booster_t2; | Type, namespace or function declaration | Introduces using namespace booster_t2;. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 80 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 81 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 82 | &lt;&lt; "============================================================\\n" | JSX or markup | Contributes &lt;&lt; "============================================================\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 83 | &lt;&lt; " BOOSTER T2 KEYBOARD TELEOP — MOCK MODE\\n" | JSX or markup | Contributes &lt;&lt; " BOOSTER T2 KEYBOARD TELEOP — MOCK MODE\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 84 | &lt;&lt; " NO ROBOT COMMANDS ARE SENT\\n" | JSX or markup | Contributes &lt;&lt; " NO ROBOT COMMANDS ARE SENT\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 85 | &lt;&lt; "============================================================\\n" | JSX or markup | Contributes &lt;&lt; "============================================================\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 86 | &lt;&lt; " W/S     forward/backward\\n" | JSX or markup | Contributes &lt;&lt; " W/S forward/backward\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 87 | &lt;&lt; " A/D     left/right\\n" | JSX or markup | Contributes &lt;&lt; " A/D left/right\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 88 | &lt;&lt; " Q/E     yaw left/right\\n" | JSX or markup | Contributes &lt;&lt; " Q/E yaw left/right\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 89 | &lt;&lt; " SPACE   stop\\n" | JSX or markup | Contributes &lt;&lt; " SPACE stop\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 90 | &lt;&lt; " X/ESC   stop and quit\\n" | JSX or markup | Contributes &lt;&lt; " X/ESC stop and quit\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 91 | &lt;&lt; "============================================================\\n" | JSX or markup | Contributes &lt;&lt; "============================================================\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 92 | &lt;&lt; std::flush; | JSX or markup | Contributes &lt;&lt; std::flush; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 93 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 94 | KeyboardTeleopMapper mapper; | Statement / continuation | Contributes KeyboardTeleopMapper mapper; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 95 | KeyboardTeleopEvaluator evaluator; | Statement / continuation | Contributes KeyboardTeleopEvaluator evaluator; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 96 | KeyboardTeleopFormatter formatter; | Statement / continuation | Contributes KeyboardTeleopFormatter formatter; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 99 | * Synthetic authorized context. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 100 | * This executable has no B1LocoClient and cannot move hardware. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 101 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 102 | LocomotionSupervisorContext context; | Statement / continuation | Contributes LocomotionSupervisorContext context; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 | context.enable_hardware = true; | Assignment / declaration | Sets or initializes state with context.enable_hardware = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 105 | context.enable_commands = true; | Assignment / declaration | Sets or initializes state with context.enable_commands = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 106 | context.explicit_execute = true; | Assignment / declaration | Sets or initializes state with context.explicit_execute = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 107 | context.operator_deadman = true; | Assignment / declaration | Sets or initializes state with context.operator_deadman = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 108 | context.service_available = true; | Assignment / declaration | Sets or initializes state with context.service_available = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 109 | context.state_fresh = true; | Assignment / declaration | Sets or initializes state with context.state_fresh = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 110 | context.mode_query_valid = true; | Assignment / declaration | Sets or initializes state with context.mode_query_valid = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 111 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 112 | context.current_mode = | Statement / continuation | Contributes context.current_mode = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 113 | static_cast&lt;int&gt;( | Call, signature or argument list | Uses int&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | int&gt; |
| 114 | booster::robot::RobotMode::kWalking); | Statement / continuation | Contributes booster::robot::RobotMode::kWalking); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 115 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 116 | TerminalRawMode terminal; | Statement / continuation | Contributes TerminalRawMode terminal; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 117 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 118 | while (true) | Branch, loop or handler | Controls the following block with while (true). | Can change which calls and state updates execute. | Enclosing implementation |
| 119 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 120 | char key = '\\0'; | Assignment / declaration | Sets or initializes state with char key = '\\0';. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 121 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 122 | const ssize_t n = | Statement / continuation | Contributes const ssize_t n = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 123 | ::read( | Call, signature or argument list | Uses ::read in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ::read |
| 124 | STDIN_FILENO, | Statement / continuation | Contributes STDIN_FILENO, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 125 | &key, | Statement / continuation | Contributes &key, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 126 | 1); | Statement / continuation | Contributes 1); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 127 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 128 | if (n != 1) | Branch, loop or handler | Controls the following block with if (n != 1). | Can change which calls and state updates execute. | Enclosing implementation |
| 129 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 130 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 131 | &lt;&lt; "\\n[STOP] input unavailable" | JSX or markup | Contributes &lt;&lt; "\\n[STOP] input unavailable" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 132 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 133 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 134 | break; | Control transfer | Executes break; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 135 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 136 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 137 | const auto event = | Statement / continuation | Contributes const auto event = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 138 | mapper.map(key); | Call, signature or argument list | Uses mapper.map in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | mapper.map |
| 139 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 140 | const auto decision = | Statement / continuation | Contributes const auto decision = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 141 | evaluator.evaluate( | Call, signature or argument list | Uses evaluator.evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | evaluator.evaluate |
| 142 | event, | Statement / continuation | Contributes event, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 143 | context); | Statement / continuation | Contributes context); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 144 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 145 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 146 | event.action != | Statement / continuation | Contributes event.action != to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 147 | KeyboardTeleopAction::INVALID) | Statement / continuation | Contributes KeyboardTeleopAction::INVALID) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 148 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 149 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 150 | &lt;&lt; "\\n" | JSX or markup | Contributes &lt;&lt; "\\n" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 151 | &lt;&lt; formatter.toText( | Call, signature or argument list | Uses formatter.toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.toText |
| 152 | decision) | Statement / continuation | Contributes decision) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 153 | &lt;&lt; std::flush; | JSX or markup | Contributes &lt;&lt; std::flush; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 154 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 155 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 156 | if (decision.stop_required) | Branch, loop or handler | Controls the following block with if (decision.stop_required). | Can change which calls and state updates execute. | Enclosing implementation |
| 157 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 158 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 159 | &lt;&lt; "mock_zero_command=(0,0,0)\\n" | Assignment / declaration | Sets or initializes state with &lt;&lt; "mock_zero_command=(0,0,0)\\n". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 160 | &lt;&lt; std::flush; | JSX or markup | Contributes &lt;&lt; std::flush; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 161 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 162 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 163 | if (decision.quit_requested) | Branch, loop or handler | Controls the following block with if (decision.quit_requested). | Can change which calls and state updates execute. | Enclosing implementation |
| 164 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 165 | break; | Control transfer | Executes break; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 166 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 167 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 168 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 169 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 170 | &lt;&lt; "\\n[PASS] mock keyboard teleop closed with zero-stop intent" | JSX or markup | Contributes &lt;&lt; "\\n[PASS] mock keyboard teleop closed with zero-stop intent" to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 171 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 172 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 173 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 174 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-ef4880a407ad70"></a>

#### 10.1183 Booster_T2/tools/booster_lateral_motion.cpp

- Package and format — · cpp · mode depends on caller. 69 lines.
- Role booster lateral motion — Project utility, simulated runtime, deployment or SDK inspection/motion probe.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/lateral_motion_formatter.hpp](part_075.md#f-dc9101169615fb), [Booster_T2/include/booster_t2/lateral_motion_service.hpp](part_075.md#f-9c4bf6a7f34ffb).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <iostream>
    2  #include <string>
    3  
    4  #include "booster_t2/lateral_motion_formatter.hpp"
    5  #include "booster_t2/lateral_motion_service.hpp"
    6  
    7  int main(int argc, char** argv)
    8  {
    9      booster_t2::LateralDirection direction =
   10          booster_t2::LateralDirection::LEFT;
   11  
   12      bool json = false;
   13  
   14      for (int i = 1; i < argc; ++i)
   15      {
   16          const std::string arg =
   17              argv[i];
   18  
   19          if (arg == "--right")
   20          {
   21              direction =
   22                  booster_t2::LateralDirection::RIGHT;
   23          }
   24          else if (arg == "--left")
   25          {
   26              direction =
   27                  booster_t2::LateralDirection::LEFT;
   28          }
   29          else if (arg == "--json")
   30          {
   31              json = true;
   32          }
   33      }
   34  
   35      booster_t2::LateralMotionRequest request;
   36  
   37      request.direction = direction;
   38      request.speed_mps = 0.10F;
   39      request.duration_ms = 1000;
   40  
   41      request.enable_hardware = true;
   42      request.enable_commands = true;
   43      request.explicit_execute = true;
   44  
   45      booster_t2::LateralMotionService service;
   46  
   47      const auto result =
   48          service.executeMock(request);
   49  
   50      booster_t2::LateralMotionFormatter formatter;
   51  
   52      if (json)
   53      {
   54          std::cout
   55              << formatter.toJson(result)
   56              << std::endl;
   57      }
   58      else
   59      {
   60          std::cout
   61              << formatter.toText(result);
   62      }
   63  
   64      return
   65          result.status ==
   66                  booster_t2::LateralMotionStatus::SUCCESS
   67              ? 0
   68              : 1;
   69  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | #include "booster_t2/lateral_motion_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/lateral_motion_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include "booster_t2/lateral_motion_service.hpp" | Preprocessor directive | Applies #include "booster_t2/lateral_motion_service.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | int main(int argc, char** argv) | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | booster_t2::LateralDirection direction = | Statement / continuation | Contributes booster_t2::LateralDirection direction = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | booster_t2::LateralDirection::LEFT; | Statement / continuation | Contributes booster_t2::LateralDirection::LEFT; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | bool json = false; | Assignment / declaration | Sets or initializes state with bool json = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | for (int i = 1; i &lt; argc; ++i) | Branch, loop or handler | Controls the following block with for (int i = 1; i &lt; argc; ++i). | Can change which calls and state updates execute. | Enclosing implementation |
| 15 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 16 | const std::string arg = | Statement / continuation | Contributes const std::string arg = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | argv[i]; | Statement / continuation | Contributes argv[i]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | if (arg == "--right") | Branch, loop or handler | Controls the following block with if (arg == "--right"). | Can change which calls and state updates execute. | Enclosing implementation |
| 20 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 | direction = | Statement / continuation | Contributes direction = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | booster_t2::LateralDirection::RIGHT; | Statement / continuation | Contributes booster_t2::LateralDirection::RIGHT; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 24 | else if (arg == "--left") | Branch, loop or handler | Controls the following block with else if (arg == "--left"). | Can change which calls and state updates execute. | Enclosing implementation |
| 25 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 26 | direction = | Statement / continuation | Contributes direction = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | booster_t2::LateralDirection::LEFT; | Statement / continuation | Contributes booster_t2::LateralDirection::LEFT; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 29 | else if (arg == "--json") | Branch, loop or handler | Controls the following block with else if (arg == "--json"). | Can change which calls and state updates execute. | Enclosing implementation |
| 30 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 31 | json = true; | Assignment / declaration | Sets or initializes state with json = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 32 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 33 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | booster_t2::LateralMotionRequest request; | Statement / continuation | Contributes booster_t2::LateralMotionRequest request; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | request.direction = direction; | Assignment / declaration | Sets or initializes state with request.direction = direction;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 38 | request.speed_mps = 0.10F; | Assignment / declaration | Sets or initializes state with request.speed_mps = 0.10F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 39 | request.duration_ms = 1000; | Assignment / declaration | Sets or initializes state with request.duration_ms = 1000;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | request.enable_hardware = true; | Assignment / declaration | Sets or initializes state with request.enable_hardware = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 42 | request.enable_commands = true; | Assignment / declaration | Sets or initializes state with request.enable_commands = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 43 | request.explicit_execute = true; | Assignment / declaration | Sets or initializes state with request.explicit_execute = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | booster_t2::LateralMotionService service; | Statement / continuation | Contributes booster_t2::LateralMotionService service; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | const auto result = | Statement / continuation | Contributes const auto result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | service.executeMock(request); | Call, signature or argument list | Uses service.executeMock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.executeMock |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | booster_t2::LateralMotionFormatter formatter; | Statement / continuation | Contributes booster_t2::LateralMotionFormatter formatter; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | if (json) | Branch, loop or handler | Controls the following block with if (json). | Can change which calls and state updates execute. | Enclosing implementation |
| 53 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 54 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | &lt;&lt; formatter.toJson(result) | Call, signature or argument list | Uses formatter.toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.toJson |
| 56 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 57 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 58 | else | Branch, loop or handler | Controls the following block with else. | Can change which calls and state updates execute. | Enclosing implementation |
| 59 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 60 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | &lt;&lt; formatter.toText(result); | Call, signature or argument list | Uses formatter.toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.toText |
| 62 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | return | Statement / continuation | Contributes return to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | result.status == | Statement / continuation | Contributes result.status == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 | booster_t2::LateralMotionStatus::SUCCESS | Statement / continuation | Contributes booster_t2::LateralMotionStatus::SUCCESS to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 | ? 0 | Statement / continuation | Contributes ? 0 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | : 1; | Statement / continuation | Contributes : 1; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-587b8d0d65a8ba"></a>

#### 10.1184 Booster_T2/tools/booster_linear_motion.cpp

- Package and format — · cpp · mode depends on caller. 77 lines.
- Role booster linear motion — Project utility, simulated runtime, deployment or SDK inspection/motion probe.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/linear_motion_formatter.hpp](part_075.md#f-76504c894b7268), [Booster_T2/include/booster_t2/linear_motion_service.hpp](part_075.md#f-ccaf4f1505453c).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <cstdlib>
    2  #include <iostream>
    3  #include <string>
    4  
    5  #include "booster_t2/linear_motion_formatter.hpp"
    6  #include "booster_t2/linear_motion_service.hpp"
    7  
    8  int main(int argc, char** argv)
    9  {
   10      booster_t2::LinearMotionDirection direction =
   11          booster_t2::LinearMotionDirection::FORWARD;
   12  
   13      float speed = 0.10F;
   14  
   15      uint32_t duration_ms = 1000;
   16  
   17      bool json = false;
   18  
   19      for (int i = 1; i < argc; ++i)
   20      {
   21          const std::string arg =
   22              argv[i];
   23  
   24          if (arg == "--backward")
   25          {
   26              direction =
   27                  booster_t2::LinearMotionDirection::BACKWARD;
   28          }
   29          else if (arg == "--forward")
   30          {
   31              direction =
   32                  booster_t2::LinearMotionDirection::FORWARD;
   33          }
   34          else if (arg == "--json")
   35          {
   36              json = true;
   37          }
   38      }
   39  
   40      booster_t2::LinearMotionRequest request;
   41  
   42      request.direction = direction;
   43      request.speed_mps = speed;
   44      request.duration_ms = duration_ms;
   45  
   46      /*
   47       * MOCK backend only.
   48       */
   49      request.enable_hardware = true;
   50      request.enable_commands = true;
   51      request.explicit_execute = true;
   52  
   53      booster_t2::LinearMotionService service;
   54  
   55      auto result =
   56          service.executeMock(request);
   57  
   58      booster_t2::LinearMotionFormatter formatter;
   59  
   60      if (json)
   61      {
   62          std::cout
   63              << formatter.toJson(result)
   64              << std::endl;
   65      }
   66      else
   67      {
   68          std::cout
   69              << formatter.toText(result);
   70      }
   71  
   72      return
   73          result.status ==
   74                  booster_t2::LinearMotionStatus::SUCCESS
   75              ? 0
   76              : 1;
   77  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;cstdlib&gt; | Preprocessor directive | Applies #include &lt;cstdlib&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | #include "booster_t2/linear_motion_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/linear_motion_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 | #include "booster_t2/linear_motion_service.hpp" | Preprocessor directive | Applies #include "booster_t2/linear_motion_service.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | int main(int argc, char** argv) | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | booster_t2::LinearMotionDirection direction = | Statement / continuation | Contributes booster_t2::LinearMotionDirection direction = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | booster_t2::LinearMotionDirection::FORWARD; | Statement / continuation | Contributes booster_t2::LinearMotionDirection::FORWARD; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | float speed = 0.10F; | Assignment / declaration | Sets or initializes state with float speed = 0.10F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | uint32_t duration_ms = 1000; | Assignment / declaration | Sets or initializes state with uint32_t duration_ms = 1000;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | bool json = false; | Assignment / declaration | Sets or initializes state with bool json = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | for (int i = 1; i &lt; argc; ++i) | Branch, loop or handler | Controls the following block with for (int i = 1; i &lt; argc; ++i). | Can change which calls and state updates execute. | Enclosing implementation |
| 20 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 | const std::string arg = | Statement / continuation | Contributes const std::string arg = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | argv[i]; | Statement / continuation | Contributes argv[i]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | if (arg == "--backward") | Branch, loop or handler | Controls the following block with if (arg == "--backward"). | Can change which calls and state updates execute. | Enclosing implementation |
| 25 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 26 | direction = | Statement / continuation | Contributes direction = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | booster_t2::LinearMotionDirection::BACKWARD; | Statement / continuation | Contributes booster_t2::LinearMotionDirection::BACKWARD; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 29 | else if (arg == "--forward") | Branch, loop or handler | Controls the following block with else if (arg == "--forward"). | Can change which calls and state updates execute. | Enclosing implementation |
| 30 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 31 | direction = | Statement / continuation | Contributes direction = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | booster_t2::LinearMotionDirection::FORWARD; | Statement / continuation | Contributes booster_t2::LinearMotionDirection::FORWARD; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 34 | else if (arg == "--json") | Branch, loop or handler | Controls the following block with else if (arg == "--json"). | Can change which calls and state updates execute. | Enclosing implementation |
| 35 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 36 | json = true; | Assignment / declaration | Sets or initializes state with json = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 37 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 38 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | booster_t2::LinearMotionRequest request; | Statement / continuation | Contributes booster_t2::LinearMotionRequest request; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | request.direction = direction; | Assignment / declaration | Sets or initializes state with request.direction = direction;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 43 | request.speed_mps = speed; | Assignment / declaration | Sets or initializes state with request.speed_mps = speed;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 44 | request.duration_ms = duration_ms; | Assignment / declaration | Sets or initializes state with request.duration_ms = duration_ms;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 47 | * MOCK backend only. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 48 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 49 | request.enable_hardware = true; | Assignment / declaration | Sets or initializes state with request.enable_hardware = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 50 | request.enable_commands = true; | Assignment / declaration | Sets or initializes state with request.enable_commands = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 51 | request.explicit_execute = true; | Assignment / declaration | Sets or initializes state with request.explicit_execute = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | booster_t2::LinearMotionService service; | Statement / continuation | Contributes booster_t2::LinearMotionService service; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | auto result = | Statement / continuation | Contributes auto result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | service.executeMock(request); | Call, signature or argument list | Uses service.executeMock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.executeMock |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | booster_t2::LinearMotionFormatter formatter; | Statement / continuation | Contributes booster_t2::LinearMotionFormatter formatter; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | if (json) | Branch, loop or handler | Controls the following block with if (json). | Can change which calls and state updates execute. | Enclosing implementation |
| 61 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 62 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 | &lt;&lt; formatter.toJson(result) | Call, signature or argument list | Uses formatter.toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.toJson |
| 64 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 65 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 66 | else | Branch, loop or handler | Controls the following block with else. | Can change which calls and state updates execute. | Enclosing implementation |
| 67 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 68 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | &lt;&lt; formatter.toText(result); | Call, signature or argument list | Uses formatter.toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.toText |
| 70 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 | return | Statement / continuation | Contributes return to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 | result.status == | Statement / continuation | Contributes result.status == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | booster_t2::LinearMotionStatus::SUCCESS | Statement / continuation | Contributes booster_t2::LinearMotionStatus::SUCCESS to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 | ? 0 | Statement / continuation | Contributes ? 0 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 | : 1; | Statement / continuation | Contributes : 1; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-82ad88d3917593"></a>

#### 10.1185 Booster_T2/tools/booster_locomotion_supervisor.cpp

- Package and format — · cpp · mode depends on caller. 90 lines.
- Role booster locomotion supervisor — Project utility, simulated runtime, deployment or SDK inspection/motion probe.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/locomotion_supervisor.hpp](part_075.md#f-9f4b437345e5ab), [Booster_T2/include/booster_t2/locomotion_supervisor_formatter.hpp](part_075.md#f-ad8f6c953134be).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <iostream>
    2  #include <string>
    3  
    4  #include "booster_t2/locomotion_supervisor.hpp"
    5  #include "booster_t2/locomotion_supervisor_formatter.hpp"
    6  
    7  int main(int argc, char** argv)
    8  {
    9      bool block_deadman = false;
   10      bool block_mode = false;
   11      bool block_freshness = false;
   12      bool json = false;
   13  
   14      for (int i = 1; i < argc; ++i)
   15      {
   16          const std::string arg =
   17              argv[i];
   18  
   19          if (arg == "--deadman-off")
   20          {
   21              block_deadman = true;
   22          }
   23          else if (arg == "--not-walking")
   24          {
   25              block_mode = true;
   26          }
   27          else if (arg == "--stale")
   28          {
   29              block_freshness = true;
   30          }
   31          else if (arg == "--json")
   32          {
   33              json = true;
   34          }
   35      }
   36  
   37      booster_t2::LocomotionCommand command;
   38  
   39      command.vx_mps = 0.08F;
   40      command.vy_mps = 0.06F;
   41      command.vyaw_rad_s = 0.15F;
   42      command.duration_ms = 1000;
   43  
   44      booster_t2::LocomotionSupervisorContext context;
   45  
   46      context.enable_hardware = true;
   47      context.enable_commands = true;
   48      context.explicit_execute = true;
   49  
   50      context.operator_deadman =
   51          !block_deadman;
   52  
   53      context.service_available = true;
   54  
   55      context.state_fresh =
   56          !block_freshness;
   57  
   58      context.mode_query_valid = true;
   59  
   60      context.current_mode =
   61          block_mode
   62              ? 1
   63              : 2;
   64  
   65      booster_t2::LocomotionSupervisor supervisor;
   66  
   67      const auto decision =
   68          supervisor.evaluate(
   69              command,
   70              context);
   71  
   72      booster_t2::LocomotionSupervisorFormatter formatter;
   73  
   74      if (json)
   75      {
   76          std::cout
   77              << formatter.toJson(decision)
   78              << std::endl;
   79      }
   80      else
   81      {
   82          std::cout
   83              << formatter.toText(decision);
   84      }
   85  
   86      return
   87          decision.authorized
   88              ? 0
   89              : 2;
   90  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | #include "booster_t2/locomotion_supervisor.hpp" | Preprocessor directive | Applies #include "booster_t2/locomotion_supervisor.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include "booster_t2/locomotion_supervisor_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/locomotion_supervisor_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | int main(int argc, char** argv) | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | bool block_deadman = false; | Assignment / declaration | Sets or initializes state with bool block_deadman = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 10 | bool block_mode = false; | Assignment / declaration | Sets or initializes state with bool block_mode = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 11 | bool block_freshness = false; | Assignment / declaration | Sets or initializes state with bool block_freshness = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 12 | bool json = false; | Assignment / declaration | Sets or initializes state with bool json = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | for (int i = 1; i &lt; argc; ++i) | Branch, loop or handler | Controls the following block with for (int i = 1; i &lt; argc; ++i). | Can change which calls and state updates execute. | Enclosing implementation |
| 15 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 16 | const std::string arg = | Statement / continuation | Contributes const std::string arg = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | argv[i]; | Statement / continuation | Contributes argv[i]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | if (arg == "--deadman-off") | Branch, loop or handler | Controls the following block with if (arg == "--deadman-off"). | Can change which calls and state updates execute. | Enclosing implementation |
| 20 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 | block_deadman = true; | Assignment / declaration | Sets or initializes state with block_deadman = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 22 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 23 | else if (arg == "--not-walking") | Branch, loop or handler | Controls the following block with else if (arg == "--not-walking"). | Can change which calls and state updates execute. | Enclosing implementation |
| 24 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 25 | block_mode = true; | Assignment / declaration | Sets or initializes state with block_mode = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 26 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 27 | else if (arg == "--stale") | Branch, loop or handler | Controls the following block with else if (arg == "--stale"). | Can change which calls and state updates execute. | Enclosing implementation |
| 28 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 29 | block_freshness = true; | Assignment / declaration | Sets or initializes state with block_freshness = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 30 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 31 | else if (arg == "--json") | Branch, loop or handler | Controls the following block with else if (arg == "--json"). | Can change which calls and state updates execute. | Enclosing implementation |
| 32 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 33 | json = true; | Assignment / declaration | Sets or initializes state with json = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 34 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 35 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | booster_t2::LocomotionCommand command; | Statement / continuation | Contributes booster_t2::LocomotionCommand command; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | command.vx_mps = 0.08F; | Assignment / declaration | Sets or initializes state with command.vx_mps = 0.08F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 40 | command.vy_mps = 0.06F; | Assignment / declaration | Sets or initializes state with command.vy_mps = 0.06F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 41 | command.vyaw_rad_s = 0.15F; | Assignment / declaration | Sets or initializes state with command.vyaw_rad_s = 0.15F;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 42 | command.duration_ms = 1000; | Assignment / declaration | Sets or initializes state with command.duration_ms = 1000;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | booster_t2::LocomotionSupervisorContext context; | Statement / continuation | Contributes booster_t2::LocomotionSupervisorContext context; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | context.enable_hardware = true; | Assignment / declaration | Sets or initializes state with context.enable_hardware = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 47 | context.enable_commands = true; | Assignment / declaration | Sets or initializes state with context.enable_commands = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 48 | context.explicit_execute = true; | Assignment / declaration | Sets or initializes state with context.explicit_execute = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | context.operator_deadman = | Statement / continuation | Contributes context.operator_deadman = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | !block_deadman; | Statement / continuation | Contributes !block_deadman; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 53 | context.service_available = true; | Assignment / declaration | Sets or initializes state with context.service_available = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | context.state_fresh = | Statement / continuation | Contributes context.state_fresh = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | !block_freshness; | Statement / continuation | Contributes !block_freshness; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | context.mode_query_valid = true; | Assignment / declaration | Sets or initializes state with context.mode_query_valid = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | context.current_mode = | Statement / continuation | Contributes context.current_mode = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | block_mode | Statement / continuation | Contributes block_mode to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | ? 1 | Statement / continuation | Contributes ? 1 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 | : 2; | Statement / continuation | Contributes : 2; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 65 | booster_t2::LocomotionSupervisor supervisor; | Statement / continuation | Contributes booster_t2::LocomotionSupervisor supervisor; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | const auto decision = | Statement / continuation | Contributes const auto decision = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | supervisor.evaluate( | Call, signature or argument list | Uses supervisor.evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | supervisor.evaluate |
| 69 | command, | Statement / continuation | Contributes command, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | context); | Statement / continuation | Contributes context); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 72 | booster_t2::LocomotionSupervisorFormatter formatter; | Statement / continuation | Contributes booster_t2::LocomotionSupervisorFormatter formatter; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 74 | if (json) | Branch, loop or handler | Controls the following block with if (json). | Can change which calls and state updates execute. | Enclosing implementation |
| 75 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 76 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 | &lt;&lt; formatter.toJson(decision) | Call, signature or argument list | Uses formatter.toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.toJson |
| 78 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 79 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 80 | else | Branch, loop or handler | Controls the following block with else. | Can change which calls and state updates execute. | Enclosing implementation |
| 81 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 82 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 83 | &lt;&lt; formatter.toText(decision); | Call, signature or argument list | Uses formatter.toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.toText |
| 84 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 | return | Statement / continuation | Contributes return to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 87 | decision.authorized | Statement / continuation | Contributes decision.authorized to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 | ? 0 | Statement / continuation | Contributes ? 0 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 89 | : 2; | Statement / continuation | Contributes : 2; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 90 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-5300ac612b8b3b"></a>

#### 10.1186 Booster_T2/tools/booster_low_state.cpp

- Package and format — · cpp · mode depends on caller. 56 lines.
- Role booster low state — Project utility, simulated runtime, deployment or SDK inspection/motion probe.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/low_level_state_formatter.hpp](part_075.md#f-889f2734c8d7c1), [Booster_T2/include/booster_t2/low_level_state_monitor.hpp](part_075.md#f-26b607650c378e), [Booster_T2/include/booster_t2/low_level_state_service.hpp](part_075.md#f-d47ce09ac3be64).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <iostream>
    2  #include <string>
    3  
    4  #include "booster_t2/low_level_state_formatter.hpp"
    5  #include "booster_t2/low_level_state_monitor.hpp"
    6  #include "booster_t2/low_level_state_service.hpp"
    7  
    8  int main(int argc, char** argv)
    9  {
   10      bool json = false;
   11  
   12      if (
   13          argc >= 2 &&
   14          std::string(argv[1]) == "--json")
   15      {
   16          json = true;
   17      }
   18  
   19      booster_t2::LowLevelStateService service;
   20  
   21      const auto state =
   22          service.read(
   23              booster_t2::StartupProfile::MOCK);
   24  
   25      booster_t2::LowLevelStateMonitor monitor(
   26          1000000000ULL);
   27  
   28      const auto status =
   29          monitor.evaluate(
   30              state,
   31              1200000000ULL);
   32  
   33      booster_t2::LowLevelStateFormatter formatter;
   34  
   35      if (json)
   36      {
   37          std::cout
   38              << formatter.toJson(
   39                     state,
   40                     status)
   41              << std::endl;
   42      }
   43      else
   44      {
   45          std::cout
   46              << formatter.toText(
   47                     state,
   48                     status);
   49      }
   50  
   51      return
   52          status.health ==
   53                  booster_t2::LowLevelStateHealth::OK
   54              ? 0
   55              : 1;
   56  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | #include "booster_t2/low_level_state_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/low_level_state_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include "booster_t2/low_level_state_monitor.hpp" | Preprocessor directive | Applies #include "booster_t2/low_level_state_monitor.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 | #include "booster_t2/low_level_state_service.hpp" | Preprocessor directive | Applies #include "booster_t2/low_level_state_service.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | int main(int argc, char** argv) | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | bool json = false; | Assignment / declaration | Sets or initializes state with bool json = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 13 | argc &gt;= 2 && | Statement / continuation | Contributes argc &gt;= 2 && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | std::string(argv[1]) == "--json") | Call, signature or argument list | Uses std::string in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::string |
| 15 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 16 | json = true; | Assignment / declaration | Sets or initializes state with json = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 17 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | booster_t2::LowLevelStateService service; | Statement / continuation | Contributes booster_t2::LowLevelStateService service; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | const auto state = | Statement / continuation | Contributes const auto state = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | service.read( | Call, signature or argument list | Uses service.read in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.read |
| 23 | booster_t2::StartupProfile::MOCK); | Statement / continuation | Contributes booster_t2::StartupProfile::MOCK); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | booster_t2::LowLevelStateMonitor monitor( | Call, signature or argument list | Uses monitor in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | monitor |
| 26 | 1000000000ULL); | Statement / continuation | Contributes 1000000000ULL); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | const auto status = | Statement / continuation | Contributes const auto status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | monitor.evaluate( | Call, signature or argument list | Uses monitor.evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | monitor.evaluate |
| 30 | state, | Statement / continuation | Contributes state, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | 1200000000ULL); | Statement / continuation | Contributes 1200000000ULL); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | booster_t2::LowLevelStateFormatter formatter; | Statement / continuation | Contributes booster_t2::LowLevelStateFormatter formatter; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | if (json) | Branch, loop or handler | Controls the following block with if (json). | Can change which calls and state updates execute. | Enclosing implementation |
| 36 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 37 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | &lt;&lt; formatter.toJson( | Call, signature or argument list | Uses formatter.toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.toJson |
| 39 | state, | Statement / continuation | Contributes state, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | status) | Statement / continuation | Contributes status) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 42 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 43 | else | Branch, loop or handler | Controls the following block with else. | Can change which calls and state updates execute. | Enclosing implementation |
| 44 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 45 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | &lt;&lt; formatter.toText( | Call, signature or argument list | Uses formatter.toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.toText |
| 47 | state, | Statement / continuation | Contributes state, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | status); | Statement / continuation | Contributes status); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | return | Statement / continuation | Contributes return to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | status.health == | Statement / continuation | Contributes status.health == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | booster_t2::LowLevelStateHealth::OK | Statement / continuation | Contributes booster_t2::LowLevelStateHealth::OK to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | ? 0 | Statement / continuation | Contributes ? 0 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | : 1; | Statement / continuation | Contributes : 1; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-860c7b80b33f8f"></a>

#### 10.1187 Booster_T2/tools/booster_mic_reader.cpp

- Package and format — · cpp · mode depends on caller. 182 lines.
- Role booster mic reader — Project utility, simulated runtime, deployment or SDK inspection/motion probe.
- Entry CMake compilation unit.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <booster/robot/audio/audio_manager.h>
    2  #include <booster/robot/audio/audio_capture_stream.h>
    3  #include <booster/robot/audio/audio_types.h>
    4  
    5  #include <atomic>
    6  #include <chrono>
    7  #include <csignal>
    8  #include <iostream>
    9  #include <memory>
   10  #include <thread>
   11  
   12  using namespace booster::robot::audio;
   13  
   14  static std::atomic<bool> running{true};
   15  
   16  static void SignalHandler(int)
   17  {
   18      running = false;
   19  }
   20  
   21  int main()
   22  {
   23      std::signal(SIGINT, SignalHandler);
   24      std::signal(SIGTERM, SignalHandler);
   25  
   26      std::cout << "=============================================\n";
   27      std::cout << " BOOSTER T2 MICROPHONE READER\n";
   28      std::cout << "=============================================\n";
   29  
   30      AudioManager audio_manager;
   31  
   32      int32_t ret = audio_manager.Init();
   33  
   34      if (ret != 0)
   35      {
   36          std::cerr << "AudioManager::Init() failed: "
   37                    << ret << std::endl;
   38          return 1;
   39      }
   40  
   41      std::cout << "Audio manager initialized.\n";
   42  
   43      auto stream = audio_manager.CreateCaptureStream();
   44  
   45      if (!stream)
   46      {
   47          std::cerr << "CreateCaptureStream() failed.\n";
   48          audio_manager.Shutdown();
   49          return 1;
   50      }
   51  
   52      AudioCaptureStreamOptions options;
   53  
   54      options.enable_raw_pcm = true;
   55      options.enable_naec_pcm = false;
   56  
   57      options.requested_raw_format.sample_rate_hz = 16000;
   58      options.requested_raw_format.channels = 3;
   59      options.requested_raw_format.bits_per_sample = 16;
   60  
   61      stream->SetFrameCallback(
   62          [](const AudioCaptureFrame &frame)
   63          {
   64              if (!frame.raw_valid)
   65                  return;
   66  
   67              std::cout
   68                  << "frame=" << frame.frame_seq
   69                  << " timestamp=" << frame.timestamp_ms
   70                  << " rate=" << frame.raw_format.sample_rate_hz
   71                  << " channels=" << frame.raw_format.channels
   72                  << " bits=" << frame.raw_format.bits_per_sample
   73                  << " samples/channel="
   74                  << frame.raw_frame_samples_per_channel
   75                  << " total_samples="
   76                  << frame.raw_pcm.size()
   77                  << std::endl;
   78  
   79              if (!frame.raw_pcm.empty())
   80              {
   81                  std::cout
   82                      << "  sample[0]="
   83                      << frame.raw_pcm[0];
   84  
   85                  if (frame.raw_pcm.size() > 1)
   86                      std::cout << " sample[1]="
   87                                << frame.raw_pcm[1];
   88  
   89                  if (frame.raw_pcm.size() > 2)
   90                      std::cout << " sample[2]="
   91                                << frame.raw_pcm[2];
   92  
   93                  std::cout << std::endl;
   94              }
   95          });
   96  
   97      stream->SetStateCallback(
   98          [](AudioCaptureStreamState state)
   99          {
  100              std::cout
  101                  << "Capture state: "
  102                  << static_cast<int32_t>(state)
  103                  << std::endl;
  104          });
  105  
  106      stream->SetErrorCallback(
  107          [](const AudioError &error)
  108          {
  109              std::cerr
  110                  << "Audio error: code="
  111                  << error.ret_code
  112                  << " message="
  113                  << error.ret_msg
  114                  << std::endl;
  115          });
  116  
  117      ret = stream->Init(options);
  118  
  119      if (ret != 0)
  120      {
  121          std::cerr
  122              << "AudioCaptureStream::Init() failed: "
  123              << ret << std::endl;
  124  
  125          audio_manager.Shutdown();
  126          return 1;
  127      }
  128  
  129      AudioCaptureStreamInfo info;
  130  
  131      ret = stream->GetInfo(&info);
  132  
  133      if (ret == 0)
  134      {
  135          std::cout << "\nNegotiated microphone format:\n";
  136          std::cout
  137              << "  rate     : "
  138              << info.actual_raw_format.sample_rate_hz
  139              << " Hz\n";
  140          std::cout
  141              << "  channels : "
  142              << info.actual_raw_format.channels
  143              << "\n";
  144          std::cout
  145              << "  bits     : "
  146              << info.actual_raw_format.bits_per_sample
  147              << "\n";
  148      }
  149  
  150      ret = stream->Start();
  151  
  152      if (ret != 0)
  153      {
  154          std::cerr
  155              << "AudioCaptureStream::Start() failed: "
  156              << ret << std::endl;
  157  
  158          stream->Destroy();
  159          audio_manager.Shutdown();
  160          return 1;
  161      }
  162  
  163      std::cout << "\nMicrophone capture started.\n";
  164      std::cout << "Speak near the Booster T2 microphone.\n";
  165      std::cout << "Press Ctrl+C to stop.\n\n";
  166  
  167      while (running)
  168      {
  169          std::this_thread::sleep_for(
  170              std::chrono::milliseconds(100));
  171      }
  172  
  173      std::cout << "\nStopping microphone...\n";
  174  
  175      stream->Stop();
  176      stream->Destroy();
  177      audio_manager.Shutdown();
  178  
  179      std::cout << "Done.\n";
  180  
  181      return 0;
  182  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;booster/robot/audio/audio_manager.h&gt; | Preprocessor directive | Applies #include &lt;booster/robot/audio/audio_manager.h&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;booster/robot/audio/audio_capture_stream.h&gt; | Preprocessor directive | Applies #include &lt;booster/robot/audio/audio_capture_stream.h&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 | #include &lt;booster/robot/audio/audio_types.h&gt; | Preprocessor directive | Applies #include &lt;booster/robot/audio/audio_types.h&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | #include &lt;atomic&gt; | Preprocessor directive | Applies #include &lt;atomic&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 | #include &lt;chrono&gt; | Preprocessor directive | Applies #include &lt;chrono&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 | #include &lt;csignal&gt; | Preprocessor directive | Applies #include &lt;csignal&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 8 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 9 | #include &lt;memory&gt; | Preprocessor directive | Applies #include &lt;memory&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 10 | #include &lt;thread&gt; | Preprocessor directive | Applies #include &lt;thread&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | using namespace booster::robot::audio; | Type, namespace or function declaration | Introduces using namespace booster::robot::audio;. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | static std::atomic&lt;bool&gt; running{true}; | Statement / continuation | Contributes static std::atomic&lt;bool&gt; running{true}; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | static void SignalHandler(int) | Call, signature or argument list | Uses SignalHandler in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | SignalHandler |
| 17 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 | running = false; | Assignment / declaration | Sets or initializes state with running = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 19 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | int main() | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 22 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 23 | std::signal(SIGINT, SignalHandler); | Call, signature or argument list | Uses std::signal in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::signal |
| 24 | std::signal(SIGTERM, SignalHandler); | Call, signature or argument list | Uses std::signal in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::signal |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | std::cout &lt;&lt; "=============================================\\n"; | Statement / continuation | Contributes std::cout &lt;&lt; "=============================================\\n"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | std::cout &lt;&lt; " BOOSTER T2 MICROPHONE READER\\n"; | Statement / continuation | Contributes std::cout &lt;&lt; " BOOSTER T2 MICROPHONE READER\\n"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | std::cout &lt;&lt; "=============================================\\n"; | Statement / continuation | Contributes std::cout &lt;&lt; "=============================================\\n"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | AudioManager audio_manager; | Statement / continuation | Contributes AudioManager audio_manager; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | int32_t ret = audio_manager.Init(); | Assignment / declaration | Sets or initializes state with int32_t ret = audio_manager.Init();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | if (ret != 0) | Branch, loop or handler | Controls the following block with if (ret != 0). | Can change which calls and state updates execute. | Enclosing implementation |
| 35 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 36 | std::cerr &lt;&lt; "AudioManager::Init() failed: " | Call, signature or argument list | Uses AudioManager::Init in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | AudioManager::Init |
| 37 | &lt;&lt; ret &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; ret &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 38 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 39 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | std::cout &lt;&lt; "Audio manager initialized.\\n"; | Statement / continuation | Contributes std::cout &lt;&lt; "Audio manager initialized.\\n"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | auto stream = audio_manager.CreateCaptureStream(); | Assignment / declaration | Sets or initializes state with auto stream = audio_manager.CreateCaptureStream();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | if (!stream) | Branch, loop or handler | Controls the following block with if (!stream). | Can change which calls and state updates execute. | Enclosing implementation |
| 46 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 47 | std::cerr &lt;&lt; "CreateCaptureStream() failed.\\n"; | Call, signature or argument list | Uses CreateCaptureStream in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | CreateCaptureStream |
| 48 | audio_manager.Shutdown(); | Call, signature or argument list | Uses audio_manager.Shutdown in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | audio_manager.Shutdown |
| 49 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 50 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | AudioCaptureStreamOptions options; | Statement / continuation | Contributes AudioCaptureStreamOptions options; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | options.enable_raw_pcm = true; | Assignment / declaration | Sets or initializes state with options.enable_raw_pcm = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 55 | options.enable_naec_pcm = false; | Assignment / declaration | Sets or initializes state with options.enable_naec_pcm = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | options.requested_raw_format.sample_rate_hz = 16000; | Assignment / declaration | Sets or initializes state with options.requested_raw_format.sample_rate_hz = 16000;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 58 | options.requested_raw_format.channels = 3; | Assignment / declaration | Sets or initializes state with options.requested_raw_format.channels = 3;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 59 | options.requested_raw_format.bits_per_sample = 16; | Assignment / declaration | Sets or initializes state with options.requested_raw_format.bits_per_sample = 16;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | stream-&gt;SetFrameCallback( | Call, signature or argument list | Uses &gt;SetFrameCallback in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | &gt;SetFrameCallback |
| 62 | [](const AudioCaptureFrame &frame) | Statement / continuation | Contributes [](const AudioCaptureFrame &frame) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 64 | if (!frame.raw_valid) | Branch, loop or handler | Controls the following block with if (!frame.raw_valid). | Can change which calls and state updates execute. | Enclosing implementation |
| 65 | return; | Statement / continuation | Contributes return; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | &lt;&lt; "frame=" &lt;&lt; frame.frame_seq | Assignment / declaration | Sets or initializes state with &lt;&lt; "frame=" &lt;&lt; frame.frame_seq. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 69 | &lt;&lt; " timestamp=" &lt;&lt; frame.timestamp_ms | Assignment / declaration | Sets or initializes state with &lt;&lt; " timestamp=" &lt;&lt; frame.timestamp_ms. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 70 | &lt;&lt; " rate=" &lt;&lt; frame.raw_format.sample_rate_hz | Assignment / declaration | Sets or initializes state with &lt;&lt; " rate=" &lt;&lt; frame.raw_format.sample_rate_hz. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 71 | &lt;&lt; " channels=" &lt;&lt; frame.raw_format.channels | Assignment / declaration | Sets or initializes state with &lt;&lt; " channels=" &lt;&lt; frame.raw_format.channels. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 72 | &lt;&lt; " bits=" &lt;&lt; frame.raw_format.bits_per_sample | Assignment / declaration | Sets or initializes state with &lt;&lt; " bits=" &lt;&lt; frame.raw_format.bits_per_sample. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 73 | &lt;&lt; " samples/channel=" | Assignment / declaration | Sets or initializes state with &lt;&lt; " samples/channel=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 74 | &lt;&lt; frame.raw_frame_samples_per_channel | JSX or markup | Contributes &lt;&lt; frame.raw_frame_samples_per_channel to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 75 | &lt;&lt; " total_samples=" | Assignment / declaration | Sets or initializes state with &lt;&lt; " total_samples=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 76 | &lt;&lt; frame.raw_pcm.size() | Call, signature or argument list | Uses frame.raw_pcm.size in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | frame.raw_pcm.size |
| 77 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 78 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 79 | if (!frame.raw_pcm.empty()) | Branch, loop or handler | Controls the following block with if (!frame.raw_pcm.empty()). | Can change which calls and state updates execute. | Enclosing implementation |
| 80 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 81 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 82 | &lt;&lt; "  sample[0]=" | Assignment / declaration | Sets or initializes state with &lt;&lt; " sample[0]=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 83 | &lt;&lt; frame.raw_pcm[0]; | JSX or markup | Contributes &lt;&lt; frame.raw_pcm[0]; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 | if (frame.raw_pcm.size() &gt; 1) | Branch, loop or handler | Controls the following block with if (frame.raw_pcm.size() &gt; 1). | Can change which calls and state updates execute. | Enclosing implementation |
| 86 | std::cout &lt;&lt; " sample[1]=" | Assignment / declaration | Sets or initializes state with std::cout &lt;&lt; " sample[1]=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 87 | &lt;&lt; frame.raw_pcm[1]; | JSX or markup | Contributes &lt;&lt; frame.raw_pcm[1]; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 88 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 89 | if (frame.raw_pcm.size() &gt; 2) | Branch, loop or handler | Controls the following block with if (frame.raw_pcm.size() &gt; 2). | Can change which calls and state updates execute. | Enclosing implementation |
| 90 | std::cout &lt;&lt; " sample[2]=" | Assignment / declaration | Sets or initializes state with std::cout &lt;&lt; " sample[2]=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 91 | &lt;&lt; frame.raw_pcm[2]; | JSX or markup | Contributes &lt;&lt; frame.raw_pcm[2]; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | std::cout &lt;&lt; std::endl; | Statement / continuation | Contributes std::cout &lt;&lt; std::endl; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 94 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 95 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 96 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 97 | stream-&gt;SetStateCallback( | Call, signature or argument list | Uses &gt;SetStateCallback in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | &gt;SetStateCallback |
| 98 | [](AudioCaptureStreamState state) | Statement / continuation | Contributes [](AudioCaptureStreamState state) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 99 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 100 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 101 | &lt;&lt; "Capture state: " | JSX or markup | Contributes &lt;&lt; "Capture state: " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 102 | &lt;&lt; static_cast&lt;int32_t&gt;(state) | Call, signature or argument list | Uses int32_t&gt; in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | int32_t&gt; |
| 103 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 104 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 105 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 106 | stream-&gt;SetErrorCallback( | Call, signature or argument list | Uses &gt;SetErrorCallback in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | &gt;SetErrorCallback |
| 107 | [](const AudioError &error) | Statement / continuation | Contributes [](const AudioError &error) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 108 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 109 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 110 | &lt;&lt; "Audio error: code=" | Assignment / declaration | Sets or initializes state with &lt;&lt; "Audio error: code=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 111 | &lt;&lt; error.ret_code | JSX or markup | Contributes &lt;&lt; error.ret_code to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 112 | &lt;&lt; " message=" | Assignment / declaration | Sets or initializes state with &lt;&lt; " message=". | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 113 | &lt;&lt; error.ret_msg | JSX or markup | Contributes &lt;&lt; error.ret_msg to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 114 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 115 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 116 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 117 | ret = stream-&gt;Init(options); | Assignment / declaration | Sets or initializes state with ret = stream-&gt;Init(options);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 118 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 119 | if (ret != 0) | Branch, loop or handler | Controls the following block with if (ret != 0). | Can change which calls and state updates execute. | Enclosing implementation |
| 120 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 121 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 122 | &lt;&lt; "AudioCaptureStream::Init() failed: " | Call, signature or argument list | Uses AudioCaptureStream::Init in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | AudioCaptureStream::Init |
| 123 | &lt;&lt; ret &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; ret &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 124 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 125 | audio_manager.Shutdown(); | Call, signature or argument list | Uses audio_manager.Shutdown in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | audio_manager.Shutdown |
| 126 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 127 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 128 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 129 | AudioCaptureStreamInfo info; | Statement / continuation | Contributes AudioCaptureStreamInfo info; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 130 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 131 | ret = stream-&gt;GetInfo(&info); | Assignment / declaration | Sets or initializes state with ret = stream-&gt;GetInfo(&info);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 132 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 133 | if (ret == 0) | Branch, loop or handler | Controls the following block with if (ret == 0). | Can change which calls and state updates execute. | Enclosing implementation |
| 134 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 135 | std::cout &lt;&lt; "\\nNegotiated microphone format:\\n"; | Statement / continuation | Contributes std::cout &lt;&lt; "\\nNegotiated microphone format:\\n"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 136 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 137 | &lt;&lt; "  rate     : " | JSX or markup | Contributes &lt;&lt; " rate : " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 138 | &lt;&lt; info.actual_raw_format.sample_rate_hz | JSX or markup | Contributes &lt;&lt; info.actual_raw_format.sample_rate_hz to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 139 | &lt;&lt; " Hz\\n"; | JSX or markup | Contributes &lt;&lt; " Hz\\n"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 140 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 141 | &lt;&lt; "  channels : " | JSX or markup | Contributes &lt;&lt; " channels : " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 142 | &lt;&lt; info.actual_raw_format.channels | JSX or markup | Contributes &lt;&lt; info.actual_raw_format.channels to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 143 | &lt;&lt; "\\n"; | JSX or markup | Contributes &lt;&lt; "\\n"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 144 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 145 | &lt;&lt; "  bits     : " | JSX or markup | Contributes &lt;&lt; " bits : " to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 146 | &lt;&lt; info.actual_raw_format.bits_per_sample | JSX or markup | Contributes &lt;&lt; info.actual_raw_format.bits_per_sample to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 147 | &lt;&lt; "\\n"; | JSX or markup | Contributes &lt;&lt; "\\n"; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 148 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 149 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 150 | ret = stream-&gt;Start(); | Assignment / declaration | Sets or initializes state with ret = stream-&gt;Start();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 151 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 152 | if (ret != 0) | Branch, loop or handler | Controls the following block with if (ret != 0). | Can change which calls and state updates execute. | Enclosing implementation |
| 153 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 154 | std::cerr | Statement / continuation | Contributes std::cerr to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 155 | &lt;&lt; "AudioCaptureStream::Start() failed: " | Call, signature or argument list | Uses AudioCaptureStream::Start in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | AudioCaptureStream::Start |
| 156 | &lt;&lt; ret &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; ret &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 157 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 158 | stream-&gt;Destroy(); | Call, signature or argument list | Uses &gt;Destroy in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | &gt;Destroy |
| 159 | audio_manager.Shutdown(); | Call, signature or argument list | Uses audio_manager.Shutdown in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | audio_manager.Shutdown |
| 160 | return 1; | Control transfer | Executes return 1; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 161 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 162 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 163 | std::cout &lt;&lt; "\\nMicrophone capture started.\\n"; | Statement / continuation | Contributes std::cout &lt;&lt; "\\nMicrophone capture started.\\n"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 164 | std::cout &lt;&lt; "Speak near the Booster T2 microphone.\\n"; | Statement / continuation | Contributes std::cout &lt;&lt; "Speak near the Booster T2 microphone.\\n"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 165 | std::cout &lt;&lt; "Press Ctrl+C to stop.\\n\\n"; | Statement / continuation | Contributes std::cout &lt;&lt; "Press Ctrl+C to stop.\\n\\n"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 166 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 167 | while (running) | Branch, loop or handler | Controls the following block with while (running). | Can change which calls and state updates execute. | Enclosing implementation |
| 168 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 169 | std::this_thread::sleep_for( | Call, signature or argument list | Uses std::this_thread::sleep_for in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::this_thread::sleep_for |
| 170 | std::chrono::milliseconds(100)); | Call, signature or argument list | Uses std::chrono::milliseconds in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::chrono::milliseconds |
| 171 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 172 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 173 | std::cout &lt;&lt; "\\nStopping microphone...\\n"; | Statement / continuation | Contributes std::cout &lt;&lt; "\\nStopping microphone...\\n"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 174 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 175 | stream-&gt;Stop(); | Call, signature or argument list | Uses &gt;Stop in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | &gt;Stop |
| 176 | stream-&gt;Destroy(); | Call, signature or argument list | Uses &gt;Destroy in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | &gt;Destroy |
| 177 | audio_manager.Shutdown(); | Call, signature or argument list | Uses audio_manager.Shutdown in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | audio_manager.Shutdown |
| 178 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 179 | std::cout &lt;&lt; "Done.\\n"; | Statement / continuation | Contributes std::cout &lt;&lt; "Done.\\n"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 180 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 181 | return 0; | Control transfer | Executes return 0; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 182 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-753d0f225799b0"></a>

#### 10.1188 Booster_T2/tools/booster_mode_status.cpp

- Package and format — · cpp · mode depends on caller. 43 lines.
- Role booster mode status — Project utility, simulated runtime, deployment or SDK inspection/motion probe.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/mode_status_formatter.hpp](part_076.md#f-cf93045ef66ce7), [Booster_T2/include/booster_t2/mode_status_service.hpp](part_076.md#f-dfda2c627109fe).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <iostream>
    2  #include <string>
    3  
    4  #include "booster_t2/mode_status_formatter.hpp"
    5  #include "booster_t2/mode_status_service.hpp"
    6  
    7  int main(int argc, char** argv)
    8  {
    9      bool json = false;
   10  
   11      if (
   12          argc >= 2 &&
   13          std::string(argv[1]) == "--json")
   14      {
   15          json = true;
   16      }
   17  
   18      booster_t2::ModeStatusService service;
   19  
   20      auto result =
   21          service.query(
   22              booster_t2::StartupProfile::MOCK);
   23  
   24      booster_t2::ModeStatusFormatter formatter;
   25  
   26      if (json)
   27      {
   28          std::cout
   29              << formatter.toJson(result)
   30              << std::endl;
   31      }
   32      else
   33      {
   34          std::cout
   35              << formatter.toText(result);
   36      }
   37  
   38      return
   39          result.query_state ==
   40                  booster_t2::ModeStatusQueryState::OK
   41              ? 0
   42              : 1;
   43  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | #include "booster_t2/mode_status_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/mode_status_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include "booster_t2/mode_status_service.hpp" | Preprocessor directive | Applies #include "booster_t2/mode_status_service.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | int main(int argc, char** argv) | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | bool json = false; | Assignment / declaration | Sets or initializes state with bool json = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 12 | argc &gt;= 2 && | Statement / continuation | Contributes argc &gt;= 2 && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | std::string(argv[1]) == "--json") | Call, signature or argument list | Uses std::string in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::string |
| 14 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 15 | json = true; | Assignment / declaration | Sets or initializes state with json = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 16 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | booster_t2::ModeStatusService service; | Statement / continuation | Contributes booster_t2::ModeStatusService service; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | auto result = | Statement / continuation | Contributes auto result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | service.query( | Call, signature or argument list | Uses service.query in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.query |
| 22 | booster_t2::StartupProfile::MOCK); | Statement / continuation | Contributes booster_t2::StartupProfile::MOCK); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 24 | booster_t2::ModeStatusFormatter formatter; | Statement / continuation | Contributes booster_t2::ModeStatusFormatter formatter; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 26 | if (json) | Branch, loop or handler | Controls the following block with if (json). | Can change which calls and state updates execute. | Enclosing implementation |
| 27 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 28 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | &lt;&lt; formatter.toJson(result) | Call, signature or argument list | Uses formatter.toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.toJson |
| 30 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 31 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 32 | else | Branch, loop or handler | Controls the following block with else. | Can change which calls and state updates execute. | Enclosing implementation |
| 33 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 34 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | &lt;&lt; formatter.toText(result); | Call, signature or argument list | Uses formatter.toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.toText |
| 36 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | return | Statement / continuation | Contributes return to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | result.query_state == | Statement / continuation | Contributes result.query_state == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | booster_t2::ModeStatusQueryState::OK | Statement / continuation | Contributes booster_t2::ModeStatusQueryState::OK to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | ? 0 | Statement / continuation | Contributes ? 0 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | : 1; | Statement / continuation | Contributes : 1; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-fad558175a93f4"></a>

#### 10.1189 Booster_T2/tools/booster_odometry.cpp

- Package and format — · cpp · mode depends on caller. 66 lines.
- Role booster odometry — Project utility, simulated runtime, deployment or SDK inspection/motion probe.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/odometry_formatter.hpp](part_076.md#f-4873a47821cf03), [Booster_T2/include/booster_t2/odometry_monitor.hpp](part_076.md#f-d5d90fd44deb3b), [Booster_T2/include/booster_t2/odometry_service.hpp](part_076.md#f-41e81c2b19ad01), [Booster_T2/include/booster_t2/odometry_validator.hpp](part_076.md#f-7e56b06e5aca69).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <iostream>
    2  #include <string>
    3  
    4  #include "booster_t2/odometry_formatter.hpp"
    5  #include "booster_t2/odometry_monitor.hpp"
    6  #include "booster_t2/odometry_service.hpp"
    7  #include "booster_t2/odometry_validator.hpp"
    8  
    9  int main(int argc, char** argv)
   10  {
   11      bool json = false;
   12  
   13      if (
   14          argc >= 2 &&
   15          std::string(argv[1]) ==
   16              "--json")
   17      {
   18          json = true;
   19      }
   20  
   21      booster_t2::OdometryService service;
   22  
   23      const auto sample =
   24          service.read(
   25              booster_t2::StartupProfile::MOCK);
   26  
   27      booster_t2::OdometryMonitor monitor(
   28          1000000000ULL);
   29  
   30      const auto status =
   31          monitor.evaluate(
   32              sample,
   33              1200000000ULL);
   34  
   35      booster_t2::OdometryValidator validator;
   36  
   37      const auto validation =
   38          validator.validate(sample);
   39  
   40      booster_t2::OdometryFormatter formatter;
   41  
   42      if (json)
   43      {
   44          std::cout
   45              << formatter.toJson(
   46                     sample,
   47                     status,
   48                     validation)
   49              << std::endl;
   50      }
   51      else
   52      {
   53          std::cout
   54              << formatter.toText(
   55                     sample,
   56                     status,
   57                     validation);
   58      }
   59  
   60      return
   61          status.health ==
   62                      booster_t2::OdometryHealth::OK &&
   63                  validation.overall_valid
   64              ? 0
   65              : 1;
   66  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | #include "booster_t2/odometry_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/odometry_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include "booster_t2/odometry_monitor.hpp" | Preprocessor directive | Applies #include "booster_t2/odometry_monitor.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 | #include "booster_t2/odometry_service.hpp" | Preprocessor directive | Applies #include "booster_t2/odometry_service.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 7 | #include "booster_t2/odometry_validator.hpp" | Preprocessor directive | Applies #include "booster_t2/odometry_validator.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | int main(int argc, char** argv) | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | bool json = false; | Assignment / declaration | Sets or initializes state with bool json = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | if ( | Branch, loop or handler | Controls the following block with if (. | Can change which calls and state updates execute. | Enclosing implementation |
| 14 | argc &gt;= 2 && | Statement / continuation | Contributes argc &gt;= 2 && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | std::string(argv[1]) == | Call, signature or argument list | Uses std::string in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | std::string |
| 16 | "--json") | Statement / continuation | Contributes "--json") to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 | json = true; | Assignment / declaration | Sets or initializes state with json = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 19 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | booster_t2::OdometryService service; | Statement / continuation | Contributes booster_t2::OdometryService service; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | const auto sample = | Statement / continuation | Contributes const auto sample = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | service.read( | Call, signature or argument list | Uses service.read in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.read |
| 25 | booster_t2::StartupProfile::MOCK); | Statement / continuation | Contributes booster_t2::StartupProfile::MOCK); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | booster_t2::OdometryMonitor monitor( | Call, signature or argument list | Uses monitor in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | monitor |
| 28 | 1000000000ULL); | Statement / continuation | Contributes 1000000000ULL); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | const auto status = | Statement / continuation | Contributes const auto status = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | monitor.evaluate( | Call, signature or argument list | Uses monitor.evaluate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | monitor.evaluate |
| 32 | sample, | Statement / continuation | Contributes sample, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | 1200000000ULL); | Statement / continuation | Contributes 1200000000ULL); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | booster_t2::OdometryValidator validator; | Statement / continuation | Contributes booster_t2::OdometryValidator validator; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | const auto validation = | Statement / continuation | Contributes const auto validation = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | validator.validate(sample); | Call, signature or argument list | Uses validator.validate in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | validator.validate |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | booster_t2::OdometryFormatter formatter; | Statement / continuation | Contributes booster_t2::OdometryFormatter formatter; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | if (json) | Branch, loop or handler | Controls the following block with if (json). | Can change which calls and state updates execute. | Enclosing implementation |
| 43 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 44 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | &lt;&lt; formatter.toJson( | Call, signature or argument list | Uses formatter.toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.toJson |
| 46 | sample, | Statement / continuation | Contributes sample, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | status, | Statement / continuation | Contributes status, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | validation) | Statement / continuation | Contributes validation) to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 50 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 51 | else | Branch, loop or handler | Controls the following block with else. | Can change which calls and state updates execute. | Enclosing implementation |
| 52 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 53 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | &lt;&lt; formatter.toText( | Call, signature or argument list | Uses formatter.toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.toText |
| 55 | sample, | Statement / continuation | Contributes sample, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | status, | Statement / continuation | Contributes status, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | validation); | Statement / continuation | Contributes validation); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | return | Statement / continuation | Contributes return to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | status.health == | Statement / continuation | Contributes status.health == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | booster_t2::OdometryHealth::OK && | Statement / continuation | Contributes booster_t2::OdometryHealth::OK && to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 | validation.overall_valid | Statement / continuation | Contributes validation.overall_valid to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | ? 0 | Statement / continuation | Contributes ? 0 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | : 1; | Statement / continuation | Contributes : 1; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-21fab260a8a7aa"></a>

#### 10.1190 Booster_T2/tools/booster_omni_motion.cpp

- Package and format — · cpp · mode depends on caller. 74 lines.
- Role booster omni motion — Project utility, simulated runtime, deployment or SDK inspection/motion probe.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/omni_motion_formatter.hpp](part_076.md#f-9b7ac2a5390a54), [Booster_T2/include/booster_t2/omni_motion_service.hpp](part_076.md#f-9f3586c95366b5).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <iostream>
    2  #include <string>
    3  
    4  #include "booster_t2/omni_motion_formatter.hpp"
    5  #include "booster_t2/omni_motion_service.hpp"
    6  
    7  int main(int argc, char** argv)
    8  {
    9      bool reverse = false;
   10      bool json = false;
   11  
   12      for (int i = 1; i < argc; ++i)
   13      {
   14          const std::string arg =
   15              argv[i];
   16  
   17          if (arg == "--reverse")
   18          {
   19              reverse = true;
   20          }
   21          else if (arg == "--json")
   22          {
   23              json = true;
   24          }
   25      }
   26  
   27      const float sign =
   28          reverse
   29              ? -1.0F
   30              : 1.0F;
   31  
   32      booster_t2::OmniMotionRequest request;
   33  
   34      request.vx_mps =
   35          sign * 0.08F;
   36  
   37      request.vy_mps =
   38          sign * 0.06F;
   39  
   40      request.vyaw_rad_s =
   41          sign * 0.15F;
   42  
   43      request.duration_ms =
   44          1000;
   45  
   46      request.enable_hardware = true;
   47      request.enable_commands = true;
   48      request.explicit_execute = true;
   49  
   50      booster_t2::OmniMotionService service;
   51  
   52      const auto result =
   53          service.executeMock(request);
   54  
   55      booster_t2::OmniMotionFormatter formatter;
   56  
   57      if (json)
   58      {
   59          std::cout
   60              << formatter.toJson(result)
   61              << std::endl;
   62      }
   63      else
   64      {
   65          std::cout
   66              << formatter.toText(result);
   67      }
   68  
   69      return
   70          result.status ==
   71                  booster_t2::OmniMotionStatus::SUCCESS
   72              ? 0
   73              : 1;
   74  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | #include "booster_t2/omni_motion_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/omni_motion_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include "booster_t2/omni_motion_service.hpp" | Preprocessor directive | Applies #include "booster_t2/omni_motion_service.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | int main(int argc, char** argv) | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | bool reverse = false; | Assignment / declaration | Sets or initializes state with bool reverse = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 10 | bool json = false; | Assignment / declaration | Sets or initializes state with bool json = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | for (int i = 1; i &lt; argc; ++i) | Branch, loop or handler | Controls the following block with for (int i = 1; i &lt; argc; ++i). | Can change which calls and state updates execute. | Enclosing implementation |
| 13 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 14 | const std::string arg = | Statement / continuation | Contributes const std::string arg = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | argv[i]; | Statement / continuation | Contributes argv[i]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | if (arg == "--reverse") | Branch, loop or handler | Controls the following block with if (arg == "--reverse"). | Can change which calls and state updates execute. | Enclosing implementation |
| 18 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 19 | reverse = true; | Assignment / declaration | Sets or initializes state with reverse = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 20 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 | else if (arg == "--json") | Branch, loop or handler | Controls the following block with else if (arg == "--json"). | Can change which calls and state updates execute. | Enclosing implementation |
| 22 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 23 | json = true; | Assignment / declaration | Sets or initializes state with json = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 24 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 25 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | const float sign = | Statement / continuation | Contributes const float sign = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | reverse | Statement / continuation | Contributes reverse to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | ? -1.0F | Statement / continuation | Contributes ? -1.0F to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | : 1.0F; | Statement / continuation | Contributes : 1.0F; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | booster_t2::OmniMotionRequest request; | Statement / continuation | Contributes booster_t2::OmniMotionRequest request; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | request.vx_mps = | Statement / continuation | Contributes request.vx_mps = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | sign * 0.08F; | Statement / continuation | Contributes sign * 0.08F; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | request.vy_mps = | Statement / continuation | Contributes request.vy_mps = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | sign * 0.06F; | Statement / continuation | Contributes sign * 0.06F; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | request.vyaw_rad_s = | Statement / continuation | Contributes request.vyaw_rad_s = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | sign * 0.15F; | Statement / continuation | Contributes sign * 0.15F; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | request.duration_ms = | Statement / continuation | Contributes request.duration_ms = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | 1000; | Statement / continuation | Contributes 1000; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | request.enable_hardware = true; | Assignment / declaration | Sets or initializes state with request.enable_hardware = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 47 | request.enable_commands = true; | Assignment / declaration | Sets or initializes state with request.enable_commands = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 48 | request.explicit_execute = true; | Assignment / declaration | Sets or initializes state with request.explicit_execute = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | booster_t2::OmniMotionService service; | Statement / continuation | Contributes booster_t2::OmniMotionService service; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 52 | const auto result = | Statement / continuation | Contributes const auto result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | service.executeMock(request); | Call, signature or argument list | Uses service.executeMock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.executeMock |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | booster_t2::OmniMotionFormatter formatter; | Statement / continuation | Contributes booster_t2::OmniMotionFormatter formatter; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 | if (json) | Branch, loop or handler | Controls the following block with if (json). | Can change which calls and state updates execute. | Enclosing implementation |
| 58 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 59 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | &lt;&lt; formatter.toJson(result) | Call, signature or argument list | Uses formatter.toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.toJson |
| 61 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 62 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 63 | else | Branch, loop or handler | Controls the following block with else. | Can change which calls and state updates execute. | Enclosing implementation |
| 64 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 65 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 | &lt;&lt; formatter.toText(result); | Call, signature or argument list | Uses formatter.toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.toText |
| 67 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 | return | Statement / continuation | Contributes return to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | result.status == | Statement / continuation | Contributes result.status == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | booster_t2::OmniMotionStatus::SUCCESS | Statement / continuation | Contributes booster_t2::OmniMotionStatus::SUCCESS to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 | ? 0 | Statement / continuation | Contributes ? 0 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 | : 1; | Statement / continuation | Contributes : 1; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-835e09eabf536f"></a>

#### 10.1191 Booster_T2/tools/booster_posture.cpp

- Package and format — · cpp · mode depends on caller. 66 lines.
- Role booster posture — Project utility, simulated runtime, deployment or SDK inspection/motion probe.
- Entry CMake compilation unit.
- References [Booster_T2/include/booster_t2/posture_formatter.hpp](part_076.md#f-b4a582a66abb83), [Booster_T2/include/booster_t2/posture_service.hpp](part_076.md#f-bba6b949726bbb).
- Referenced by No incoming static filename match.

**Original source with line numbers**

```cpp
    1  #include <iostream>
    2  #include <string>
    3  
    4  #include "booster_t2/posture_formatter.hpp"
    5  #include "booster_t2/posture_service.hpp"
    6  
    7  int main(int argc, char** argv)
    8  {
    9      bool json = false;
   10  
   11      booster_t2::PostureCommand command =
   12          booster_t2::PostureCommand::ENTER_PREPARE;
   13  
   14      for (int i = 1; i < argc; ++i)
   15      {
   16          const std::string arg =
   17              argv[i];
   18  
   19          if (arg == "--json")
   20          {
   21              json = true;
   22          }
   23          else if (arg == "--get-up")
   24          {
   25              command =
   26                  booster_t2::PostureCommand::GET_UP;
   27          }
   28      }
   29  
   30      booster_t2::PostureCommandRequest request;
   31  
   32      request.command = command;
   33  
   34      /*
   35       * This is MOCK only.
   36       * Real hardware is never accessed here.
   37       */
   38      request.enable_hardware = true;
   39      request.enable_commands = true;
   40      request.explicit_execute = true;
   41  
   42      booster_t2::PostureService service;
   43  
   44      auto result =
   45          service.executeMock(request);
   46  
   47      booster_t2::PostureFormatter formatter;
   48  
   49      if (json)
   50      {
   51          std::cout
   52              << formatter.toJson(result)
   53              << std::endl;
   54      }
   55      else
   56      {
   57          std::cout
   58              << formatter.toText(result);
   59      }
   60  
   61      return
   62          result.status ==
   63                  booster_t2::PostureCommandStatus::SUCCESS
   64              ? 0
   65              : 1;
   66  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #include &lt;iostream&gt; | Preprocessor directive | Applies #include &lt;iostream&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 2 | #include &lt;string&gt; | Preprocessor directive | Applies #include &lt;string&gt; before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | #include "booster_t2/posture_formatter.hpp" | Preprocessor directive | Applies #include "booster_t2/posture_formatter.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 5 | #include "booster_t2/posture_service.hpp" | Preprocessor directive | Applies #include "booster_t2/posture_service.hpp" before C/C++ compilation. | Removing it can change declarations, visibility or build configuration. | Compiler and included files |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | int main(int argc, char** argv) | Call, signature or argument list | Uses main in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | main |
| 8 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 9 | bool json = false; | Assignment / declaration | Sets or initializes state with bool json = false;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | booster_t2::PostureCommand command = | Statement / continuation | Contributes booster_t2::PostureCommand command = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | booster_t2::PostureCommand::ENTER_PREPARE; | Statement / continuation | Contributes booster_t2::PostureCommand::ENTER_PREPARE; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | for (int i = 1; i &lt; argc; ++i) | Branch, loop or handler | Controls the following block with for (int i = 1; i &lt; argc; ++i). | Can change which calls and state updates execute. | Enclosing implementation |
| 15 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 16 | const std::string arg = | Statement / continuation | Contributes const std::string arg = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | argv[i]; | Statement / continuation | Contributes argv[i]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | if (arg == "--json") | Branch, loop or handler | Controls the following block with if (arg == "--json"). | Can change which calls and state updates execute. | Enclosing implementation |
| 20 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 | json = true; | Assignment / declaration | Sets or initializes state with json = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 22 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 23 | else if (arg == "--get-up") | Branch, loop or handler | Controls the following block with else if (arg == "--get-up"). | Can change which calls and state updates execute. | Enclosing implementation |
| 24 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 25 | command = | Statement / continuation | Contributes command = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | booster_t2::PostureCommand::GET_UP; | Statement / continuation | Contributes booster_t2::PostureCommand::GET_UP; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 28 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | booster_t2::PostureCommandRequest request; | Statement / continuation | Contributes booster_t2::PostureCommandRequest request; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | request.command = command; | Assignment / declaration | Sets or initializes state with request.command = command;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | /* | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 35 | * This is MOCK only. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 36 | * Real hardware is never accessed here. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 37 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 38 | request.enable_hardware = true; | Assignment / declaration | Sets or initializes state with request.enable_hardware = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 39 | request.enable_commands = true; | Assignment / declaration | Sets or initializes state with request.enable_commands = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 40 | request.explicit_execute = true; | Assignment / declaration | Sets or initializes state with request.explicit_execute = true;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | booster_t2::PostureService service; | Statement / continuation | Contributes booster_t2::PostureService service; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | auto result = | Statement / continuation | Contributes auto result = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | service.executeMock(request); | Call, signature or argument list | Uses service.executeMock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | service.executeMock |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | booster_t2::PostureFormatter formatter; | Statement / continuation | Contributes booster_t2::PostureFormatter formatter; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | if (json) | Branch, loop or handler | Controls the following block with if (json). | Can change which calls and state updates execute. | Enclosing implementation |
| 50 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 51 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | &lt;&lt; formatter.toJson(result) | Call, signature or argument list | Uses formatter.toJson in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.toJson |
| 53 | &lt;&lt; std::endl; | JSX or markup | Contributes &lt;&lt; std::endl; to the rendered component. | Used when the enclosing frontend component renders. | React/component |
| 54 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 55 | else | Branch, loop or handler | Controls the following block with else. | Can change which calls and state updates execute. | Enclosing implementation |
| 56 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 57 | std::cout | Statement / continuation | Contributes std::cout to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | &lt;&lt; formatter.toText(result); | Call, signature or argument list | Uses formatter.toText in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | formatter.toText |
| 59 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | return | Statement / continuation | Contributes return to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | result.status == | Statement / continuation | Contributes result.status == to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 | booster_t2::PostureCommandStatus::SUCCESS | Statement / continuation | Contributes booster_t2::PostureCommandStatus::SUCCESS to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | ? 0 | Statement / continuation | Contributes ? 0 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | : 1; | Statement / continuation | Contributes : 1; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

