# Source atlas · Part 3

[Complete project analysis](../../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md) · [Section 10 index](../10_source_atlas.md) · [Previous part](part_002.md) · [Next part](part_004.md)

<a id="f-344c9d33063a8e"></a>

#### 10.64 Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/perception_fusion_node.py

- Package and format booster_t2_perception · python · mode depends on caller. 1369 lines.
- Role Unified humanoid perception fusion node..
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by No incoming static filename match.
- Definitions PerceptionFusionNode L58, main L1336, __init__ L60, _create_json_subscription L334, _on_segmentation_mask L378, _on_objects L419, _object_label L500, _active_functions L527, _build_overall_result L561, _on_image L950, callback L341.

**Original source with line numbers**

```python
    1  #!/usr/bin/env python3
    2  
    3  """
    4  Unified humanoid perception fusion node.
    5  
    6  Runs on the perception/Jetson side.
    7  
    8  Current inputs:
    9      /perception/debug_image
   10          sensor_msgs/msg/Image
   11  
   12      /perception/objects
   13          std_msgs/msg/String
   14  
   15  Optional future semantic inputs:
   16      /perception/face_recognition/result
   17      /perception/facial_expression/result
   18      /perception/action/result
   19      /perception/ocr/result
   20      /perception/apriltag/result
   21      /perception/segmentation/result_json
   22  
   23  Unified Dashboard-facing outputs:
   24      /perception/fused/image/compressed
   25          sensor_msgs/msg/CompressedImage
   26  
   27      /perception/fused/result
   28          std_msgs/msg/String
   29  
   30  The Dashboard receives ONE final visual stream.
   31  """
   32  
   33  from __future__ import annotations
   34  
   35  import json
   36  import threading
   37  import time
   38  from typing import Any
   39  
   40  import cv2
   41  import numpy as np
   42  
   43  import rclpy
   44  
   45  from cv_bridge import CvBridge
   46  
   47  from rclpy.node import Node
   48  from rclpy.qos import QoSProfile
   49  
   50  from sensor_msgs.msg import (
   51      CompressedImage,
   52      Image,
   53  )
   54  
   55  from std_msgs.msg import String
   56  
   57  
   58  class PerceptionFusionNode(Node):
   59  
   60      def __init__(self):
   61  
   62          super().__init__(
   63              "perception_fusion_node"
   64          )
   65  
   66  
   67          # ----------------------------------------------------
   68          # Parameters
   69          # ----------------------------------------------------
   70  
   71          self.declare_parameter(
   72              "image_input_topic",
   73              "/perception/debug_image",
   74          )
   75  
   76          self.declare_parameter(
   77              "object_input_topic",
   78              "/perception/objects",
   79          )
   80  
   81          self.declare_parameter(
   82              "fused_image_topic",
   83              "/perception/fused/image/compressed",
   84          )
   85  
   86          self.declare_parameter(
   87              "fused_result_topic",
   88              "/perception/fused/result",
   89          )
   90  
   91          self.declare_parameter(
   92              "jpeg_quality",
   93              80,
   94          )
   95  
   96          self.declare_parameter(
   97              "fused_image_period_sec",
   98              5.0,
   99          )
  100  
  101          self.declare_parameter(
  102              "active_functions",
  103              [
  104                  "object_detection",
  105              ],
  106          )
  107  
  108  
  109          self._image_input_topic = str(
  110              self.get_parameter(
  111                  "image_input_topic"
  112              ).value
  113          )
  114  
  115          self._object_input_topic = str(
  116              self.get_parameter(
  117                  "object_input_topic"
  118              ).value
  119          )
  120  
  121          self._fused_image_topic = str(
  122              self.get_parameter(
  123                  "fused_image_topic"
  124              ).value
  125          )
  126  
  127          self._fused_result_topic = str(
  128              self.get_parameter(
  129                  "fused_result_topic"
  130              ).value
  131          )
  132  
  133          self._jpeg_quality = int(
  134              self.get_parameter(
  135                  "jpeg_quality"
  136              ).value
  137          )
  138  
  139          self._fused_image_period_sec = max(
  140              0.1,
  141              float(
  142                  self.get_parameter(
  143                      "fused_image_period_sec"
  144                  ).value
  145              ),
  146          )
  147  
  148          self._last_fused_image_publish_monotonic = (
  149              0.0
  150          )
  151  
  152  
  153          # ----------------------------------------------------
  154          # Runtime
  155          # ----------------------------------------------------
  156  
  157          self._lock = threading.RLock()
  158  
  159          self._bridge = CvBridge()
  160  
  161          self._latest_objects = []
  162  
  163          self._latest_object_payload = {}
  164  
  165          self._semantic_results: dict[
  166              str,
  167              Any,
  168          ] = {
  169              "face_recognition":
  170                  None,
  171  
  172              "facial_expression":
  173                  None,
  174  
  175              "action_recognition":
  176                  None,
  177  
  178              "ocr":
  179                  None,
  180  
  181              "apriltag":
  182                  None,
  183  
  184              "segmentation":
  185                  None,
  186          }
  187  
  188          self._frame_sequence = 0
  189  
  190          #
  191          # Latest segmentation mask is held locally and composed
  192          # into the single fused image.
  193          #
  194          self._latest_segmentation_mask = None
  195  
  196          self._latest_segmentation_mask_timestamp = (
  197              0.0
  198          )
  199  
  200  
  201          qos = QoSProfile(
  202              depth=5
  203          )
  204  
  205  
  206          # ----------------------------------------------------
  207          # Existing current inputs
  208          # ----------------------------------------------------
  209  
  210          self._image_subscription = (
  211              self.create_subscription(
  212                  Image,
  213                  self._image_input_topic,
  214                  self._on_image,
  215                  qos,
  216              )
  217          )
  218  
  219          self._object_subscription = (
  220              self.create_subscription(
  221                  String,
  222                  self._object_input_topic,
  223                  self._on_objects,
  224                  qos,
  225              )
  226          )
  227  
  228  
  229          self._segmentation_mask_subscription = (
  230              self.create_subscription(
  231                  Image,
  232                  "/perception/segmentation/mask_image",
  233                  self._on_segmentation_mask,
  234                  qos,
  235              )
  236          )
  237  
  238  
  239          # ----------------------------------------------------
  240          # Future lightweight semantic inputs
  241          # ----------------------------------------------------
  242  
  243          self._create_json_subscription(
  244              "/perception/face_recognition/result",
  245              "face_recognition",
  246              qos,
  247          )
  248  
  249          self._create_json_subscription(
  250              "/perception/facial_expression/result",
  251              "facial_expression",
  252              qos,
  253          )
  254  
  255          self._create_json_subscription(
  256              "/perception/action/result",
  257              "action_recognition",
  258              qos,
  259          )
  260  
  261          self._create_json_subscription(
  262              "/perception/ocr/result",
  263              "ocr",
  264              qos,
  265          )
  266  
  267          self._create_json_subscription(
  268              "/perception/apriltag/result",
  269              "apriltag",
  270              qos,
  271          )
  272  
  273          self._create_json_subscription(
  274              "/perception/segmentation/result_json",
  275              "segmentation",
  276              qos,
  277          )
  278  
  279  
  280          # ----------------------------------------------------
  281          # Unified outputs
  282          # ----------------------------------------------------
  283  
  284          self._image_publisher = (
  285              self.create_publisher(
  286                  CompressedImage,
  287                  self._fused_image_topic,
  288                  qos,
  289              )
  290          )
  291  
  292          self._result_publisher = (
  293              self.create_publisher(
  294                  String,
  295                  self._fused_result_topic,
  296                  qos,
  297              )
  298          )
  299  
  300  
  301          self.get_logger().info(
  302              "Unified perception fusion node started"
  303          )
  304  
  305          self.get_logger().info(
  306              "image_input="
  307              +
  308              self._image_input_topic
  309          )
  310  
  311          self.get_logger().info(
  312              "object_input="
  313              +
  314              self._object_input_topic
  315          )
  316  
  317          self.get_logger().info(
  318              "fused_image="
  319              +
  320              self._fused_image_topic
  321          )
  322  
  323          self.get_logger().info(
  324              "fused_result="
  325              +
  326              self._fused_result_topic
  327          )
  328  
  329  
  330      # ========================================================
  331      # Optional semantic result subscriber
  332      # ========================================================
  333  
  334      def _create_json_subscription(
  335          self,
  336          topic: str,
  337          key: str,
  338          qos: QoSProfile,
  339      ):
  340  
  341          def callback(
  342              message: String,
  343          ):
  344  
  345              try:
  346  
  347                  payload = json.loads(
  348                      message.data
  349                  )
  350  
  351              except Exception:
  352  
  353                  payload = {
  354                      "raw":
  355                          message.data,
  356                  }
  357  
  358  
  359              with self._lock:
  360  
  361                  self._semantic_results[
  362                      key
  363                  ] = payload
  364  
  365  
  366          self.create_subscription(
  367              String,
  368              topic,
  369              callback,
  370              qos,
  371          )
  372  
  373  
  374      # ========================================================
  375      # Segmentation mask
  376      # ========================================================
  377  
  378      def _on_segmentation_mask(
  379          self,
  380          message: Image,
  381      ):
  382  
  383          try:
  384  
  385              mask = (
  386                  self._bridge
  387                  .imgmsg_to_cv2(
  388                      message,
  389                      desired_encoding="mono8",
  390                  )
  391              )
  392  
  393          except Exception as exc:
  394  
  395              self.get_logger().warning(
  396                  "Segmentation mask conversion failed: "
  397                  +
  398                  str(exc)
  399              )
  400  
  401              return
  402  
  403  
  404          with self._lock:
  405  
  406              self._latest_segmentation_mask = (
  407                  mask.copy()
  408              )
  409  
  410              self._latest_segmentation_mask_timestamp = (
  411                  time.monotonic()
  412              )
  413  
  414  
  415      # ========================================================
  416      # Object Detection metadata
  417      # ========================================================
  418  
  419      def _on_objects(
  420          self,
  421          message: String,
  422      ):
  423  
  424          try:
  425  
  426              payload = json.loads(
  427                  message.data
  428              )
  429  
  430          except Exception as exc:
  431  
  432              self.get_logger().warning(
  433                  "Object Detection JSON rejected: "
  434                  +
  435                  str(exc)
  436              )
  437  
  438              return
  439  
  440  
  441          detections = []
  442  
  443  
  444          if isinstance(
  445              payload,
  446              list,
  447          ):
  448  
  449              detections = payload
  450  
  451  
  452          elif isinstance(
  453              payload,
  454              dict,
  455          ):
  456  
  457              for key in (
  458                  "detections",
  459                  "objects",
  460                  "object_detections",
  461              ):
  462  
  463                  candidate = payload.get(
  464                      key
  465                  )
  466  
  467                  if isinstance(
  468                      candidate,
  469                      list,
  470                  ):
  471  
  472                      detections = candidate
  473                      break
  474  
  475  
  476          with self._lock:
  477  
  478              self._latest_objects = list(
  479                  detections
  480              )
  481  
  482              self._latest_object_payload = (
  483                  payload
  484                  if isinstance(
  485                      payload,
  486                      dict,
  487                  )
  488                  else {
  489                      "objects":
  490                          detections,
  491                  }
  492              )
  493  
  494  
  495      # ========================================================
  496      # Helpers
  497      # ========================================================
  498  
  499      @staticmethod
  500      def _object_label(
  501          item: dict,
  502      ) -> str:
  503  
  504          for key in (
  505              "class_name",
  506              "class",
  507              "label",
  508              "name",
  509          ):
  510  
  511              value = item.get(
  512                  key
  513              )
  514  
  515              if value not in (
  516                  None,
  517                  "",
  518              ):
  519  
  520                  return str(
  521                      value
  522                  ).strip()
  523  
  524          return "object"
  525  
  526  
  527      def _active_functions(
  528          self,
  529      ) -> list[str]:
  530  
  531          value = (
  532              self.get_parameter(
  533                  "active_functions"
  534              ).value
  535          )
  536  
  537  
  538          if isinstance(
  539              value,
  540              (
  541                  list,
  542                  tuple,
  543              ),
  544          ):
  545  
  546              return [
  547                  str(item)
  548                  for item in value
  549              ]
  550  
  551  
  552          return [
  553              "object_detection"
  554          ]
  555  
  556  
  557      # ========================================================
  558      # Overall natural-language result
  559      # ========================================================
  560  
  561      def _build_overall_result(
  562          self,
  563          *,
  564          active_functions: list[str],
  565          objects: list,
  566          semantics: dict,
  567      ) -> str:
  568  
  569          sentences = []
  570  
  571  
  572          # ----------------------------------------------------
  573          # Object Detection
  574          # ----------------------------------------------------
  575  
  576          if (
  577              "object_detection"
  578              in active_functions
  579          ):
  580  
  581              labels = []
  582  
  583              for item in objects:
  584  
  585                  if not isinstance(
  586                      item,
  587                      dict,
  588                  ):
  589                      continue
  590  
  591  
  592                  label = (
  593                      self._object_label(
  594                          item
  595                      )
  596                      .lower()
  597                  )
  598  
  599  
  600                  labels.append(
  601                      label
  602                  )
  603  
  604  
  605              person_count = (
  606                  labels.count(
  607                      "person"
  608                  )
  609              )
  610  
  611  
  612              if person_count == 1:
  613  
  614                  sentences.append(
  615                      "There is a person "
  616                      "in front of the robot."
  617                  )
  618  
  619  
  620              elif person_count > 1:
  621  
  622                  sentences.append(
  623                      f"There are {person_count} people "
  624                      "in front of the robot."
  625                  )
  626  
  627  
  628              elif labels:
  629  
  630                  unique = []
  631  
  632                  for label in labels:
  633  
  634                      if label not in unique:
  635  
  636                          unique.append(
  637                              label
  638                          )
  639  
  640  
  641                  sentences.append(
  642                      "Detected objects: "
  643                      +
  644                      ", ".join(
  645                          unique[:5]
  646                      )
  647                      +
  648                      "."
  649                  )
  650  
  651  
  652          # ----------------------------------------------------
  653          # Face Recognition
  654          # ----------------------------------------------------
  655  
  656          if (
  657              "face_recognition"
  658              in active_functions
  659          ):
  660  
  661              result = semantics.get(
  662                  "face_recognition"
  663              )
  664  
  665  
  666              if isinstance(
  667                  result,
  668                  dict,
  669              ):
  670  
  671                  name = (
  672                      result.get(
  673                          "name"
  674                      )
  675                      or
  676                      result.get(
  677                          "identity"
  678                      )
  679                      or
  680                      result.get(
  681                          "person"
  682                      )
  683                  )
  684  
  685  
  686                  if name:
  687  
  688                      sentences.append(
  689                          "The detected person is "
  690                          f"recognized as {name}."
  691                      )
  692  
  693  
  694          # ----------------------------------------------------
  695          # Facial Expression
  696          # ----------------------------------------------------
  697  
  698          if (
  699              "facial_expression"
  700              in active_functions
  701          ):
  702  
  703              result = semantics.get(
  704                  "facial_expression"
  705              )
  706  
  707  
  708              if isinstance(
  709                  result,
  710                  dict,
  711              ):
  712  
  713                  expression = (
  714                      result.get(
  715                          "expression"
  716                      )
  717                      or
  718                      result.get(
  719                          "label"
  720                      )
  721                  )
  722  
  723  
  724                  if expression:
  725  
  726                      expression = (
  727                          str(
  728                              expression
  729                          )
  730                          .strip()
  731                          .lower()
  732                      )
  733  
  734  
  735                      if expression in (
  736                          "happy",
  737                          "smile",
  738                          "smiling",
  739                      ):
  740  
  741                          sentences.append(
  742                              "The person appears "
  743                              "to be smiling."
  744                          )
  745  
  746                      else:
  747  
  748                          sentences.append(
  749                              "The detected facial expression "
  750                              f"appears {expression}."
  751                          )
  752  
  753  
  754          # ----------------------------------------------------
  755          # Action / Human-object interaction
  756          # ----------------------------------------------------
  757  
  758          if (
  759              "action_recognition"
  760              in active_functions
  761          ):
  762  
  763              result = semantics.get(
  764                  "action_recognition"
  765              )
  766  
  767  
  768              if isinstance(
  769                  result,
  770                  dict,
  771              ):
  772  
  773                  action = (
  774                      result.get(
  775                          "action"
  776                      )
  777                      or
  778                      result.get(
  779                          "label"
  780                      )
  781                  )
  782  
  783                  target = (
  784                      result.get(
  785                          "object"
  786                      )
  787                      or
  788                      result.get(
  789                          "target"
  790                      )
  791                  )
  792  
  793  
  794                  if action and target:
  795  
  796                      sentences.append(
  797                          "The person is "
  798                          f"{action} {target}."
  799                      )
  800  
  801  
  802                  elif action:
  803  
  804                      sentences.append(
  805                          "Detected action: "
  806                          f"{action}."
  807                      )
  808  
  809  
  810          # ----------------------------------------------------
  811          # OCR
  812          # ----------------------------------------------------
  813  
  814          if (
  815              "ocr"
  816              in active_functions
  817          ):
  818  
  819              result = semantics.get(
  820                  "ocr"
  821              )
  822  
  823  
  824              if isinstance(
  825                  result,
  826                  dict,
  827              ):
  828  
  829                  text = (
  830                      result.get(
  831                          "text"
  832                      )
  833                      or
  834                      result.get(
  835                          "result"
  836                      )
  837                  )
  838  
  839  
  840                  if text:
  841  
  842                      sentences.append(
  843                          'Detected text: "'
  844                          +
  845                          str(
  846                              text
  847                          )
  848                          +
  849                          '".'
  850                      )
  851  
  852  
  853          # ----------------------------------------------------
  854          # AprilTag
  855          # ----------------------------------------------------
  856  
  857          if (
  858              "apriltag"
  859              in active_functions
  860          ):
  861  
  862              result = semantics.get(
  863                  "apriltag"
  864              )
  865  
  866  
  867              if isinstance(
  868                  result,
  869                  dict,
  870              ):
  871  
  872                  tag_id = (
  873                      result.get(
  874                          "id"
  875                      )
  876                  )
  877  
  878                  name = (
  879                      result.get(
  880                          "name"
  881                      )
  882                  )
  883  
  884                  description = (
  885                      result.get(
  886                          "description"
  887                      )
  888                  )
  889  
  890  
  891                  if (
  892                      tag_id is not None
  893                      and
  894                      name
  895                  ):
  896  
  897                      sentence = (
  898                          f"AprilTag {tag_id} "
  899                          f"identifies {name}."
  900                      )
  901  
  902  
  903                      if description:
  904  
  905                          sentence += (
  906                              " "
  907                              +
  908                              str(
  909                                  description
  910                              )
  911                          )
  912  
  913  
  914                      sentences.append(
  915                          sentence
  916                      )
  917  
  918  
  919                  elif tag_id is not None:
  920  
  921                      sentences.append(
  922                          f"AprilTag {tag_id} "
  923                          "was detected."
  924                      )
  925  
  926  
  927          if not sentences:
  928  
  929              return (
  930                  "No perception result "
  931                  "is currently available."
  932              )
  933  
  934  
  935          return " ".join(
  936              sentences
  937          )
  938  
  939  
  940      # ========================================================
  941      # Image callback
  942      #
  943      # Every received processed frame produces:
  944      #
  945      #   1 compressed fused image
  946      #   1 semantic result
  947      #
  948      # ========================================================
  949  
  950      def _on_image(
  951          self,
  952          message: Image,
  953      ):
  954  
  955          try:
  956  
  957              image = (
  958                  self._bridge
  959                  .imgmsg_to_cv2(
  960                      message,
  961                      desired_encoding="bgr8",
  962                  )
  963              )
  964  
  965          except Exception as exc:
  966  
  967              self.get_logger().warning(
  968                  "Image conversion failed: "
  969                  +
  970                  str(exc)
  971              )
  972  
  973              return
  974  
  975  
  976          with self._lock:
  977  
  978              objects = list(
  979                  self._latest_objects
  980              )
  981  
  982              semantics = dict(
  983                  self._semantic_results
  984              )
  985  
  986  
  987          active_functions = (
  988              self._active_functions()
  989          )
  990  
  991  
  992          # ----------------------------------------------------
  993          # Add segmentation mask to the SAME fused image.
  994          #
  995          # Do not create another Dashboard image stream.
  996          # ----------------------------------------------------
  997  
  998          if (
  999              "segmentation"
 1000              in
 1001              active_functions
 1002          ):
 1003  
 1004              with self._lock:
 1005  
 1006                  segmentation_mask = (
 1007                      None
 1008                      if
 1009                      self._latest_segmentation_mask
 1010                      is
 1011                      None
 1012                      else
 1013                      self._latest_segmentation_mask.copy()
 1014                  )
 1015  
 1016                  segmentation_age = (
 1017                      time.monotonic()
 1018                      -
 1019                      self._latest_segmentation_mask_timestamp
 1020                  )
 1021  
 1022  
 1023              #
 1024              # Segmentation is intentionally lower-rate than the
 1025              # camera.  Keep a recent mask for up to 2 seconds.
 1026              #
 1027              if (
 1028                  segmentation_mask
 1029                  is not None
 1030                  and
 1031                  segmentation_age
 1032                  <=
 1033                  2.0
 1034              ):
 1035  
 1036                  if (
 1037                      segmentation_mask.shape[:2]
 1038                      !=
 1039                      image.shape[:2]
 1040                  ):
 1041  
 1042                      segmentation_mask = (
 1043                          cv2.resize(
 1044                              segmentation_mask,
 1045                              (
 1046                                  image.shape[1],
 1047                                  image.shape[0],
 1048                              ),
 1049                              interpolation=
 1050                                  cv2.INTER_NEAREST,
 1051                          )
 1052                      )
 1053  
 1054  
 1055                  mask_active = (
 1056                      segmentation_mask
 1057                      >
 1058                      0
 1059                  )
 1060  
 1061  
 1062                  #
 1063                  # Green-tinted translucent overlay.
 1064                  #
 1065                  overlay = (
 1066                      image.copy()
 1067                  )
 1068  
 1069  
 1070                  overlay[
 1071                      mask_active
 1072                  ] = (
 1073                      0,
 1074                      255,
 1075                      0,
 1076                  )
 1077  
 1078  
 1079                  image = (
 1080                      cv2.addWeighted(
 1081                          image,
 1082                          0.72,
 1083                          overlay,
 1084                          0.28,
 1085                          0.0,
 1086                      )
 1087                  )
 1088  
 1089  
 1090          overall_result = (
 1091              self._build_overall_result(
 1092                  active_functions=
 1093                      active_functions,
 1094  
 1095                  objects=
 1096                      objects,
 1097  
 1098                  semantics=
 1099                      semantics,
 1100              )
 1101          )
 1102  
 1103  
 1104          #
 1105          # Frame identity is independent of whether
 1106          # a JPEG is published this cycle.
 1107          #
 1108          frame_id = (
 1109              message.header.frame_id
 1110              or
 1111              "perception_fused"
 1112          )
 1113  
 1114  
 1115          now_monotonic = (
 1116              time.monotonic()
 1117          )
 1118  
 1119  
 1120          publish_image_now = (
 1121              self._last_fused_image_publish_monotonic
 1122              <=
 1123              0.0
 1124              or
 1125              (
 1126                  now_monotonic
 1127                  -
 1128                  self._last_fused_image_publish_monotonic
 1129              )
 1130              >=
 1131              self._fused_image_period_sec
 1132          )
 1133  
 1134  
 1135          jpeg_bytes = 0
 1136  
 1137          image_published = False
 1138  
 1139  
 1140          # ----------------------------------------------------
 1141          # Heavy visual stream:
 1142          #
 1143          # only once every fused_image_period_sec.
 1144          # ----------------------------------------------------
 1145  
 1146          if publish_image_now:
 1147  
 1148              ok, jpeg = cv2.imencode(
 1149                  ".jpg",
 1150                  image,
 1151                  [
 1152                      int(
 1153                          cv2.IMWRITE_JPEG_QUALITY
 1154                      ),
 1155                      int(
 1156                          self._jpeg_quality
 1157                      ),
 1158                  ],
 1159              )
 1160  
 1161  
 1162              if not ok:
 1163  
 1164                  self.get_logger().warning(
 1165                      "JPEG encoding failed"
 1166                  )
 1167  
 1168              else:
 1169  
 1170                  fused_image = (
 1171                      CompressedImage()
 1172                  )
 1173  
 1174  
 1175                  fused_image.header = (
 1176                      message.header
 1177                  )
 1178  
 1179  
 1180                  fused_image.header.frame_id = (
 1181                      frame_id
 1182                  )
 1183  
 1184  
 1185                  fused_image.format = (
 1186                      "jpeg"
 1187                  )
 1188  
 1189  
 1190                  fused_image.data = (
 1191                      jpeg.tobytes()
 1192                  )
 1193  
 1194  
 1195                  self._image_publisher.publish(
 1196                      fused_image
 1197                  )
 1198  
 1199  
 1200                  jpeg_bytes = len(
 1201                      fused_image.data
 1202                  )
 1203  
 1204  
 1205                  image_published = True
 1206  
 1207  
 1208                  self._last_fused_image_publish_monotonic = (
 1209                      now_monotonic
 1210                  )
 1211  
 1212  
 1213          # ----------------------------------------------------
 1214          # Lightweight semantic stream:
 1215          #
 1216          # remains responsive on every processed frame.
 1217          # ----------------------------------------------------
 1218  
 1219          self._frame_sequence += 1
 1220  
 1221  
 1222          payload = {
 1223              "schema_version":
 1224                  "humanoid.perception.fused.v1",
 1225  
 1226              "timestamp_unix":
 1227                  time.time(),
 1228  
 1229              "frame_sequence":
 1230                  self._frame_sequence,
 1231  
 1232              "frame_id":
 1233                  frame_id,
 1234  
 1235              "active_functions":
 1236                  active_functions,
 1237  
 1238              "overall_result":
 1239                  overall_result,
 1240  
 1241              "object_count":
 1242                  len(
 1243                      objects
 1244                  ),
 1245  
 1246              "objects":
 1247                  objects,
 1248  
 1249              "detections":
 1250                  objects,
 1251  
 1252              "object_detections":
 1253                  objects,
 1254  
 1255              "face_recognition":
 1256                  semantics.get(
 1257                      "face_recognition"
 1258                  ),
 1259  
 1260              "facial_expression":
 1261                  semantics.get(
 1262                      "facial_expression"
 1263                  ),
 1264  
 1265              "action_recognition":
 1266                  semantics.get(
 1267                      "action_recognition"
 1268                  ),
 1269  
 1270              "ocr":
 1271                  semantics.get(
 1272                      "ocr"
 1273                  ),
 1274  
 1275              "apriltag":
 1276                  semantics.get(
 1277                      "apriltag"
 1278                  ),
 1279  
 1280              "segmentation":
 1281                  semantics.get(
 1282                      "segmentation"
 1283                  ),
 1284  
 1285              "image_topic":
 1286                  self._fused_image_topic,
 1287  
 1288              "result_topic":
 1289                  self._fused_result_topic,
 1290  
 1291              "single_visual_stream":
 1292                  True,
 1293  
 1294              "fused_image_period_sec":
 1295                  self._fused_image_period_sec,
 1296  
 1297              "image_published_this_cycle":
 1298                  image_published,
 1299          }
 1300  
 1301  
 1302          result_message = (
 1303              String()
 1304          )
 1305  
 1306  
 1307          result_message.data = (
 1308              json.dumps(
 1309                  payload,
 1310                  separators=(
 1311                      ",",
 1312                      ":",
 1313                  ),
 1314                  ensure_ascii=False,
 1315              )
 1316          )
 1317  
 1318  
 1319          self._result_publisher.publish(
 1320              result_message
 1321          )
 1322  
 1323  
 1324          if image_published:
 1325  
 1326              self.get_logger().info(
 1327                  "Fused image published: "
 1328                  f"sequence={self._frame_sequence}, "
 1329                  f"objects={len(objects)}, "
 1330                  f"jpeg_bytes={jpeg_bytes}, "
 1331                  "period_sec="
 1332                  f"{self._fused_image_period_sec:.3f}"
 1333              )
 1334  
 1335  
 1336  def main(
 1337      args=None,
 1338  ):
 1339  
 1340      rclpy.init(
 1341          args=args
 1342      )
 1343  
 1344  
 1345      node = (
 1346          PerceptionFusionNode()
 1347      )
 1348  
 1349  
 1350      try:
 1351  
 1352          rclpy.spin(
 1353              node
 1354          )
 1355  
 1356      except KeyboardInterrupt:
 1357  
 1358          pass
 1359  
 1360      finally:
 1361  
 1362          node.destroy_node()
 1363  
 1364          rclpy.shutdown()
 1365  
 1366  
 1367  if __name__ == "__main__":
 1368  
 1369      main()
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #!/usr/bin/env python3 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | """ | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 4 | Unified humanoid perception fusion node. | Statement / continuation | Contributes Unified humanoid perception fusion node. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | Runs on the perception/Jetson side. | Statement / continuation | Contributes Runs on the perception/Jetson side. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | Current inputs: | Statement / continuation | Contributes Current inputs: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | /perception/debug_image | Statement / continuation | Contributes /perception/debug_image to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | sensor_msgs/msg/Image | Statement / continuation | Contributes sensor_msgs/msg/Image to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | /perception/objects | Statement / continuation | Contributes /perception/objects to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | std_msgs/msg/String | Statement / continuation | Contributes std_msgs/msg/String to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | Optional future semantic inputs: | Statement / continuation | Contributes Optional future semantic inputs: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | /perception/face_recognition/result | Statement / continuation | Contributes /perception/face_recognition/result to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | /perception/facial_expression/result | Statement / continuation | Contributes /perception/facial_expression/result to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | /perception/action/result | Statement / continuation | Contributes /perception/action/result to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | /perception/ocr/result | Statement / continuation | Contributes /perception/ocr/result to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | /perception/apriltag/result | Statement / continuation | Contributes /perception/apriltag/result to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | /perception/segmentation/result_json | Statement / continuation | Contributes /perception/segmentation/result_json to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | Unified Dashboard-facing outputs: | Statement / continuation | Contributes Unified Dashboard-facing outputs: to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | /perception/fused/image/compressed | Statement / continuation | Contributes /perception/fused/image/compressed to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | sensor_msgs/msg/CompressedImage | Statement / continuation | Contributes sensor_msgs/msg/CompressedImage to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | /perception/fused/result | Statement / continuation | Contributes /perception/fused/result to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | std_msgs/msg/String | Statement / continuation | Contributes std_msgs/msg/String to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 30 | The Dashboard receives ONE final visual stream. | Statement / continuation | Contributes The Dashboard receives ONE final visual stream. to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | """ | Statement / continuation | Contributes """ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 33 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | import json | Python import | import json | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 36 | import threading | Python import | import threading | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 37 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 38 | from typing import Any | Python import | from typing import Any | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | import cv2 | Python import | import cv2 | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 41 | import numpy as np | Python import | import numpy as np | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 42 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 43 | import rclpy | Python import | import rclpy | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | from cv_bridge import CvBridge | Python import | from cv_bridge import CvBridge | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | from rclpy.node import Node | Python import | from rclpy.node import Node | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 48 | from rclpy.qos import QoSProfile | Python import | from rclpy.qos import QoSProfile | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | from sensor_msgs.msg import ( | Python import | from sensor_msgs.msg import CompressedImage, Image | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 51 | CompressedImage, | Statement / continuation | Contributes CompressedImage, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | Image, | Statement / continuation | Contributes Image, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | from std_msgs.msg import String | Python import | from std_msgs.msg import String | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 56 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | class PerceptionFusionNode(Node): | Class definition | Binds PerceptionFusionNode with bases Node. | Class body is evaluated when the definition is reached. | PerceptionFusionNode |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | def __init__(self): | Function definition | Binds __init__ with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | super().__init__( | Function or method call | Applies super().__init__ to 'perception_fusion_node'. | Runs when PerceptionFusionNode.__init__ reaches the expression. | super().__init__ |
| 63 | "perception_fusion_node" | Statement / continuation | Contributes "perception_fusion_node" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 64 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | # ---------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 68 | # Parameters | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 69 | # ---------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | self.declare_parameter( | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'image_input_topic', '/perception/debug_image'. Runs in PerceptionFusionNode.__init__. | self.declare_parameter |
| 72 | "image_input_topic", | Statement / continuation | Contributes "image_input_topic", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 73 | "/perception/debug_image", | Statement / continuation | Contributes "/perception/debug_image", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 74 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 | self.declare_parameter( | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'object_input_topic', '/perception/objects'. Runs in PerceptionFusionNode.__init__. | self.declare_parameter |
| 77 | "object_input_topic", | Statement / continuation | Contributes "object_input_topic", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 78 | "/perception/objects", | Statement / continuation | Contributes "/perception/objects", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 79 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 80 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 81 | self.declare_parameter( | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'fused_image_topic', '/perception/fused/image/compressed'. Runs in PerceptionFusionNode.__init__. | self.declare_parameter |
| 82 | "fused_image_topic", | Statement / continuation | Contributes "fused_image_topic", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 83 | "/perception/fused/image/compressed", | Statement / continuation | Contributes "/perception/fused/image/compressed", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 84 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 | self.declare_parameter( | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'fused_result_topic', '/perception/fused/result'. Runs in PerceptionFusionNode.__init__. | self.declare_parameter |
| 87 | "fused_result_topic", | Statement / continuation | Contributes "fused_result_topic", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 88 | "/perception/fused/result", | Statement / continuation | Contributes "/perception/fused/result", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 89 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 90 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 91 | self.declare_parameter( | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'jpeg_quality', 80. Runs in PerceptionFusionNode.__init__. | self.declare_parameter |
| 92 | "jpeg_quality", | Statement / continuation | Contributes "jpeg_quality", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 93 | 80, | Statement / continuation | Contributes 80, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 94 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 95 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 96 | self.declare_parameter( | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'fused_image_period_sec', 5.0. Runs in PerceptionFusionNode.__init__. | self.declare_parameter |
| 97 | "fused_image_period_sec", | Statement / continuation | Contributes "fused_image_period_sec", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 98 | 5.0, | Statement / continuation | Contributes 5.0, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 99 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 100 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 101 | self.declare_parameter( | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'active_functions', ['object_detection']. Runs in PerceptionFusionNode.__init__. | self.declare_parameter |
| 102 | "active_functions", | Statement / continuation | Contributes "active_functions", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 103 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 104 | "object_detection", | Statement / continuation | Contributes "object_detection", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 105 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 106 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 109 | self._image_input_topic = str( | Assignment / annotation | Updates self._image_input_topic from str(self.get_parameter('image_input_topic').value). | Evaluated in PerceptionFusionNode.__init__; state changes may affect later calls. | self._image_input_topic |
| 110 | self.get_parameter( | ROS parameter lookup | Reads the current configured value. | 'image_input_topic'. Runs in PerceptionFusionNode.__init__. | self.get_parameter |
| 111 | "image_input_topic" | Statement / continuation | Contributes "image_input_topic" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 112 | ).value | Statement / continuation | Contributes ).value to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 113 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 114 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 115 | self._object_input_topic = str( | Assignment / annotation | Updates self._object_input_topic from str(self.get_parameter('object_input_topic').value). | Evaluated in PerceptionFusionNode.__init__; state changes may affect later calls. | self._object_input_topic |
| 116 | self.get_parameter( | ROS parameter lookup | Reads the current configured value. | 'object_input_topic'. Runs in PerceptionFusionNode.__init__. | self.get_parameter |
| 117 | "object_input_topic" | Statement / continuation | Contributes "object_input_topic" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 118 | ).value | Statement / continuation | Contributes ).value to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 119 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 120 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 121 | self._fused_image_topic = str( | Assignment / annotation | Updates self._fused_image_topic from str(self.get_parameter('fused_image_topic').value). | Evaluated in PerceptionFusionNode.__init__; state changes may affect later calls. | self._fused_image_topic |
| 122 | self.get_parameter( | ROS parameter lookup | Reads the current configured value. | 'fused_image_topic'. Runs in PerceptionFusionNode.__init__. | self.get_parameter |
| 123 | "fused_image_topic" | Statement / continuation | Contributes "fused_image_topic" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 124 | ).value | Statement / continuation | Contributes ).value to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 125 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 126 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 127 | self._fused_result_topic = str( | Assignment / annotation | Updates self._fused_result_topic from str(self.get_parameter('fused_result_topic').value). | Evaluated in PerceptionFusionNode.__init__; state changes may affect later calls. | self._fused_result_topic |
| 128 | self.get_parameter( | ROS parameter lookup | Reads the current configured value. | 'fused_result_topic'. Runs in PerceptionFusionNode.__init__. | self.get_parameter |
| 129 | "fused_result_topic" | Statement / continuation | Contributes "fused_result_topic" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 130 | ).value | Statement / continuation | Contributes ).value to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 131 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 132 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 133 | self._jpeg_quality = int( | Assignment / annotation | Updates self._jpeg_quality from int(self.get_parameter('jpeg_quality').value). | Evaluated in PerceptionFusionNode.__init__; state changes may affect later calls. | self._jpeg_quality |
| 134 | self.get_parameter( | ROS parameter lookup | Reads the current configured value. | 'jpeg_quality'. Runs in PerceptionFusionNode.__init__. | self.get_parameter |
| 135 | "jpeg_quality" | Statement / continuation | Contributes "jpeg_quality" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 136 | ).value | Statement / continuation | Contributes ).value to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 137 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 138 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 139 | self._fused_image_period_sec = max( | Assignment / annotation | Updates self._fused_image_period_sec from max(0.1, float(self.get_parameter('fused_image_period_sec').value)). | Evaluated in PerceptionFusionNode.__init__; state changes may affect later calls. | self._fused_image_period_sec |
| 140 | 0.1, | Statement / continuation | Contributes 0.1, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 141 | float( | Function or method call | Applies float to self.get_parameter('fused_image_period_sec').value. | Runs when PerceptionFusionNode.__init__ reaches the expression. | float |
| 142 | self.get_parameter( | ROS parameter lookup | Reads the current configured value. | 'fused_image_period_sec'. Runs in PerceptionFusionNode.__init__. | self.get_parameter |
| 143 | "fused_image_period_sec" | Statement / continuation | Contributes "fused_image_period_sec" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 144 | ).value | Statement / continuation | Contributes ).value to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 145 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 146 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 147 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 148 | self._last_fused_image_publish_monotonic = ( | Assignment / annotation | Updates self._last_fused_image_publish_monotonic from 0.0. | Evaluated in PerceptionFusionNode.__init__; state changes may affect later calls. | self._last_fused_image_publish_monotonic |
| 149 | 0.0 | Statement / continuation | Contributes 0.0 to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 150 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 151 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 152 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 153 | # ---------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 154 | # Runtime | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 155 | # ---------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 156 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 157 | self._lock = threading.RLock() | Assignment / annotation | Updates self._lock from threading.RLock(). | Evaluated in PerceptionFusionNode.__init__; state changes may affect later calls. | self._lock |
| 158 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 159 | self._bridge = CvBridge() | Assignment / annotation | Updates self._bridge from CvBridge(). | Evaluated in PerceptionFusionNode.__init__; state changes may affect later calls. | self._bridge |
| 160 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 161 | self._latest_objects = [] | Assignment / annotation | Updates self._latest_objects from []. | Evaluated in PerceptionFusionNode.__init__; state changes may affect later calls. | self._latest_objects |
| 162 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 163 | self._latest_object_payload = {} | Assignment / annotation | Updates self._latest_object_payload from {}. | Evaluated in PerceptionFusionNode.__init__; state changes may affect later calls. | self._latest_object_payload |
| 164 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 165 | self._semantic_results: dict[ | Assignment / annotation | Updates self._semantic_results from {'face_recognition': None, 'facial_expression': None, 'action_recognition': None, 'ocr': None, 'apriltag': None, 'segmentation': None}. | Evaluated in PerceptionFusionNode.__init__; state changes may affect later calls. | self._semantic_results |
| 166 | str, | Statement / continuation | Contributes str, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 167 | Any, | Statement / continuation | Contributes Any, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 168 | ] = { | Statement / continuation | Contributes ] = { to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 169 | "face_recognition": | Statement / continuation | Contributes "face_recognition": to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 170 | None, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 171 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 172 | "facial_expression": | Statement / continuation | Contributes "facial_expression": to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 173 | None, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 174 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 175 | "action_recognition": | Statement / continuation | Contributes "action_recognition": to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 176 | None, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 177 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 178 | "ocr": | Statement / continuation | Contributes "ocr": to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 179 | None, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 180 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 181 | "apriltag": | Statement / continuation | Contributes "apriltag": to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 182 | None, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 183 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 184 | "segmentation": | Statement / continuation | Contributes "segmentation": to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 185 | None, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 186 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 187 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 188 | self._frame_sequence = 0 | Assignment / annotation | Updates self._frame_sequence from 0. | Evaluated in PerceptionFusionNode.__init__; state changes may affect later calls. | self._frame_sequence |
| 189 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 190 | # | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 191 | # Latest segmentation mask is held locally and composed | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 192 | # into the single fused image. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 193 | # | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 194 | self._latest_segmentation_mask = None | Assignment / annotation | Updates self._latest_segmentation_mask from None. | Evaluated in PerceptionFusionNode.__init__; state changes may affect later calls. | self._latest_segmentation_mask |
| 195 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 196 | self._latest_segmentation_mask_timestamp = ( | Assignment / annotation | Updates self._latest_segmentation_mask_timestamp from 0.0. | Evaluated in PerceptionFusionNode.__init__; state changes may affect later calls. | self._latest_segmentation_mask_timestamp |
| 197 | 0.0 | Statement / continuation | Contributes 0.0 to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 198 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 199 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 200 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 201 | qos = QoSProfile( | Assignment / annotation | Updates qos from QoSProfile(depth=5). | Evaluated in PerceptionFusionNode.__init__; state changes may affect later calls. | qos |
| 202 | depth=5 | Statement / continuation | Contributes depth=5 to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 203 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 204 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 205 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 206 | # ---------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 207 | # Existing current inputs | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 208 | # ---------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 209 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 210 | self._image_subscription = ( | Assignment / annotation | Updates self._image_subscription from self.create_subscription(Image, self._image_input_topic, self._on_image, qos). | Evaluated in PerceptionFusionNode.__init__; state changes may affect later calls. | self._image_subscription |
| 211 | self.create_subscription( | Subscription registration | Registers a reader and hands compatible received messages to the configured callback. | Image, self._image_input_topic, self._on_image, qos. Runs in PerceptionFusionNode.__init__. | self.create_subscription |
| 212 | Image, | Statement / continuation | Contributes Image, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 213 | self._image_input_topic, | Statement / continuation | Contributes self._image_input_topic, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 214 | self._on_image, | Statement / continuation | Contributes self._on_image, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 215 | qos, | Statement / continuation | Contributes qos, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 216 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 217 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 218 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 219 | self._object_subscription = ( | Assignment / annotation | Updates self._object_subscription from self.create_subscription(String, self._object_input_topic, self._on_objects, qos). | Evaluated in PerceptionFusionNode.__init__; state changes may affect later calls. | self._object_subscription |
| 220 | self.create_subscription( | Subscription registration | Registers a reader and hands compatible received messages to the configured callback. | String, self._object_input_topic, self._on_objects, qos. Runs in PerceptionFusionNode.__init__. | self.create_subscription |
| 221 | String, | Statement / continuation | Contributes String, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 222 | self._object_input_topic, | Statement / continuation | Contributes self._object_input_topic, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 223 | self._on_objects, | Statement / continuation | Contributes self._on_objects, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 224 | qos, | Statement / continuation | Contributes qos, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 225 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 226 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 227 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 228 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 229 | self._segmentation_mask_subscription = ( | Assignment / annotation | Updates self._segmentation_mask_subscription from self.create_subscription(Image, '/perception/segmentation/mask_image', self._on_segmentation_mask, qos). | Evaluated in PerceptionFusionNode.__init__; state changes may affect later calls. | self._segmentation_mask_subscription |
| 230 | self.create_subscription( | Subscription registration | Registers a reader and hands compatible received messages to the configured callback. | Image, '/perception/segmentation/mask_image', self._on_segmentation_mask, qos. Runs in PerceptionFusionNode.__init__. | self.create_subscription |
| 231 | Image, | Statement / continuation | Contributes Image, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 232 | "/perception/segmentation/mask_image", | Statement / continuation | Contributes "/perception/segmentation/mask_image", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 233 | self._on_segmentation_mask, | Statement / continuation | Contributes self._on_segmentation_mask, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 234 | qos, | Statement / continuation | Contributes qos, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 235 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 236 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 237 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 238 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 239 | # ---------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 240 | # Future lightweight semantic inputs | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 241 | # ---------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 242 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 243 | self._create_json_subscription( | Function or method call | Applies self._create_json_subscription to '/perception/face_recognition/result', 'face_recognition', qos. | Runs when PerceptionFusionNode.__init__ reaches the expression. | self._create_json_subscription |
| 244 | "/perception/face_recognition/result", | Statement / continuation | Contributes "/perception/face_recognition/result", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 245 | "face_recognition", | Statement / continuation | Contributes "face_recognition", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 246 | qos, | Statement / continuation | Contributes qos, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 247 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 248 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 249 | self._create_json_subscription( | Function or method call | Applies self._create_json_subscription to '/perception/facial_expression/result', 'facial_expression', qos. | Runs when PerceptionFusionNode.__init__ reaches the expression. | self._create_json_subscription |
| 250 | "/perception/facial_expression/result", | Statement / continuation | Contributes "/perception/facial_expression/result", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 251 | "facial_expression", | Statement / continuation | Contributes "facial_expression", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 252 | qos, | Statement / continuation | Contributes qos, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 253 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 254 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 255 | self._create_json_subscription( | Function or method call | Applies self._create_json_subscription to '/perception/action/result', 'action_recognition', qos. | Runs when PerceptionFusionNode.__init__ reaches the expression. | self._create_json_subscription |
| 256 | "/perception/action/result", | Statement / continuation | Contributes "/perception/action/result", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 257 | "action_recognition", | Statement / continuation | Contributes "action_recognition", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 258 | qos, | Statement / continuation | Contributes qos, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 259 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 260 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 261 | self._create_json_subscription( | Function or method call | Applies self._create_json_subscription to '/perception/ocr/result', 'ocr', qos. | Runs when PerceptionFusionNode.__init__ reaches the expression. | self._create_json_subscription |
| 262 | "/perception/ocr/result", | Statement / continuation | Contributes "/perception/ocr/result", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 263 | "ocr", | Statement / continuation | Contributes "ocr", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 264 | qos, | Statement / continuation | Contributes qos, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 265 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 266 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 267 | self._create_json_subscription( | Function or method call | Applies self._create_json_subscription to '/perception/apriltag/result', 'apriltag', qos. | Runs when PerceptionFusionNode.__init__ reaches the expression. | self._create_json_subscription |
| 268 | "/perception/apriltag/result", | Statement / continuation | Contributes "/perception/apriltag/result", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 269 | "apriltag", | Statement / continuation | Contributes "apriltag", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 270 | qos, | Statement / continuation | Contributes qos, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 271 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 272 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 273 | self._create_json_subscription( | Function or method call | Applies self._create_json_subscription to '/perception/segmentation/result_json', 'segmentation', qos. | Runs when PerceptionFusionNode.__init__ reaches the expression. | self._create_json_subscription |
| 274 | "/perception/segmentation/result_json", | Statement / continuation | Contributes "/perception/segmentation/result_json", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 275 | "segmentation", | Statement / continuation | Contributes "segmentation", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 276 | qos, | Statement / continuation | Contributes qos, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 277 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 278 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 279 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 280 | # ---------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 281 | # Unified outputs | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 282 | # ---------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 283 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 284 | self._image_publisher = ( | Assignment / annotation | Updates self._image_publisher from self.create_publisher(CompressedImage, self._fused_image_topic, qos). | Evaluated in PerceptionFusionNode.__init__; state changes may affect later calls. | self._image_publisher |
| 285 | self.create_publisher( | Publisher registration | Registers a writer with the selected message type, topic and QoS. Messages are sent by a separate publish call. | CompressedImage, self._fused_image_topic, qos. Runs in PerceptionFusionNode.__init__. | self.create_publisher |
| 286 | CompressedImage, | Statement / continuation | Contributes CompressedImage, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 287 | self._fused_image_topic, | Statement / continuation | Contributes self._fused_image_topic, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 288 | qos, | Statement / continuation | Contributes qos, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 289 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 290 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 291 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 292 | self._result_publisher = ( | Assignment / annotation | Updates self._result_publisher from self.create_publisher(String, self._fused_result_topic, qos). | Evaluated in PerceptionFusionNode.__init__; state changes may affect later calls. | self._result_publisher |
| 293 | self.create_publisher( | Publisher registration | Registers a writer with the selected message type, topic and QoS. Messages are sent by a separate publish call. | String, self._fused_result_topic, qos. Runs in PerceptionFusionNode.__init__. | self.create_publisher |
| 294 | String, | Statement / continuation | Contributes String, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 295 | self._fused_result_topic, | Statement / continuation | Contributes self._fused_result_topic, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 296 | qos, | Statement / continuation | Contributes qos, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 297 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 298 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 299 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 300 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 301 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to 'Unified perception fusion node started'. | Runs when PerceptionFusionNode.__init__ reaches the expression. | self.get_logger().info |
| 302 | "Unified perception fusion node started" | Statement / continuation | Contributes "Unified perception fusion node started" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 303 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 304 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 305 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to 'image_input=' + self._image_input_topic. | Runs when PerceptionFusionNode.__init__ reaches the expression. | self.get_logger().info |
| 306 | "image_input=" | Statement / continuation | Contributes "image_input=" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 307 | + | Statement / continuation | Contributes + to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 308 | self._image_input_topic | Statement / continuation | Contributes self._image_input_topic to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 309 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 310 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 311 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to 'object_input=' + self._object_input_topic. | Runs when PerceptionFusionNode.__init__ reaches the expression. | self.get_logger().info |
| 312 | "object_input=" | Statement / continuation | Contributes "object_input=" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 313 | + | Statement / continuation | Contributes + to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 314 | self._object_input_topic | Statement / continuation | Contributes self._object_input_topic to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 315 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 316 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 317 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to 'fused_image=' + self._fused_image_topic. | Runs when PerceptionFusionNode.__init__ reaches the expression. | self.get_logger().info |
| 318 | "fused_image=" | Statement / continuation | Contributes "fused_image=" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 319 | + | Statement / continuation | Contributes + to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 320 | self._fused_image_topic | Statement / continuation | Contributes self._fused_image_topic to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 321 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 322 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 323 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to 'fused_result=' + self._fused_result_topic. | Runs when PerceptionFusionNode.__init__ reaches the expression. | self.get_logger().info |
| 324 | "fused_result=" | Statement / continuation | Contributes "fused_result=" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 325 | + | Statement / continuation | Contributes + to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 326 | self._fused_result_topic | Statement / continuation | Contributes self._fused_result_topic to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode.__init__; effects depend on adjacent lines. | Enclosing construct |
| 327 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 328 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 329 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 330 | # ======================================================== | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 331 | # Optional semantic result subscriber | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 332 | # ======================================================== | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 333 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 334 | def _create_json_subscription( | Function definition | Binds _create_json_subscription with arguments self, topic: str, key: str, qos: QoSProfile . | Defines the callable during module or class initialization; body runs on invocation. | _create_json_subscription |
| 335 | self, | Statement / continuation | Contributes self, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._create_json_subscription; effects depend on adjacent lines. | Enclosing construct |
| 336 | topic: str, | Statement / continuation | Contributes topic: str, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._create_json_subscription; effects depend on adjacent lines. | Enclosing construct |
| 337 | key: str, | Statement / continuation | Contributes key: str, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._create_json_subscription; effects depend on adjacent lines. | Enclosing construct |
| 338 | qos: QoSProfile, | Statement / continuation | Contributes qos: QoSProfile, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._create_json_subscription; effects depend on adjacent lines. | Enclosing construct |
| 339 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._create_json_subscription; effects depend on adjacent lines. | Enclosing construct |
| 340 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 341 | def callback( | Function definition | Binds callback with arguments message: String . | Defines the callable during module or class initialization; body runs on invocation. | callback |
| 342 | message: String, | Statement / continuation | Contributes message: String, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._create_json_subscription.callback; effects depend on adjacent lines. | Enclosing construct |
| 343 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._create_json_subscription.callback; effects depend on adjacent lines. | Enclosing construct |
| 344 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 345 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._create_json_subscription.callback; effects depend on adjacent lines. | Enclosing construct |
| 346 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 347 | payload = json.loads( | Assignment / annotation | Updates payload from json.loads(message.data). | Evaluated in PerceptionFusionNode._create_json_subscription.callback; state changes may affect later calls. | payload |
| 348 | message.data | Statement / continuation | Contributes message.data to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._create_json_subscription.callback; effects depend on adjacent lines. | Enclosing construct |
| 349 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 350 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 351 | except Exception: | Statement / continuation | Contributes except Exception: to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._create_json_subscription.callback; effects depend on adjacent lines. | Enclosing construct |
| 352 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 353 | payload = { | Assignment / annotation | Updates payload from {'raw': message.data}. | Evaluated in PerceptionFusionNode._create_json_subscription.callback; state changes may affect later calls. | payload |
| 354 | "raw": | Statement / continuation | Contributes "raw": to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._create_json_subscription.callback; effects depend on adjacent lines. | Enclosing construct |
| 355 | message.data, | Statement / continuation | Contributes message.data, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._create_json_subscription.callback; effects depend on adjacent lines. | Enclosing construct |
| 356 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 357 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 358 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 359 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 360 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 361 | self._semantic_results[ | Assignment / annotation | Updates self._semantic_results[key] from payload. | Evaluated in PerceptionFusionNode._create_json_subscription.callback; state changes may affect later calls. | self._semantic_results[key] |
| 362 | key | Statement / continuation | Contributes key to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._create_json_subscription.callback; effects depend on adjacent lines. | Enclosing construct |
| 363 | ] = payload | Statement / continuation | Contributes ] = payload to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._create_json_subscription.callback; effects depend on adjacent lines. | Enclosing construct |
| 364 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 365 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 366 | self.create_subscription( | Subscription registration | Registers a reader and hands compatible received messages to the configured callback. | String, topic, callback, qos. Runs in PerceptionFusionNode._create_json_subscription. | self.create_subscription |
| 367 | String, | Statement / continuation | Contributes String, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._create_json_subscription; effects depend on adjacent lines. | Enclosing construct |
| 368 | topic, | Statement / continuation | Contributes topic, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._create_json_subscription; effects depend on adjacent lines. | Enclosing construct |
| 369 | callback, | Statement / continuation | Contributes callback, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._create_json_subscription; effects depend on adjacent lines. | Enclosing construct |
| 370 | qos, | Statement / continuation | Contributes qos, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._create_json_subscription; effects depend on adjacent lines. | Enclosing construct |
| 371 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 372 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 373 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 374 | # ======================================================== | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 375 | # Segmentation mask | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 376 | # ======================================================== | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 377 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 378 | def _on_segmentation_mask( | Function definition | Binds _on_segmentation_mask with arguments self, message: Image . | Defines the callable during module or class initialization; body runs on invocation. | _on_segmentation_mask |
| 379 | self, | Statement / continuation | Contributes self, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_segmentation_mask; effects depend on adjacent lines. | Enclosing construct |
| 380 | message: Image, | Statement / continuation | Contributes message: Image, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_segmentation_mask; effects depend on adjacent lines. | Enclosing construct |
| 381 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_segmentation_mask; effects depend on adjacent lines. | Enclosing construct |
| 382 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 383 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_segmentation_mask; effects depend on adjacent lines. | Enclosing construct |
| 384 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 385 | mask = ( | Assignment / annotation | Updates mask from self._bridge.imgmsg_to_cv2(message, desired_encoding='mono8'). | Evaluated in PerceptionFusionNode._on_segmentation_mask; state changes may affect later calls. | mask |
| 386 | self._bridge | Function or method call | Applies self._bridge.imgmsg_to_cv2 to message. | Runs when PerceptionFusionNode._on_segmentation_mask reaches the expression. | self._bridge.imgmsg_to_cv2 |
| 387 | .imgmsg_to_cv2( | Statement / continuation | Contributes .imgmsg_to_cv2( to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_segmentation_mask; effects depend on adjacent lines. | Enclosing construct |
| 388 | message, | Statement / continuation | Contributes message, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_segmentation_mask; effects depend on adjacent lines. | Enclosing construct |
| 389 | desired_encoding="mono8", | Statement / continuation | Contributes desired_encoding="mono8", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_segmentation_mask; effects depend on adjacent lines. | Enclosing construct |
| 390 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 391 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 392 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 393 | except Exception as exc: | Statement / continuation | Contributes except Exception as exc: to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_segmentation_mask; effects depend on adjacent lines. | Enclosing construct |
| 394 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 395 | self.get_logger().warning( | Function or method call | Applies self.get_logger().warning to 'Segmentation mask conversion failed: ' + str(exc). | Runs when PerceptionFusionNode._on_segmentation_mask reaches the expression. | self.get_logger().warning |
| 396 | "Segmentation mask conversion failed: " | Statement / continuation | Contributes "Segmentation mask conversion failed: " to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_segmentation_mask; effects depend on adjacent lines. | Enclosing construct |
| 397 | + | Statement / continuation | Contributes + to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_segmentation_mask; effects depend on adjacent lines. | Enclosing construct |
| 398 | str(exc) | Function or method call | Applies str to exc. | Runs when PerceptionFusionNode._on_segmentation_mask reaches the expression. | str |
| 399 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 400 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 401 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 402 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 403 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 404 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 405 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 406 | self._latest_segmentation_mask = ( | Assignment / annotation | Updates self._latest_segmentation_mask from mask.copy(). | Evaluated in PerceptionFusionNode._on_segmentation_mask; state changes may affect later calls. | self._latest_segmentation_mask |
| 407 | mask.copy() | Function or method call | Applies mask.copy to the configured arguments. | Runs when PerceptionFusionNode._on_segmentation_mask reaches the expression. | mask.copy |
| 408 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 409 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 410 | self._latest_segmentation_mask_timestamp = ( | Assignment / annotation | Updates self._latest_segmentation_mask_timestamp from time.monotonic(). | Evaluated in PerceptionFusionNode._on_segmentation_mask; state changes may affect later calls. | self._latest_segmentation_mask_timestamp |
| 411 | time.monotonic() | Function or method call | Applies time.monotonic to the configured arguments. | Runs when PerceptionFusionNode._on_segmentation_mask reaches the expression. | time.monotonic |
| 412 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 413 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 414 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 415 | # ======================================================== | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 416 | # Object Detection metadata | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 417 | # ======================================================== | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 418 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 419 | def _on_objects( | Function definition | Binds _on_objects with arguments self, message: String . | Defines the callable during module or class initialization; body runs on invocation. | _on_objects |
| 420 | self, | Statement / continuation | Contributes self, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_objects; effects depend on adjacent lines. | Enclosing construct |
| 421 | message: String, | Statement / continuation | Contributes message: String, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_objects; effects depend on adjacent lines. | Enclosing construct |
| 422 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_objects; effects depend on adjacent lines. | Enclosing construct |
| 423 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 424 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_objects; effects depend on adjacent lines. | Enclosing construct |
| 425 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 426 | payload = json.loads( | Assignment / annotation | Updates payload from json.loads(message.data). | Evaluated in PerceptionFusionNode._on_objects; state changes may affect later calls. | payload |
| 427 | message.data | Statement / continuation | Contributes message.data to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_objects; effects depend on adjacent lines. | Enclosing construct |
| 428 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 429 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 430 | except Exception as exc: | Statement / continuation | Contributes except Exception as exc: to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_objects; effects depend on adjacent lines. | Enclosing construct |
| 431 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 432 | self.get_logger().warning( | Function or method call | Applies self.get_logger().warning to 'Object Detection JSON rejected: ' + str(exc). | Runs when PerceptionFusionNode._on_objects reaches the expression. | self.get_logger().warning |
| 433 | "Object Detection JSON rejected: " | Statement / continuation | Contributes "Object Detection JSON rejected: " to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_objects; effects depend on adjacent lines. | Enclosing construct |
| 434 | + | Statement / continuation | Contributes + to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_objects; effects depend on adjacent lines. | Enclosing construct |
| 435 | str(exc) | Function or method call | Applies str to exc. | Runs when PerceptionFusionNode._on_objects reaches the expression. | str |
| 436 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 437 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 438 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 439 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 440 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 441 | detections = [] | Assignment / annotation | Updates detections from []. | Evaluated in PerceptionFusionNode._on_objects; state changes may affect later calls. | detections |
| 442 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 443 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 444 | if isinstance( | Conditional | Checks isinstance(payload, list). | Only the matching branch executes in PerceptionFusionNode._on_objects. | Branch body |
| 445 | payload, | Statement / continuation | Contributes payload, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_objects; effects depend on adjacent lines. | Enclosing construct |
| 446 | list, | Statement / continuation | Contributes list, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_objects; effects depend on adjacent lines. | Enclosing construct |
| 447 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_objects; effects depend on adjacent lines. | Enclosing construct |
| 448 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 449 | detections = payload | Assignment / annotation | Updates detections from payload. | Evaluated in PerceptionFusionNode._on_objects; state changes may affect later calls. | detections |
| 450 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 451 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 452 | elif isinstance( | Conditional | Checks isinstance(payload, dict). | Only the matching branch executes in PerceptionFusionNode._on_objects. | Branch body |
| 453 | payload, | Statement / continuation | Contributes payload, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_objects; effects depend on adjacent lines. | Enclosing construct |
| 454 | dict, | Statement / continuation | Contributes dict, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_objects; effects depend on adjacent lines. | Enclosing construct |
| 455 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_objects; effects depend on adjacent lines. | Enclosing construct |
| 456 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 457 | for key in ( | Iteration | Binds key for members of ('detections', 'objects', 'object_detections'). | Repeats the enclosed operations in PerceptionFusionNode._on_objects. | Loop body |
| 458 | "detections", | Statement / continuation | Contributes "detections", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_objects; effects depend on adjacent lines. | Enclosing construct |
| 459 | "objects", | Statement / continuation | Contributes "objects", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_objects; effects depend on adjacent lines. | Enclosing construct |
| 460 | "object_detections", | Statement / continuation | Contributes "object_detections", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_objects; effects depend on adjacent lines. | Enclosing construct |
| 461 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_objects; effects depend on adjacent lines. | Enclosing construct |
| 462 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 463 | candidate = payload.get( | Assignment / annotation | Updates candidate from payload.get(key). | Evaluated in PerceptionFusionNode._on_objects; state changes may affect later calls. | candidate |
| 464 | key | Statement / continuation | Contributes key to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_objects; effects depend on adjacent lines. | Enclosing construct |
| 465 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 466 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 467 | if isinstance( | Conditional | Checks isinstance(candidate, list). | Only the matching branch executes in PerceptionFusionNode._on_objects. | Branch body |
| 468 | candidate, | Statement / continuation | Contributes candidate, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_objects; effects depend on adjacent lines. | Enclosing construct |
| 469 | list, | Statement / continuation | Contributes list, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_objects; effects depend on adjacent lines. | Enclosing construct |
| 470 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_objects; effects depend on adjacent lines. | Enclosing construct |
| 471 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 472 | detections = candidate | Assignment / annotation | Updates detections from candidate. | Evaluated in PerceptionFusionNode._on_objects; state changes may affect later calls. | detections |
| 473 | break | Statement / continuation | Contributes break to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_objects; effects depend on adjacent lines. | Enclosing construct |
| 474 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 475 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 476 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 477 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 478 | self._latest_objects = list( | Assignment / annotation | Updates self._latest_objects from list(detections). | Evaluated in PerceptionFusionNode._on_objects; state changes may affect later calls. | self._latest_objects |
| 479 | detections | Statement / continuation | Contributes detections to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_objects; effects depend on adjacent lines. | Enclosing construct |
| 480 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 481 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 482 | self._latest_object_payload = ( | Assignment / annotation | Updates self._latest_object_payload from payload if isinstance(payload, dict) else {'objects': detections}. | Evaluated in PerceptionFusionNode._on_objects; state changes may affect later calls. | self._latest_object_payload |
| 483 | payload | Statement / continuation | Contributes payload to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_objects; effects depend on adjacent lines. | Enclosing construct |
| 484 | if isinstance( | Function or method call | Applies isinstance to payload, dict. | Runs when PerceptionFusionNode._on_objects reaches the expression. | isinstance |
| 485 | payload, | Statement / continuation | Contributes payload, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_objects; effects depend on adjacent lines. | Enclosing construct |
| 486 | dict, | Statement / continuation | Contributes dict, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_objects; effects depend on adjacent lines. | Enclosing construct |
| 487 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 488 | else { | Statement / continuation | Contributes else { to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_objects; effects depend on adjacent lines. | Enclosing construct |
| 489 | "objects": | Statement / continuation | Contributes "objects": to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_objects; effects depend on adjacent lines. | Enclosing construct |
| 490 | detections, | Statement / continuation | Contributes detections, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_objects; effects depend on adjacent lines. | Enclosing construct |
| 491 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 492 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 493 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 494 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 495 | # ======================================================== | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 496 | # Helpers | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 497 | # ======================================================== | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 498 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 499 | @staticmethod | Statement / continuation | Contributes @staticmethod to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode; effects depend on adjacent lines. | Enclosing construct |
| 500 | def _object_label( | Function definition | Binds _object_label with arguments item: dict . | Defines the callable during module or class initialization; body runs on invocation. | _object_label |
| 501 | item: dict, | Statement / continuation | Contributes item: dict, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._object_label; effects depend on adjacent lines. | Enclosing construct |
| 502 | ) -&gt; str: | Statement / continuation | Contributes ) -&gt; str: to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._object_label; effects depend on adjacent lines. | Enclosing construct |
| 503 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 504 | for key in ( | Iteration | Binds key for members of ('class_name', 'class', 'label', 'name'). | Repeats the enclosed operations in PerceptionFusionNode._object_label. | Loop body |
| 505 | "class_name", | Statement / continuation | Contributes "class_name", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._object_label; effects depend on adjacent lines. | Enclosing construct |
| 506 | "class", | Statement / continuation | Contributes "class", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._object_label; effects depend on adjacent lines. | Enclosing construct |
| 507 | "label", | Statement / continuation | Contributes "label", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._object_label; effects depend on adjacent lines. | Enclosing construct |
| 508 | "name", | Statement / continuation | Contributes "name", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._object_label; effects depend on adjacent lines. | Enclosing construct |
| 509 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._object_label; effects depend on adjacent lines. | Enclosing construct |
| 510 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 511 | value = item.get( | Assignment / annotation | Updates value from item.get(key). | Evaluated in PerceptionFusionNode._object_label; state changes may affect later calls. | value |
| 512 | key | Statement / continuation | Contributes key to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._object_label; effects depend on adjacent lines. | Enclosing construct |
| 513 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 514 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 515 | if value not in ( | Conditional | Checks value not in (None, ''). | Only the matching branch executes in PerceptionFusionNode._object_label. | Branch body |
| 516 | None, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 517 | "", | Statement / continuation | Contributes "", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._object_label; effects depend on adjacent lines. | Enclosing construct |
| 518 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._object_label; effects depend on adjacent lines. | Enclosing construct |
| 519 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 520 | return str( | Return | Exits with str(value).strip(). | Control and any result return to the caller. | Caller |
| 521 | value | Statement / continuation | Contributes value to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._object_label; effects depend on adjacent lines. | Enclosing construct |
| 522 | ).strip() | Statement / continuation | Contributes ).strip() to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._object_label; effects depend on adjacent lines. | Enclosing construct |
| 523 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 524 | return "object" | Return | Exits with 'object'. | Control and any result return to the caller. | Caller |
| 525 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 526 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 527 | def _active_functions( | Function definition | Binds _active_functions with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | _active_functions |
| 528 | self, | Statement / continuation | Contributes self, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._active_functions; effects depend on adjacent lines. | Enclosing construct |
| 529 | ) -&gt; list[str]: | Statement / continuation | Contributes ) -&gt; list[str]: to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._active_functions; effects depend on adjacent lines. | Enclosing construct |
| 530 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 531 | value = ( | Assignment / annotation | Updates value from self.get_parameter('active_functions').value. | Evaluated in PerceptionFusionNode._active_functions; state changes may affect later calls. | value |
| 532 | self.get_parameter( | ROS parameter lookup | Reads the current configured value. | 'active_functions'. Runs in PerceptionFusionNode._active_functions. | self.get_parameter |
| 533 | "active_functions" | Statement / continuation | Contributes "active_functions" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._active_functions; effects depend on adjacent lines. | Enclosing construct |
| 534 | ).value | Statement / continuation | Contributes ).value to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._active_functions; effects depend on adjacent lines. | Enclosing construct |
| 535 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 536 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 537 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 538 | if isinstance( | Conditional | Checks isinstance(value, (list, tuple)). | Only the matching branch executes in PerceptionFusionNode._active_functions. | Branch body |
| 539 | value, | Statement / continuation | Contributes value, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._active_functions; effects depend on adjacent lines. | Enclosing construct |
| 540 | ( | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 541 | list, | Statement / continuation | Contributes list, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._active_functions; effects depend on adjacent lines. | Enclosing construct |
| 542 | tuple, | Statement / continuation | Contributes tuple, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._active_functions; effects depend on adjacent lines. | Enclosing construct |
| 543 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 544 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._active_functions; effects depend on adjacent lines. | Enclosing construct |
| 545 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 546 | return [ | Return | Exits with [str(item) for item in value]. | Control and any result return to the caller. | Caller |
| 547 | str(item) | Function or method call | Applies str to item. | Runs when PerceptionFusionNode._active_functions reaches the expression. | str |
| 548 | for item in value | Statement / continuation | Contributes for item in value to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._active_functions; effects depend on adjacent lines. | Enclosing construct |
| 549 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 550 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 551 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 552 | return [ | Return | Exits with ['object_detection']. | Control and any result return to the caller. | Caller |
| 553 | "object_detection" | Statement / continuation | Contributes "object_detection" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._active_functions; effects depend on adjacent lines. | Enclosing construct |
| 554 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 555 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 556 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 557 | # ======================================================== | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 558 | # Overall natural-language result | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 559 | # ======================================================== | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 560 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 561 | def _build_overall_result( | Function definition | Binds _build_overall_result with arguments self, *, active_functions: list[str], objects: list, semantics: dict . | Defines the callable during module or class initialization; body runs on invocation. | _build_overall_result |
| 562 | self, | Statement / continuation | Contributes self, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 563 | *, | Statement / continuation | Contributes *, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 564 | active_functions: list[str], | Statement / continuation | Contributes active_functions: list[str], to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 565 | objects: list, | Statement / continuation | Contributes objects: list, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 566 | semantics: dict, | Statement / continuation | Contributes semantics: dict, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 567 | ) -&gt; str: | Statement / continuation | Contributes ) -&gt; str: to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 568 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 569 | sentences = [] | Assignment / annotation | Updates sentences from []. | Evaluated in PerceptionFusionNode._build_overall_result; state changes may affect later calls. | sentences |
| 570 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 571 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 572 | # ---------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 573 | # Object Detection | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 574 | # ---------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 575 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 576 | if ( | Conditional | Checks 'object_detection' in active_functions. | Only the matching branch executes in PerceptionFusionNode._build_overall_result. | Branch body |
| 577 | "object_detection" | Statement / continuation | Contributes "object_detection" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 578 | in active_functions | Statement / continuation | Contributes in active_functions to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 579 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 580 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 581 | labels = [] | Assignment / annotation | Updates labels from []. | Evaluated in PerceptionFusionNode._build_overall_result; state changes may affect later calls. | labels |
| 582 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 583 | for item in objects: | Iteration | Binds item for members of objects. | Repeats the enclosed operations in PerceptionFusionNode._build_overall_result. | Loop body |
| 584 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 585 | if not isinstance( | Conditional | Checks not isinstance(item, dict). | Only the matching branch executes in PerceptionFusionNode._build_overall_result. | Branch body |
| 586 | item, | Statement / continuation | Contributes item, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 587 | dict, | Statement / continuation | Contributes dict, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 588 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 589 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 590 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 591 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 592 | label = ( | Assignment / annotation | Updates label from self._object_label(item).lower(). | Evaluated in PerceptionFusionNode._build_overall_result; state changes may affect later calls. | label |
| 593 | self._object_label( | Function or method call | Applies self._object_label(item).lower to the configured arguments. | Runs when PerceptionFusionNode._build_overall_result reaches the expression. | self._object_label(item).lower |
| 594 | item | Statement / continuation | Contributes item to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 595 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 596 | .lower() | Statement / continuation | Contributes .lower() to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 597 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 598 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 599 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 600 | labels.append( | Function or method call | Applies labels.append to label. | Runs when PerceptionFusionNode._build_overall_result reaches the expression. | labels.append |
| 601 | label | Statement / continuation | Contributes label to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 602 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 603 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 604 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 605 | person_count = ( | Assignment / annotation | Updates person_count from labels.count('person'). | Evaluated in PerceptionFusionNode._build_overall_result; state changes may affect later calls. | person_count |
| 606 | labels.count( | Function or method call | Applies labels.count to 'person'. | Runs when PerceptionFusionNode._build_overall_result reaches the expression. | labels.count |
| 607 | "person" | Statement / continuation | Contributes "person" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 608 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 609 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 610 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 611 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 612 | if person_count == 1: | Conditional | Checks person_count == 1. | Only the matching branch executes in PerceptionFusionNode._build_overall_result. | Branch body |
| 613 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 614 | sentences.append( | Function or method call | Applies sentences.append to 'There is a person in front of the robot.'. | Runs when PerceptionFusionNode._build_overall_result reaches the expression. | sentences.append |
| 615 | "There is a person " | Statement / continuation | Contributes "There is a person " to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 616 | "in front of the robot." | Statement / continuation | Contributes "in front of the robot." to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 617 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 618 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 619 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 620 | elif person_count &gt; 1: | Conditional | Checks person_count &gt; 1. | Only the matching branch executes in PerceptionFusionNode._build_overall_result. | Branch body |
| 621 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 622 | sentences.append( | Function or method call | Applies sentences.append to f'There are {person_count} people in front of the robot.'. | Runs when PerceptionFusionNode._build_overall_result reaches the expression. | sentences.append |
| 623 | f"There are {person_count} people " | Statement / continuation | Contributes f"There are {person_count} people " to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 624 | "in front of the robot." | Statement / continuation | Contributes "in front of the robot." to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 625 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 626 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 627 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 628 | elif labels: | Conditional | Checks labels. | Only the matching branch executes in PerceptionFusionNode._build_overall_result. | Branch body |
| 629 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 630 | unique = [] | Assignment / annotation | Updates unique from []. | Evaluated in PerceptionFusionNode._build_overall_result; state changes may affect later calls. | unique |
| 631 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 632 | for label in labels: | Iteration | Binds label for members of labels. | Repeats the enclosed operations in PerceptionFusionNode._build_overall_result. | Loop body |
| 633 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 634 | if label not in unique: | Conditional | Checks label not in unique. | Only the matching branch executes in PerceptionFusionNode._build_overall_result. | Branch body |
| 635 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 636 | unique.append( | Function or method call | Applies unique.append to label. | Runs when PerceptionFusionNode._build_overall_result reaches the expression. | unique.append |
| 637 | label | Statement / continuation | Contributes label to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 638 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 639 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 640 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 641 | sentences.append( | Function or method call | Applies sentences.append to 'Detected objects: ' + ', '.join(unique[:5]) + '.'. | Runs when PerceptionFusionNode._build_overall_result reaches the expression. | sentences.append |
| 642 | "Detected objects: " | Statement / continuation | Contributes "Detected objects: " to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 643 | + | Statement / continuation | Contributes + to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 644 | ", ".join( | Function or method call | Applies ', '.join to unique[:5]. | Runs when PerceptionFusionNode._build_overall_result reaches the expression. | ', '.join |
| 645 | unique[:5] | Statement / continuation | Contributes unique[:5] to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 646 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 647 | + | Statement / continuation | Contributes + to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 648 | "." | Statement / continuation | Contributes "." to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 649 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 650 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 651 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 652 | # ---------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 653 | # Face Recognition | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 654 | # ---------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 655 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 656 | if ( | Conditional | Checks 'face_recognition' in active_functions. | Only the matching branch executes in PerceptionFusionNode._build_overall_result. | Branch body |
| 657 | "face_recognition" | Statement / continuation | Contributes "face_recognition" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 658 | in active_functions | Statement / continuation | Contributes in active_functions to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 659 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 660 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 661 | result = semantics.get( | Assignment / annotation | Updates result from semantics.get('face_recognition'). | Evaluated in PerceptionFusionNode._build_overall_result; state changes may affect later calls. | result |
| 662 | "face_recognition" | Statement / continuation | Contributes "face_recognition" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 663 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 664 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 665 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 666 | if isinstance( | Conditional | Checks isinstance(result, dict). | Only the matching branch executes in PerceptionFusionNode._build_overall_result. | Branch body |
| 667 | result, | Statement / continuation | Contributes result, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 668 | dict, | Statement / continuation | Contributes dict, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 669 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 670 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 671 | name = ( | Assignment / annotation | Updates name from result.get('name') or result.get('identity') or result.get('person'). | Evaluated in PerceptionFusionNode._build_overall_result; state changes may affect later calls. | name |
| 672 | result.get( | Function or method call | Applies result.get to 'name'. | Runs when PerceptionFusionNode._build_overall_result reaches the expression. | result.get |
| 673 | "name" | Statement / continuation | Contributes "name" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 674 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 675 | or | Statement / continuation | Contributes or to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 676 | result.get( | Function or method call | Applies result.get to 'identity'. | Runs when PerceptionFusionNode._build_overall_result reaches the expression. | result.get |
| 677 | "identity" | Statement / continuation | Contributes "identity" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 678 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 679 | or | Statement / continuation | Contributes or to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 680 | result.get( | Function or method call | Applies result.get to 'person'. | Runs when PerceptionFusionNode._build_overall_result reaches the expression. | result.get |
| 681 | "person" | Statement / continuation | Contributes "person" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 682 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 683 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 684 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 685 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 686 | if name: | Conditional | Checks name. | Only the matching branch executes in PerceptionFusionNode._build_overall_result. | Branch body |
| 687 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 688 | sentences.append( | Function or method call | Applies sentences.append to f'The detected person is recognized as {name}.'. | Runs when PerceptionFusionNode._build_overall_result reaches the expression. | sentences.append |
| 689 | "The detected person is " | Statement / continuation | Contributes "The detected person is " to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 690 | f"recognized as {name}." | Statement / continuation | Contributes f"recognized as {name}." to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 691 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 692 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 693 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 694 | # ---------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 695 | # Facial Expression | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 696 | # ---------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 697 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 698 | if ( | Conditional | Checks 'facial_expression' in active_functions. | Only the matching branch executes in PerceptionFusionNode._build_overall_result. | Branch body |
| 699 | "facial_expression" | Statement / continuation | Contributes "facial_expression" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 700 | in active_functions | Statement / continuation | Contributes in active_functions to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 701 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 702 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 703 | result = semantics.get( | Assignment / annotation | Updates result from semantics.get('facial_expression'). | Evaluated in PerceptionFusionNode._build_overall_result; state changes may affect later calls. | result |
| 704 | "facial_expression" | Statement / continuation | Contributes "facial_expression" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 705 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 706 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 707 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 708 | if isinstance( | Conditional | Checks isinstance(result, dict). | Only the matching branch executes in PerceptionFusionNode._build_overall_result. | Branch body |
| 709 | result, | Statement / continuation | Contributes result, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 710 | dict, | Statement / continuation | Contributes dict, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 711 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 712 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 713 | expression = ( | Assignment / annotation | Updates expression from result.get('expression') or result.get('label'). | Evaluated in PerceptionFusionNode._build_overall_result; state changes may affect later calls. | expression |
| 714 | result.get( | Function or method call | Applies result.get to 'expression'. | Runs when PerceptionFusionNode._build_overall_result reaches the expression. | result.get |
| 715 | "expression" | Statement / continuation | Contributes "expression" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 716 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 717 | or | Statement / continuation | Contributes or to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 718 | result.get( | Function or method call | Applies result.get to 'label'. | Runs when PerceptionFusionNode._build_overall_result reaches the expression. | result.get |
| 719 | "label" | Statement / continuation | Contributes "label" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 720 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 721 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 722 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 723 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 724 | if expression: | Conditional | Checks expression. | Only the matching branch executes in PerceptionFusionNode._build_overall_result. | Branch body |
| 725 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 726 | expression = ( | Assignment / annotation | Updates expression from str(expression).strip().lower(). | Evaluated in PerceptionFusionNode._build_overall_result; state changes may affect later calls. | expression |
| 727 | str( | Function or method call | Applies str(expression).strip().lower to the configured arguments. | Runs when PerceptionFusionNode._build_overall_result reaches the expression. | str(expression).strip().lower |
| 728 | expression | Statement / continuation | Contributes expression to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 729 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 730 | .strip() | Statement / continuation | Contributes .strip() to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 731 | .lower() | Statement / continuation | Contributes .lower() to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 732 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 733 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 734 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 735 | if expression in ( | Conditional | Checks expression in ('happy', 'smile', 'smiling'). | Only the matching branch executes in PerceptionFusionNode._build_overall_result. | Branch body |
| 736 | "happy", | Statement / continuation | Contributes "happy", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 737 | "smile", | Statement / continuation | Contributes "smile", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 738 | "smiling", | Statement / continuation | Contributes "smiling", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 739 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 740 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 741 | sentences.append( | Function or method call | Applies sentences.append to 'The person appears to be smiling.'. | Runs when PerceptionFusionNode._build_overall_result reaches the expression. | sentences.append |
| 742 | "The person appears " | Statement / continuation | Contributes "The person appears " to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 743 | "to be smiling." | Statement / continuation | Contributes "to be smiling." to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 744 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 745 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 746 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 747 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 748 | sentences.append( | Function or method call | Applies sentences.append to f'The detected facial expression appears {expression}.'. | Runs when PerceptionFusionNode._build_overall_result reaches the expression. | sentences.append |
| 749 | "The detected facial expression " | Statement / continuation | Contributes "The detected facial expression " to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 750 | f"appears {expression}." | Statement / continuation | Contributes f"appears {expression}." to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 751 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 752 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 753 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 754 | # ---------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 755 | # Action / Human-object interaction | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 756 | # ---------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 757 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 758 | if ( | Conditional | Checks 'action_recognition' in active_functions. | Only the matching branch executes in PerceptionFusionNode._build_overall_result. | Branch body |
| 759 | "action_recognition" | Statement / continuation | Contributes "action_recognition" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 760 | in active_functions | Statement / continuation | Contributes in active_functions to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 761 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 762 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 763 | result = semantics.get( | Assignment / annotation | Updates result from semantics.get('action_recognition'). | Evaluated in PerceptionFusionNode._build_overall_result; state changes may affect later calls. | result |
| 764 | "action_recognition" | Statement / continuation | Contributes "action_recognition" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 765 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 766 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 767 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 768 | if isinstance( | Conditional | Checks isinstance(result, dict). | Only the matching branch executes in PerceptionFusionNode._build_overall_result. | Branch body |
| 769 | result, | Statement / continuation | Contributes result, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 770 | dict, | Statement / continuation | Contributes dict, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 771 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 772 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 773 | action = ( | Assignment / annotation | Updates action from result.get('action') or result.get('label'). | Evaluated in PerceptionFusionNode._build_overall_result; state changes may affect later calls. | action |
| 774 | result.get( | Function or method call | Applies result.get to 'action'. | Runs when PerceptionFusionNode._build_overall_result reaches the expression. | result.get |
| 775 | "action" | Statement / continuation | Contributes "action" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 776 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 777 | or | Statement / continuation | Contributes or to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 778 | result.get( | Function or method call | Applies result.get to 'label'. | Runs when PerceptionFusionNode._build_overall_result reaches the expression. | result.get |
| 779 | "label" | Statement / continuation | Contributes "label" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 780 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 781 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 782 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 783 | target = ( | Assignment / annotation | Updates target from result.get('object') or result.get('target'). | Evaluated in PerceptionFusionNode._build_overall_result; state changes may affect later calls. | target |
| 784 | result.get( | Function or method call | Applies result.get to 'object'. | Runs when PerceptionFusionNode._build_overall_result reaches the expression. | result.get |
| 785 | "object" | Statement / continuation | Contributes "object" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 786 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 787 | or | Statement / continuation | Contributes or to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 788 | result.get( | Function or method call | Applies result.get to 'target'. | Runs when PerceptionFusionNode._build_overall_result reaches the expression. | result.get |
| 789 | "target" | Statement / continuation | Contributes "target" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 790 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 791 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 792 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 793 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 794 | if action and target: | Conditional | Checks action and target. | Only the matching branch executes in PerceptionFusionNode._build_overall_result. | Branch body |
| 795 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 796 | sentences.append( | Function or method call | Applies sentences.append to f'The person is {action} {target}.'. | Runs when PerceptionFusionNode._build_overall_result reaches the expression. | sentences.append |
| 797 | "The person is " | Statement / continuation | Contributes "The person is " to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 798 | f"{action} {target}." | Statement / continuation | Contributes f"{action} {target}." to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 799 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 800 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 801 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 802 | elif action: | Conditional | Checks action. | Only the matching branch executes in PerceptionFusionNode._build_overall_result. | Branch body |
| 803 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 804 | sentences.append( | Function or method call | Applies sentences.append to f'Detected action: {action}.'. | Runs when PerceptionFusionNode._build_overall_result reaches the expression. | sentences.append |
| 805 | "Detected action: " | Statement / continuation | Contributes "Detected action: " to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 806 | f"{action}." | Statement / continuation | Contributes f"{action}." to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 807 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 808 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 809 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 810 | # ---------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 811 | # OCR | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 812 | # ---------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 813 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 814 | if ( | Conditional | Checks 'ocr' in active_functions. | Only the matching branch executes in PerceptionFusionNode._build_overall_result. | Branch body |
| 815 | "ocr" | Statement / continuation | Contributes "ocr" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 816 | in active_functions | Statement / continuation | Contributes in active_functions to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 817 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 818 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 819 | result = semantics.get( | Assignment / annotation | Updates result from semantics.get('ocr'). | Evaluated in PerceptionFusionNode._build_overall_result; state changes may affect later calls. | result |
| 820 | "ocr" | Statement / continuation | Contributes "ocr" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 821 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 822 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 823 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 824 | if isinstance( | Conditional | Checks isinstance(result, dict). | Only the matching branch executes in PerceptionFusionNode._build_overall_result. | Branch body |
| 825 | result, | Statement / continuation | Contributes result, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 826 | dict, | Statement / continuation | Contributes dict, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 827 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 828 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 829 | text = ( | Assignment / annotation | Updates text from result.get('text') or result.get('result'). | Evaluated in PerceptionFusionNode._build_overall_result; state changes may affect later calls. | text |
| 830 | result.get( | Function or method call | Applies result.get to 'text'. | Runs when PerceptionFusionNode._build_overall_result reaches the expression. | result.get |
| 831 | "text" | Statement / continuation | Contributes "text" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 832 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 833 | or | Statement / continuation | Contributes or to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 834 | result.get( | Function or method call | Applies result.get to 'result'. | Runs when PerceptionFusionNode._build_overall_result reaches the expression. | result.get |
| 835 | "result" | Statement / continuation | Contributes "result" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 836 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 837 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 838 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 839 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 840 | if text: | Conditional | Checks text. | Only the matching branch executes in PerceptionFusionNode._build_overall_result. | Branch body |
| 841 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 842 | sentences.append( | Function or method call | Applies sentences.append to 'Detected text: "' + str(text) + '".'. | Runs when PerceptionFusionNode._build_overall_result reaches the expression. | sentences.append |
| 843 | 'Detected text: "' | Statement / continuation | Contributes 'Detected text: "' to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 844 | + | Statement / continuation | Contributes + to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 845 | str( | Function or method call | Applies str to text. | Runs when PerceptionFusionNode._build_overall_result reaches the expression. | str |
| 846 | text | Statement / continuation | Contributes text to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 847 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 848 | + | Statement / continuation | Contributes + to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 849 | '".' | Statement / continuation | Contributes '".' to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 850 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 851 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 852 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 853 | # ---------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 854 | # AprilTag | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 855 | # ---------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 856 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 857 | if ( | Conditional | Checks 'apriltag' in active_functions. | Only the matching branch executes in PerceptionFusionNode._build_overall_result. | Branch body |
| 858 | "apriltag" | Statement / continuation | Contributes "apriltag" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 859 | in active_functions | Statement / continuation | Contributes in active_functions to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 860 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 861 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 862 | result = semantics.get( | Assignment / annotation | Updates result from semantics.get('apriltag'). | Evaluated in PerceptionFusionNode._build_overall_result; state changes may affect later calls. | result |
| 863 | "apriltag" | Statement / continuation | Contributes "apriltag" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 864 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 865 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 866 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 867 | if isinstance( | Conditional | Checks isinstance(result, dict). | Only the matching branch executes in PerceptionFusionNode._build_overall_result. | Branch body |
| 868 | result, | Statement / continuation | Contributes result, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 869 | dict, | Statement / continuation | Contributes dict, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 870 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 871 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 872 | tag_id = ( | Assignment / annotation | Updates tag_id from result.get('id'). | Evaluated in PerceptionFusionNode._build_overall_result; state changes may affect later calls. | tag_id |
| 873 | result.get( | Function or method call | Applies result.get to 'id'. | Runs when PerceptionFusionNode._build_overall_result reaches the expression. | result.get |
| 874 | "id" | Statement / continuation | Contributes "id" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 875 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 876 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 877 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 878 | name = ( | Assignment / annotation | Updates name from result.get('name'). | Evaluated in PerceptionFusionNode._build_overall_result; state changes may affect later calls. | name |
| 879 | result.get( | Function or method call | Applies result.get to 'name'. | Runs when PerceptionFusionNode._build_overall_result reaches the expression. | result.get |
| 880 | "name" | Statement / continuation | Contributes "name" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 881 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 882 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 883 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 884 | description = ( | Assignment / annotation | Updates description from result.get('description'). | Evaluated in PerceptionFusionNode._build_overall_result; state changes may affect later calls. | description |
| 885 | result.get( | Function or method call | Applies result.get to 'description'. | Runs when PerceptionFusionNode._build_overall_result reaches the expression. | result.get |
| 886 | "description" | Statement / continuation | Contributes "description" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 887 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 888 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 889 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 890 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 891 | if ( | Conditional | Checks tag_id is not None and name. | Only the matching branch executes in PerceptionFusionNode._build_overall_result. | Branch body |
| 892 | tag_id is not None | Statement / continuation | Contributes tag_id is not None to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 893 | and | Statement / continuation | Contributes and to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 894 | name | Statement / continuation | Contributes name to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 895 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 896 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 897 | sentence = ( | Assignment / annotation | Updates sentence from f'AprilTag {tag_id} identifies {name}.'. | Evaluated in PerceptionFusionNode._build_overall_result; state changes may affect later calls. | sentence |
| 898 | f"AprilTag {tag_id} " | Statement / continuation | Contributes f"AprilTag {tag_id} " to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 899 | f"identifies {name}." | Statement / continuation | Contributes f"identifies {name}." to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 900 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 901 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 902 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 903 | if description: | Conditional | Checks description. | Only the matching branch executes in PerceptionFusionNode._build_overall_result. | Branch body |
| 904 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 905 | sentence += ( | Assignment / annotation | Updates sentence from ' ' + str(description). | Evaluated in PerceptionFusionNode._build_overall_result; state changes may affect later calls. | sentence |
| 906 | " " | Statement / continuation | Contributes " " to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 907 | + | Statement / continuation | Contributes + to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 908 | str( | Function or method call | Applies str to description. | Runs when PerceptionFusionNode._build_overall_result reaches the expression. | str |
| 909 | description | Statement / continuation | Contributes description to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 910 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 911 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 912 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 913 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 914 | sentences.append( | Function or method call | Applies sentences.append to sentence. | Runs when PerceptionFusionNode._build_overall_result reaches the expression. | sentences.append |
| 915 | sentence | Statement / continuation | Contributes sentence to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 916 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 917 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 918 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 919 | elif tag_id is not None: | Conditional | Checks tag_id is not None. | Only the matching branch executes in PerceptionFusionNode._build_overall_result. | Branch body |
| 920 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 921 | sentences.append( | Function or method call | Applies sentences.append to f'AprilTag {tag_id} was detected.'. | Runs when PerceptionFusionNode._build_overall_result reaches the expression. | sentences.append |
| 922 | f"AprilTag {tag_id} " | Statement / continuation | Contributes f"AprilTag {tag_id} " to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 923 | "was detected." | Statement / continuation | Contributes "was detected." to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 924 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 925 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 926 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 927 | if not sentences: | Conditional | Checks not sentences. | Only the matching branch executes in PerceptionFusionNode._build_overall_result. | Branch body |
| 928 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 929 | return ( | Return | Exits with 'No perception result is currently available.'. | Control and any result return to the caller. | Caller |
| 930 | "No perception result " | Statement / continuation | Contributes "No perception result " to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 931 | "is currently available." | Statement / continuation | Contributes "is currently available." to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 932 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 933 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 934 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 935 | return " ".join( | Return | Exits with ' '.join(sentences). | Control and any result return to the caller. | Caller |
| 936 | sentences | Statement / continuation | Contributes sentences to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._build_overall_result; effects depend on adjacent lines. | Enclosing construct |
| 937 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 938 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 939 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 940 | # ======================================================== | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 941 | # Image callback | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 942 | # | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 943 | # Every received processed frame produces: | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 944 | # | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 945 | #   1 compressed fused image | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 946 | #   1 semantic result | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 947 | # | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 948 | # ======================================================== | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 949 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 950 | def _on_image( | Function definition | Binds _on_image with arguments self, message: Image . | Defines the callable during module or class initialization; body runs on invocation. | _on_image |
| 951 | self, | Statement / continuation | Contributes self, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 952 | message: Image, | Statement / continuation | Contributes message: Image, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 953 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 954 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 955 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 956 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 957 | image = ( | Assignment / annotation | Updates image from self._bridge.imgmsg_to_cv2(message, desired_encoding='bgr8'). | Evaluated in PerceptionFusionNode._on_image; state changes may affect later calls. | image |
| 958 | self._bridge | Function or method call | Applies self._bridge.imgmsg_to_cv2 to message. | Runs when PerceptionFusionNode._on_image reaches the expression. | self._bridge.imgmsg_to_cv2 |
| 959 | .imgmsg_to_cv2( | Statement / continuation | Contributes .imgmsg_to_cv2( to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 960 | message, | Statement / continuation | Contributes message, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 961 | desired_encoding="bgr8", | Statement / continuation | Contributes desired_encoding="bgr8", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 962 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 963 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 964 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 965 | except Exception as exc: | Statement / continuation | Contributes except Exception as exc: to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 966 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 967 | self.get_logger().warning( | Function or method call | Applies self.get_logger().warning to 'Image conversion failed: ' + str(exc). | Runs when PerceptionFusionNode._on_image reaches the expression. | self.get_logger().warning |
| 968 | "Image conversion failed: " | Statement / continuation | Contributes "Image conversion failed: " to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 969 | + | Statement / continuation | Contributes + to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 970 | str(exc) | Function or method call | Applies str to exc. | Runs when PerceptionFusionNode._on_image reaches the expression. | str |
| 971 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 972 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 973 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 974 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 975 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 976 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 977 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 978 | objects = list( | Assignment / annotation | Updates objects from list(self._latest_objects). | Evaluated in PerceptionFusionNode._on_image; state changes may affect later calls. | objects |
| 979 | self._latest_objects | Statement / continuation | Contributes self._latest_objects to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 980 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 981 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 982 | semantics = dict( | Assignment / annotation | Updates semantics from dict(self._semantic_results). | Evaluated in PerceptionFusionNode._on_image; state changes may affect later calls. | semantics |
| 983 | self._semantic_results | Statement / continuation | Contributes self._semantic_results to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 984 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 985 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 986 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 987 | active_functions = ( | Assignment / annotation | Updates active_functions from self._active_functions(). | Evaluated in PerceptionFusionNode._on_image; state changes may affect later calls. | active_functions |
| 988 | self._active_functions() | Function or method call | Applies self._active_functions to the configured arguments. | Runs when PerceptionFusionNode._on_image reaches the expression. | self._active_functions |
| 989 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 990 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 991 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 992 | # ---------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 993 | # Add segmentation mask to the SAME fused image. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 994 | # | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 995 | # Do not create another Dashboard image stream. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 996 | # ---------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 997 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 998 | if ( | Conditional | Checks 'segmentation' in active_functions. | Only the matching branch executes in PerceptionFusionNode._on_image. | Branch body |
| 999 | "segmentation" | Statement / continuation | Contributes "segmentation" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1000 | in | Statement / continuation | Contributes in to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1001 | active_functions | Statement / continuation | Contributes active_functions to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1002 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1003 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1004 | with self._lock: | Context manager | Enters the configured resource context. | Exit hooks run when the block finishes or raises. | Resource cleanup |
| 1005 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1006 | segmentation_mask = ( | Assignment / annotation | Updates segmentation_mask from None if self._latest_segmentation_mask is None else self._latest_segmentation_mask.copy(). | Evaluated in PerceptionFusionNode._on_image; state changes may affect later calls. | segmentation_mask |
| 1007 | None | Statement / continuation | Contributes None to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1008 | if | Statement / continuation | Contributes if to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1009 | self._latest_segmentation_mask | Statement / continuation | Contributes self._latest_segmentation_mask to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1010 | is | Statement / continuation | Contributes is to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1011 | None | Statement / continuation | Contributes None to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1012 | else | Statement / continuation | Contributes else to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1013 | self._latest_segmentation_mask.copy() | Function or method call | Applies self._latest_segmentation_mask.copy to the configured arguments. | Runs when PerceptionFusionNode._on_image reaches the expression. | self._latest_segmentation_mask.copy |
| 1014 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1015 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1016 | segmentation_age = ( | Assignment / annotation | Updates segmentation_age from time.monotonic() - self._latest_segmentation_mask_timestamp. | Evaluated in PerceptionFusionNode._on_image; state changes may affect later calls. | segmentation_age |
| 1017 | time.monotonic() | Function or method call | Applies time.monotonic to the configured arguments. | Runs when PerceptionFusionNode._on_image reaches the expression. | time.monotonic |
| 1018 | - | Statement / continuation | Contributes - to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1019 | self._latest_segmentation_mask_timestamp | Statement / continuation | Contributes self._latest_segmentation_mask_timestamp to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1020 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1021 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1022 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1023 | # | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1024 | # Segmentation is intentionally lower-rate than the | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1025 | # camera.  Keep a recent mask for up to 2 seconds. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1026 | # | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1027 | if ( | Conditional | Checks segmentation_mask is not None and segmentation_age &lt;= 2.0. | Only the matching branch executes in PerceptionFusionNode._on_image. | Branch body |
| 1028 | segmentation_mask | Statement / continuation | Contributes segmentation_mask to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1029 | is not None | Statement / continuation | Contributes is not None to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1030 | and | Statement / continuation | Contributes and to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1031 | segmentation_age | Statement / continuation | Contributes segmentation_age to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1032 | &lt;= | Statement / continuation | Contributes &lt;= to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1033 | 2.0 | Statement / continuation | Contributes 2.0 to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1034 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1035 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1036 | if ( | Conditional | Checks segmentation_mask.shape[:2] != image.shape[:2]. | Only the matching branch executes in PerceptionFusionNode._on_image. | Branch body |
| 1037 | segmentation_mask.shape[:2] | Statement / continuation | Contributes segmentation_mask.shape[:2] to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1038 | != | Statement / continuation | Contributes != to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1039 | image.shape[:2] | Statement / continuation | Contributes image.shape[:2] to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1040 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1041 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1042 | segmentation_mask = ( | Assignment / annotation | Updates segmentation_mask from cv2.resize(segmentation_mask, (image.shape[1], image.shape[0]), interpolation=cv2.INTER_NEAREST). | Evaluated in PerceptionFusionNode._on_image; state changes may affect later calls. | segmentation_mask |
| 1043 | cv2.resize( | Function or method call | Applies cv2.resize to segmentation_mask, (image.shape[1], image.shape[0]). | Runs when PerceptionFusionNode._on_image reaches the expression. | cv2.resize |
| 1044 | segmentation_mask, | Statement / continuation | Contributes segmentation_mask, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1045 | ( | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1046 | image.shape[1], | Statement / continuation | Contributes image.shape[1], to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1047 | image.shape[0], | Statement / continuation | Contributes image.shape[0], to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1048 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1049 | interpolation= | Statement / continuation | Contributes interpolation= to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1050 | cv2.INTER_NEAREST, | Statement / continuation | Contributes cv2.INTER_NEAREST, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1051 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1052 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1053 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1054 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1055 | mask_active = ( | Assignment / annotation | Updates mask_active from segmentation_mask &gt; 0. | Evaluated in PerceptionFusionNode._on_image; state changes may affect later calls. | mask_active |
| 1056 | segmentation_mask | Statement / continuation | Contributes segmentation_mask to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1057 | &gt; | Statement / continuation | Contributes &gt; to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1058 | 0 | Statement / continuation | Contributes 0 to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1059 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1060 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1061 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1062 | # | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1063 | # Green-tinted translucent overlay. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1064 | # | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1065 | overlay = ( | Assignment / annotation | Updates overlay from image.copy(). | Evaluated in PerceptionFusionNode._on_image; state changes may affect later calls. | overlay |
| 1066 | image.copy() | Function or method call | Applies image.copy to the configured arguments. | Runs when PerceptionFusionNode._on_image reaches the expression. | image.copy |
| 1067 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1068 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1069 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1070 | overlay[ | Assignment / annotation | Updates overlay[mask_active] from (0, 255, 0). | Evaluated in PerceptionFusionNode._on_image; state changes may affect later calls. | overlay[mask_active] |
| 1071 | mask_active | Statement / continuation | Contributes mask_active to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1072 | ] = ( | Statement / continuation | Contributes ] = ( to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1073 | 0, | Statement / continuation | Contributes 0, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1074 | 255, | Statement / continuation | Contributes 255, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1075 | 0, | Statement / continuation | Contributes 0, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1076 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1077 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1078 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1079 | image = ( | Assignment / annotation | Updates image from cv2.addWeighted(image, 0.72, overlay, 0.28, 0.0). | Evaluated in PerceptionFusionNode._on_image; state changes may affect later calls. | image |
| 1080 | cv2.addWeighted( | Function or method call | Applies cv2.addWeighted to image, 0.72, overlay, 0.28, 0.0. | Runs when PerceptionFusionNode._on_image reaches the expression. | cv2.addWeighted |
| 1081 | image, | Statement / continuation | Contributes image, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1082 | 0.72, | Statement / continuation | Contributes 0.72, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1083 | overlay, | Statement / continuation | Contributes overlay, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1084 | 0.28, | Statement / continuation | Contributes 0.28, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1085 | 0.0, | Statement / continuation | Contributes 0.0, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1086 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1087 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1088 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1089 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1090 | overall_result = ( | Assignment / annotation | Updates overall_result from self._build_overall_result(active_functions=active_functions, objects=objects, semantics=semantics). | Evaluated in PerceptionFusionNode._on_image; state changes may affect later calls. | overall_result |
| 1091 | self._build_overall_result( | Function or method call | Applies self._build_overall_result to the configured arguments. | Runs when PerceptionFusionNode._on_image reaches the expression. | self._build_overall_result |
| 1092 | active_functions= | Statement / continuation | Contributes active_functions= to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1093 | active_functions, | Statement / continuation | Contributes active_functions, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1094 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1095 | objects= | Statement / continuation | Contributes objects= to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1096 | objects, | Statement / continuation | Contributes objects, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1097 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1098 | semantics= | Statement / continuation | Contributes semantics= to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1099 | semantics, | Statement / continuation | Contributes semantics, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1100 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1101 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1102 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1104 | # | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1105 | # Frame identity is independent of whether | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1106 | # a JPEG is published this cycle. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1107 | # | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1108 | frame_id = ( | Assignment / annotation | Updates frame_id from message.header.frame_id or 'perception_fused'. | Evaluated in PerceptionFusionNode._on_image; state changes may affect later calls. | frame_id |
| 1109 | message.header.frame_id | Statement / continuation | Contributes message.header.frame_id to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1110 | or | Statement / continuation | Contributes or to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1111 | "perception_fused" | Statement / continuation | Contributes "perception_fused" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1112 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1113 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1114 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1115 | now_monotonic = ( | Assignment / annotation | Updates now_monotonic from time.monotonic(). | Evaluated in PerceptionFusionNode._on_image; state changes may affect later calls. | now_monotonic |
| 1116 | time.monotonic() | Function or method call | Applies time.monotonic to the configured arguments. | Runs when PerceptionFusionNode._on_image reaches the expression. | time.monotonic |
| 1117 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1118 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1119 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1120 | publish_image_now = ( | Assignment / annotation | Updates publish_image_now from self._last_fused_image_publish_monotonic &lt;= 0.0 or now_monotonic - self._last_fused_image_publish_monotonic &gt;= self._fused_image_period_sec. | Evaluated in PerceptionFusionNode._on_image; state changes may affect later calls. | publish_image_now |
| 1121 | self._last_fused_image_publish_monotonic | Statement / continuation | Contributes self._last_fused_image_publish_monotonic to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1122 | &lt;= | Statement / continuation | Contributes &lt;= to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1123 | 0.0 | Statement / continuation | Contributes 0.0 to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1124 | or | Statement / continuation | Contributes or to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1125 | ( | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1126 | now_monotonic | Statement / continuation | Contributes now_monotonic to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1127 | - | Statement / continuation | Contributes - to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1128 | self._last_fused_image_publish_monotonic | Statement / continuation | Contributes self._last_fused_image_publish_monotonic to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1129 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1130 | &gt;= | Statement / continuation | Contributes &gt;= to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1131 | self._fused_image_period_sec | Statement / continuation | Contributes self._fused_image_period_sec to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1132 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1133 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1134 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1135 | jpeg_bytes = 0 | Assignment / annotation | Updates jpeg_bytes from 0. | Evaluated in PerceptionFusionNode._on_image; state changes may affect later calls. | jpeg_bytes |
| 1136 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1137 | image_published = False | Assignment / annotation | Updates image_published from False. | Evaluated in PerceptionFusionNode._on_image; state changes may affect later calls. | image_published |
| 1138 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1139 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1140 | # ---------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1141 | # Heavy visual stream: | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1142 | # | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1143 | # only once every fused_image_period_sec. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1144 | # ---------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1145 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1146 | if publish_image_now: | Conditional | Checks publish_image_now. | Only the matching branch executes in PerceptionFusionNode._on_image. | Branch body |
| 1147 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1148 | ok, jpeg = cv2.imencode( | Assignment / annotation | Updates (ok, jpeg) from cv2.imencode('.jpg', image, [int(cv2.IMWRITE_JPEG_QUALITY), int(self._jpeg_quality)]). | Evaluated in PerceptionFusionNode._on_image; state changes may affect later calls. | (ok, jpeg) |
| 1149 | ".jpg", | Statement / continuation | Contributes ".jpg", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1150 | image, | Statement / continuation | Contributes image, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1151 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1152 | int( | Function or method call | Applies int to cv2.IMWRITE_JPEG_QUALITY. | Runs when PerceptionFusionNode._on_image reaches the expression. | int |
| 1153 | cv2.IMWRITE_JPEG_QUALITY | Statement / continuation | Contributes cv2.IMWRITE_JPEG_QUALITY to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1154 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1155 | int( | Function or method call | Applies int to self._jpeg_quality. | Runs when PerceptionFusionNode._on_image reaches the expression. | int |
| 1156 | self._jpeg_quality | Statement / continuation | Contributes self._jpeg_quality to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1157 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1158 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1159 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1160 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1161 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1162 | if not ok: | Conditional | Checks not ok. | Only the matching branch executes in PerceptionFusionNode._on_image. | Branch body |
| 1163 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1164 | self.get_logger().warning( | Function or method call | Applies self.get_logger().warning to 'JPEG encoding failed'. | Runs when PerceptionFusionNode._on_image reaches the expression. | self.get_logger().warning |
| 1165 | "JPEG encoding failed" | Statement / continuation | Contributes "JPEG encoding failed" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1166 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1167 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1168 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1169 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1170 | fused_image = ( | Assignment / annotation | Updates fused_image from CompressedImage(). | Evaluated in PerceptionFusionNode._on_image; state changes may affect later calls. | fused_image |
| 1171 | CompressedImage() | Function or method call | Applies CompressedImage to the configured arguments. | Runs when PerceptionFusionNode._on_image reaches the expression. | CompressedImage |
| 1172 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1173 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1174 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1175 | fused_image.header = ( | Assignment / annotation | Updates fused_image.header from message.header. | Evaluated in PerceptionFusionNode._on_image; state changes may affect later calls. | fused_image.header |
| 1176 | message.header | Statement / continuation | Contributes message.header to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1177 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1178 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1179 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1180 | fused_image.header.frame_id = ( | Assignment / annotation | Updates fused_image.header.frame_id from frame_id. | Evaluated in PerceptionFusionNode._on_image; state changes may affect later calls. | fused_image.header.frame_id |
| 1181 | frame_id | Statement / continuation | Contributes frame_id to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1182 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1183 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1184 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1185 | fused_image.format = ( | Assignment / annotation | Updates fused_image.format from 'jpeg'. | Evaluated in PerceptionFusionNode._on_image; state changes may affect later calls. | fused_image.format |
| 1186 | "jpeg" | Statement / continuation | Contributes "jpeg" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1187 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1188 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1189 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1190 | fused_image.data = ( | Assignment / annotation | Updates fused_image.data from jpeg.tobytes(). | Evaluated in PerceptionFusionNode._on_image; state changes may affect later calls. | fused_image.data |
| 1191 | jpeg.tobytes() | Function or method call | Applies jpeg.tobytes to the configured arguments. | Runs when PerceptionFusionNode._on_image reaches the expression. | jpeg.tobytes |
| 1192 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1193 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1194 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1195 | self._image_publisher.publish( | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | fused_image. Runs in PerceptionFusionNode._on_image. | self._image_publisher.publish |
| 1196 | fused_image | Statement / continuation | Contributes fused_image to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1197 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1198 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1199 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1200 | jpeg_bytes = len( | Assignment / annotation | Updates jpeg_bytes from len(fused_image.data). | Evaluated in PerceptionFusionNode._on_image; state changes may affect later calls. | jpeg_bytes |
| 1201 | fused_image.data | Statement / continuation | Contributes fused_image.data to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1202 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1203 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1204 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1205 | image_published = True | Assignment / annotation | Updates image_published from True. | Evaluated in PerceptionFusionNode._on_image; state changes may affect later calls. | image_published |
| 1206 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1207 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1208 | self._last_fused_image_publish_monotonic = ( | Assignment / annotation | Updates self._last_fused_image_publish_monotonic from now_monotonic. | Evaluated in PerceptionFusionNode._on_image; state changes may affect later calls. | self._last_fused_image_publish_monotonic |
| 1209 | now_monotonic | Statement / continuation | Contributes now_monotonic to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1210 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1211 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1212 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1213 | # ---------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1214 | # Lightweight semantic stream: | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1215 | # | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1216 | # remains responsive on every processed frame. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1217 | # ---------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 1218 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1219 | self._frame_sequence += 1 | Assignment / annotation | Updates self._frame_sequence from 1. | Evaluated in PerceptionFusionNode._on_image; state changes may affect later calls. | self._frame_sequence |
| 1220 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1221 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1222 | payload = { | Assignment / annotation | Updates payload from {'schema_version': 'humanoid.perception.fused.v1', 'timestamp_unix': time.time(), 'frame_sequence': self._frame_sequence, 'frame_id': frame_id, 'active_functio…. | Evaluated in PerceptionFusionNode._on_image; state changes may affect later calls. | payload |
| 1223 | "schema_version": | Statement / continuation | Contributes "schema_version": to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1224 | "humanoid.perception.fused.v1", | Statement / continuation | Contributes "humanoid.perception.fused.v1", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1225 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1226 | "timestamp_unix": | Statement / continuation | Contributes "timestamp_unix": to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1227 | time.time(), | Function or method call | Applies time.time to the configured arguments. | Runs when PerceptionFusionNode._on_image reaches the expression. | time.time |
| 1228 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1229 | "frame_sequence": | Statement / continuation | Contributes "frame_sequence": to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1230 | self._frame_sequence, | Statement / continuation | Contributes self._frame_sequence, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1231 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1232 | "frame_id": | Statement / continuation | Contributes "frame_id": to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1233 | frame_id, | Statement / continuation | Contributes frame_id, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1234 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1235 | "active_functions": | Statement / continuation | Contributes "active_functions": to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1236 | active_functions, | Statement / continuation | Contributes active_functions, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1237 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1238 | "overall_result": | Statement / continuation | Contributes "overall_result": to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1239 | overall_result, | Statement / continuation | Contributes overall_result, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1240 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1241 | "object_count": | Statement / continuation | Contributes "object_count": to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1242 | len( | Function or method call | Applies len to objects. | Runs when PerceptionFusionNode._on_image reaches the expression. | len |
| 1243 | objects | Statement / continuation | Contributes objects to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1244 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1245 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1246 | "objects": | Statement / continuation | Contributes "objects": to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1247 | objects, | Statement / continuation | Contributes objects, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1248 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1249 | "detections": | Statement / continuation | Contributes "detections": to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1250 | objects, | Statement / continuation | Contributes objects, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1251 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1252 | "object_detections": | Statement / continuation | Contributes "object_detections": to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1253 | objects, | Statement / continuation | Contributes objects, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1254 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1255 | "face_recognition": | Statement / continuation | Contributes "face_recognition": to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1256 | semantics.get( | Function or method call | Applies semantics.get to 'face_recognition'. | Runs when PerceptionFusionNode._on_image reaches the expression. | semantics.get |
| 1257 | "face_recognition" | Statement / continuation | Contributes "face_recognition" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1258 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1259 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1260 | "facial_expression": | Statement / continuation | Contributes "facial_expression": to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1261 | semantics.get( | Function or method call | Applies semantics.get to 'facial_expression'. | Runs when PerceptionFusionNode._on_image reaches the expression. | semantics.get |
| 1262 | "facial_expression" | Statement / continuation | Contributes "facial_expression" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1263 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1264 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1265 | "action_recognition": | Statement / continuation | Contributes "action_recognition": to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1266 | semantics.get( | Function or method call | Applies semantics.get to 'action_recognition'. | Runs when PerceptionFusionNode._on_image reaches the expression. | semantics.get |
| 1267 | "action_recognition" | Statement / continuation | Contributes "action_recognition" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1268 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1269 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1270 | "ocr": | Statement / continuation | Contributes "ocr": to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1271 | semantics.get( | Function or method call | Applies semantics.get to 'ocr'. | Runs when PerceptionFusionNode._on_image reaches the expression. | semantics.get |
| 1272 | "ocr" | Statement / continuation | Contributes "ocr" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1273 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1274 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1275 | "apriltag": | Statement / continuation | Contributes "apriltag": to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1276 | semantics.get( | Function or method call | Applies semantics.get to 'apriltag'. | Runs when PerceptionFusionNode._on_image reaches the expression. | semantics.get |
| 1277 | "apriltag" | Statement / continuation | Contributes "apriltag" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1278 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1279 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1280 | "segmentation": | Statement / continuation | Contributes "segmentation": to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1281 | semantics.get( | Function or method call | Applies semantics.get to 'segmentation'. | Runs when PerceptionFusionNode._on_image reaches the expression. | semantics.get |
| 1282 | "segmentation" | Statement / continuation | Contributes "segmentation" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1283 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1284 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1285 | "image_topic": | Statement / continuation | Contributes "image_topic": to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1286 | self._fused_image_topic, | Statement / continuation | Contributes self._fused_image_topic, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1287 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1288 | "result_topic": | Statement / continuation | Contributes "result_topic": to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1289 | self._fused_result_topic, | Statement / continuation | Contributes self._fused_result_topic, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1290 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1291 | "single_visual_stream": | Statement / continuation | Contributes "single_visual_stream": to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1292 | True, | Statement / continuation | Contributes True, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1293 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1294 | "fused_image_period_sec": | Statement / continuation | Contributes "fused_image_period_sec": to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1295 | self._fused_image_period_sec, | Statement / continuation | Contributes self._fused_image_period_sec, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1296 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1297 | "image_published_this_cycle": | Statement / continuation | Contributes "image_published_this_cycle": to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1298 | image_published, | Statement / continuation | Contributes image_published, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1299 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1300 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1301 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1302 | result_message = ( | Assignment / annotation | Updates result_message from String(). | Evaluated in PerceptionFusionNode._on_image; state changes may affect later calls. | result_message |
| 1303 | String() | Function or method call | Applies String to the configured arguments. | Runs when PerceptionFusionNode._on_image reaches the expression. | String |
| 1304 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1305 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1306 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1307 | result_message.data = ( | Assignment / annotation | Updates result_message.data from json.dumps(payload, separators=(',', ':'), ensure_ascii=False). | Evaluated in PerceptionFusionNode._on_image; state changes may affect later calls. | result_message.data |
| 1308 | json.dumps( | Function or method call | Applies json.dumps to payload. | Runs when PerceptionFusionNode._on_image reaches the expression. | json.dumps |
| 1309 | payload, | Statement / continuation | Contributes payload, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1310 | separators=( | Statement / continuation | Contributes separators=( to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1311 | ",", | Statement / continuation | Contributes ",", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1312 | ":", | Statement / continuation | Contributes ":", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1313 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1314 | ensure_ascii=False, | Statement / continuation | Contributes ensure_ascii=False, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1315 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1316 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1317 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1318 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1319 | self._result_publisher.publish( | ROS publication | Submits the populated message through the named writer; compatible readers can receive it. | result_message. Runs in PerceptionFusionNode._on_image. | self._result_publisher.publish |
| 1320 | result_message | Statement / continuation | Contributes result_message to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1321 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1322 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1323 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1324 | if image_published: | Conditional | Checks image_published. | Only the matching branch executes in PerceptionFusionNode._on_image. | Branch body |
| 1325 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1326 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to f'Fused image published: sequence={self._frame_sequence}, objects={len(objects)}, jpeg_bytes={jpeg_bytes}, period_sec={self._fused_image_period_…. | Runs when PerceptionFusionNode._on_image reaches the expression. | self.get_logger().info |
| 1327 | "Fused image published: " | Statement / continuation | Contributes "Fused image published: " to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1328 | f"sequence={self._frame_sequence}, " | Statement / continuation | Contributes f"sequence={self._frame_sequence}, " to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1329 | f"objects={len(objects)}, " | Function or method call | Applies len to objects. | Runs when PerceptionFusionNode._on_image reaches the expression. | len |
| 1330 | f"jpeg_bytes={jpeg_bytes}, " | Statement / continuation | Contributes f"jpeg_bytes={jpeg_bytes}, " to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1331 | "period_sec=" | Statement / continuation | Contributes "period_sec=" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1332 | f"{self._fused_image_period_sec:.3f}" | Statement / continuation | Contributes f"{self._fused_image_period_sec:.3f}" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionFusionNode._on_image; effects depend on adjacent lines. | Enclosing construct |
| 1333 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1334 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1335 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1336 | def main( | Function definition | Binds main with arguments args=None . | Defines the callable during module or class initialization; body runs on invocation. | main |
| 1337 | args=None, | Statement / continuation | Contributes args=None, to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 1338 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 1339 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1340 | rclpy.init( | Function or method call | Applies rclpy.init to the configured arguments. | Runs when main reaches the expression. | rclpy.init |
| 1341 | args=args | Statement / continuation | Contributes args=args to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 1342 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1343 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1344 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1345 | node = ( | Assignment / annotation | Updates node from PerceptionFusionNode(). | Evaluated in main; state changes may affect later calls. | node |
| 1346 | PerceptionFusionNode() | Function or method call | Applies PerceptionFusionNode to the configured arguments. | Runs when main reaches the expression. | PerceptionFusionNode |
| 1347 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1348 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1349 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1350 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 1351 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1352 | rclpy.spin( | API call | Invokes rclpy.spin with the resolved arguments. | node. Runs in main. | rclpy.spin |
| 1353 | node | Statement / continuation | Contributes node to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 1354 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1355 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1356 | except KeyboardInterrupt: | Statement / continuation | Contributes except KeyboardInterrupt: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 1357 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1358 | pass | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1359 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1360 | finally: | Statement / continuation | Contributes finally: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 1361 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1362 | node.destroy_node() | Function or method call | Applies node.destroy_node to the configured arguments. | Runs when main reaches the expression. | node.destroy_node |
| 1363 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1364 | rclpy.shutdown() | Function or method call | Applies rclpy.shutdown to the configured arguments. | Runs when main reaches the expression. | rclpy.shutdown |
| 1365 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1366 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1367 | if __name__ == "__main__": | Conditional | Checks __name__ == '__main__'. | Only the matching branch executes in module / file scope. | Branch body |
| 1368 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 1369 | main() | Function or method call | Applies main to the configured arguments. | Runs when module / file scope reaches the expression. | main |

<a id="f-32f3592de019ba"></a>

#### 10.65 Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/perception_runtime_manager_node.py

- Package and format booster_t2_perception · python · mode depends on caller. 875 lines.
- Role perception runtime manager node — ROS 2 node, interface, configuration or launch support.
- Entry Python import / console entry point if registered.
- References [Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/paths.py](part_002.md#f-a4a34ea45a117d).
- Referenced by No incoming static filename match.
- Definitions PerceptionRuntimeManager L19, main L844, __init__ L39, node_running L113, wait_for_node L131, get_active_functions L177, set_active_functions L234, fusion_enable L281, fusion_disable L311, segmentation_command L345, owned_process_running L392, start_owned_segmentation L407, stop_owned_segmentation L518, start_segmentation L656, stop_segmentation L710, status_segmentation L767, shutdown_owned_children L827.

**Original source with line numbers**

```python
    1  #!/usr/bin/env python3
    2  
    3  from __future__ import annotations
    4  
    5  import ast
    6  import os
    7  import signal
    8  import subprocess
    9  import time
   10  from typing import Optional
   11  
   12  import rclpy
   13  from rclpy.node import Node
   14  from std_srvs.srv import Trigger
   15  
   16  from booster_t2_perception.paths import package_share, perception_log_dir
   17  
   18  
   19  class PerceptionRuntimeManager(Node):
   20  
   21      SEGMENTATION_NODE = "/yolo_segmentation_node"
   22  
   23      FUSION_NODE = "/perception_fusion_node"
   24  
   25      FUSION_PARAMETER = "active_functions"
   26  
   27      START_SERVICE = (
   28          "/perception/runtime/segmentation/start"
   29      )
   30  
   31      STOP_SERVICE = (
   32          "/perception/runtime/segmentation/stop"
   33      )
   34  
   35      STATUS_SERVICE = (
   36          "/perception/runtime/segmentation/status"
   37      )
   38  
   39      def __init__(self) -> None:
   40  
   41          super().__init__(
   42              "perception_runtime_manager"
   43          )
   44  
   45          self.log_dir = perception_log_dir()
   46          self.log_dir.mkdir(parents=True, exist_ok=True)
   47          self.segment_model = package_share() / "models/yolov8n-seg.pt"
   48  
   49          self.perception_nice = int(
   50              (
   51                  os.environ.get(
   52                      "PERCEPTION_NICE"
   53                  )
   54                  or
   55                  "10"
   56              )
   57          )
   58  
   59          self.segment_threads = int(
   60              (
   61                  os.environ.get(
   62                      "SEGMENT_TORCH_THREADS"
   63                  )
   64                  or
   65                  "4"
   66              )
   67          )
   68  
   69          self.segment_process: Optional[
   70              subprocess.Popen
   71          ] = None
   72  
   73          self.segment_log_handle = None
   74  
   75          self.start_service = (
   76              self.create_service(
   77                  Trigger,
   78                  self.START_SERVICE,
   79                  self.start_segmentation,
   80              )
   81          )
   82  
   83          self.stop_service = (
   84              self.create_service(
   85                  Trigger,
   86                  self.STOP_SERVICE,
   87                  self.stop_segmentation,
   88              )
   89          )
   90  
   91          self.status_service = (
   92              self.create_service(
   93                  Trigger,
   94                  self.STATUS_SERVICE,
   95                  self.status_segmentation,
   96              )
   97          )
   98  
   99          self.get_logger().info(
  100              "Perception Runtime Manager started"
  101          )
  102  
  103          self.get_logger().info(
  104              "Segmentation initial policy: "
  105              "STOPPED / dashboard controlled"
  106          )
  107  
  108  
  109      # --------------------------------------------------------
  110      # ROS graph helpers
  111      # --------------------------------------------------------
  112  
  113      def node_running(
  114          self,
  115          full_name: str,
  116      ) -> bool:
  117  
  118          wanted = full_name.lstrip("/")
  119  
  120          try:
  121  
  122              names = self.get_node_names()
  123  
  124          except Exception:
  125  
  126              return False
  127  
  128          return wanted in names
  129  
  130  
  131      def wait_for_node(
  132          self,
  133          full_name: str,
  134          expected: bool,
  135          timeout_sec: float,
  136      ) -> bool:
  137  
  138          deadline = (
  139              time.monotonic()
  140              +
  141              timeout_sec
  142          )
  143  
  144          while (
  145              rclpy.ok()
  146              and
  147              time.monotonic()
  148              <
  149              deadline
  150          ):
  151  
  152              state = self.node_running(
  153                  full_name
  154              )
  155  
  156              if state == expected:
  157  
  158                  return True
  159  
  160              time.sleep(
  161                  0.2
  162              )
  163  
  164          return (
  165              self.node_running(
  166                  full_name
  167              )
  168              ==
  169              expected
  170          )
  171  
  172  
  173      # --------------------------------------------------------
  174      # Fusion control
  175      # --------------------------------------------------------
  176  
  177      def get_active_functions(
  178          self,
  179      ) -> list[str]:
  180  
  181          result = subprocess.run(
  182              [
  183                  "ros2",
  184                  "param",
  185                  "get",
  186                  self.FUSION_NODE,
  187                  self.FUSION_PARAMETER,
  188              ],
  189              env=os.environ.copy(),
  190              text=True,
  191              capture_output=True,
  192              timeout=10.0,
  193          )
  194  
  195          if result.returncode != 0:
  196  
  197              raise RuntimeError(
  198                  "failed to read fusion "
  199                  f"active_functions: "
  200                  f"{result.stderr.strip()}"
  201              )
  202  
  203          output = (
  204              result.stdout.strip()
  205          )
  206  
  207          marker = "String values are:"
  208  
  209          if marker not in output:
  210  
  211              raise RuntimeError(
  212                  "unexpected active_functions "
  213                  f"response: {output}"
  214              )
  215  
  216          value = (
  217              output.split(
  218                  marker,
  219                  1,
  220              )[1]
  221              .strip()
  222          )
  223  
  224          parsed = ast.literal_eval(
  225              value
  226          )
  227  
  228          return [
  229              str(item)
  230              for item in parsed
  231          ]
  232  
  233  
  234      def set_active_functions(
  235          self,
  236          functions: list[str],
  237      ) -> None:
  238  
  239          clean = []
  240  
  241          for item in functions:
  242  
  243              if (
  244                  item
  245                  and
  246                  item not in clean
  247              ):
  248  
  249                  clean.append(
  250                      item
  251                  )
  252  
  253          value = repr(
  254              clean
  255          )
  256  
  257          result = subprocess.run(
  258              [
  259                  "ros2",
  260                  "param",
  261                  "set",
  262                  self.FUSION_NODE,
  263                  self.FUSION_PARAMETER,
  264                  value,
  265              ],
  266              env=os.environ.copy(),
  267              text=True,
  268              capture_output=True,
  269              timeout=10.0,
  270          )
  271  
  272          if result.returncode != 0:
  273  
  274              raise RuntimeError(
  275                  "failed to set fusion "
  276                  f"active_functions: "
  277                  f"{result.stderr.strip()}"
  278              )
  279  
  280  
  281      def fusion_enable(
  282          self,
  283          function_name: str,
  284      ) -> None:
  285  
  286          active = (
  287              self.get_active_functions()
  288          )
  289  
  290          if (
  291              "object_detection"
  292              not in active
  293          ):
  294  
  295              active.insert(
  296                  0,
  297                  "object_detection",
  298              )
  299  
  300          if function_name not in active:
  301  
  302              active.append(
  303                  function_name
  304              )
  305  
  306          self.set_active_functions(
  307              active
  308          )
  309  
  310  
  311      def fusion_disable(
  312          self,
  313          function_name: str,
  314      ) -> None:
  315  
  316          active = (
  317              self.get_active_functions()
  318          )
  319  
  320          active = [
  321              item
  322              for item in active
  323              if item != function_name
  324          ]
  325  
  326          if (
  327              "object_detection"
  328              not in active
  329          ):
  330  
  331              active.insert(
  332                  0,
  333                  "object_detection",
  334              )
  335  
  336          self.set_active_functions(
  337              active
  338          )
  339  
  340  
  341      # --------------------------------------------------------
  342      # Segmentation process
  343      # --------------------------------------------------------
  344  
  345      def segmentation_command(
  346          self,
  347      ) -> list[str]:
  348  
  349          return [
  350              "nice",
  351              "-n",
  352              str(
  353                  self.perception_nice
  354              ),
  355  
  356              "env",
  357  
  358              (
  359                  "OMP_NUM_THREADS="
  360                  f"{self.segment_threads}"
  361              ),
  362  
  363              (
  364                  "MKL_NUM_THREADS="
  365                  f"{self.segment_threads}"
  366              ),
  367  
  368              "ros2",
  369              "run",
  370              "booster_t2_perception",
  371              "yolo_segmentation_node",
  372  
  373              "--ros-args",
  374  
  375              "-p",
  376              (
  377                  "model_path:="
  378                  f"{self.segment_model}"
  379              ),
  380  
  381              "-p",
  382              "device:=cpu",
  383  
  384              "-p",
  385              "max_fps:=2.0",
  386  
  387              "-p",
  388              "process_every_n_frames:=5",
  389          ]
  390  
  391  
  392      def owned_process_running(
  393          self,
  394      ) -> bool:
  395  
  396          process = (
  397              self.segment_process
  398          )
  399  
  400          return (
  401              process is not None
  402              and
  403              process.poll() is None
  404          )
  405  
  406  
  407      def start_owned_segmentation(
  408          self,
  409      ) -> tuple[bool, str]:
  410  
  411          if not self.segment_model.is_file():
  412  
  413              return (
  414                  False,
  415                  "segmentation model not found: "
  416                  f"{self.segment_model}",
  417              )
  418  
  419          if self.node_running(
  420              self.SEGMENTATION_NODE
  421          ):
  422  
  423              if self.owned_process_running():
  424  
  425                  return (
  426                      True,
  427                      "segmentation already "
  428                      "RUNNING_OWNED",
  429                  )
  430  
  431              return (
  432                  False,
  433                  "segmentation is already "
  434                  "RUNNING_EXTERNAL; manager "
  435                  "will not take ownership",
  436              )
  437  
  438          log_path = (
  439              self.log_dir /
  440              "dashboard_yolo_segmentation.log"
  441          )
  442  
  443          self.segment_log_handle = open(
  444              log_path,
  445              "a",
  446              encoding="utf-8",
  447              buffering=1,
  448          )
  449  
  450          try:
  451  
  452              self.segment_process = (
  453                  subprocess.Popen(
  454                      self.segmentation_command(),
  455                      env=os.environ.copy(),
  456                      stdout=(
  457                          self.segment_log_handle
  458                      ),
  459                      stderr=(
  460                          subprocess.STDOUT
  461                      ),
  462                      start_new_session=True,
  463                  )
  464              )
  465  
  466          except Exception as exc:
  467  
  468              self.segment_process = None
  469  
  470              if (
  471                  self.segment_log_handle
  472                  is not None
  473              ):
  474  
  475                  self.segment_log_handle.close()
  476  
  477                  self.segment_log_handle = None
  478  
  479              return (
  480                  False,
  481                  f"start failed: {exc}",
  482              )
  483  
  484          process = (
  485              self.segment_process
  486          )
  487  
  488          if process is None:
  489  
  490              return (
  491                  False,
  492                  "internal process start failure",
  493              )
  494  
  495          if not self.wait_for_node(
  496              self.SEGMENTATION_NODE,
  497              True,
  498              20.0,
  499          ):
  500  
  501              return (
  502                  False,
  503                  "process started but "
  504                  "/yolo_segmentation_node "
  505                  "was not discovered",
  506              )
  507  
  508          return (
  509              True,
  510              (
  511                  "segmentation RUNNING_OWNED "
  512                  f"pid={process.pid} "
  513                  f"pgid={process.pid}"
  514              ),
  515          )
  516  
  517  
  518      def stop_owned_segmentation(
  519          self,
  520      ) -> tuple[bool, str]:
  521  
  522          process = (
  523              self.segment_process
  524          )
  525  
  526          if process is None:
  527  
  528              if self.node_running(
  529                  self.SEGMENTATION_NODE
  530              ):
  531  
  532                  return (
  533                      False,
  534                      "segmentation is "
  535                      "RUNNING_EXTERNAL; "
  536                      "manager refuses to kill "
  537                      "an unowned process",
  538                  )
  539  
  540              return (
  541                  True,
  542                  "segmentation already STOPPED",
  543              )
  544  
  545          if process.poll() is not None:
  546  
  547              self.segment_process = None
  548  
  549              return (
  550                  True,
  551                  "segmentation already STOPPED",
  552              )
  553  
  554          pgid = process.pid
  555  
  556          try:
  557  
  558              os.killpg(
  559                  pgid,
  560                  signal.SIGINT,
  561              )
  562  
  563          except ProcessLookupError:
  564  
  565              pass
  566  
  567          try:
  568  
  569              process.wait(
  570                  timeout=5.0
  571              )
  572  
  573          except subprocess.TimeoutExpired:
  574  
  575              try:
  576  
  577                  os.killpg(
  578                      pgid,
  579                      signal.SIGTERM,
  580                  )
  581  
  582              except ProcessLookupError:
  583  
  584                  pass
  585  
  586              try:
  587  
  588                  process.wait(
  589                      timeout=3.0
  590                  )
  591  
  592              except subprocess.TimeoutExpired:
  593  
  594                  try:
  595  
  596                      os.killpg(
  597                          pgid,
  598                          signal.SIGKILL,
  599                      )
  600  
  601                  except ProcessLookupError:
  602  
  603                      pass
  604  
  605                  try:
  606  
  607                      process.wait(
  608                          timeout=2.0
  609                      )
  610  
  611                  except subprocess.TimeoutExpired:
  612  
  613                      pass
  614  
  615          self.segment_process = None
  616  
  617          if (
  618              self.segment_log_handle
  619              is not None
  620          ):
  621  
  622              try:
  623  
  624                  self.segment_log_handle.close()
  625  
  626              except Exception:
  627  
  628                  pass
  629  
  630              self.segment_log_handle = None
  631  
  632          stopped = self.wait_for_node(
  633              self.SEGMENTATION_NODE,
  634              False,
  635              5.0,
  636          )
  637  
  638          if not stopped:
  639  
  640              return (
  641                  False,
  642                  "owned process stopped but ROS "
  643                  "node still appears in graph",
  644              )
  645  
  646          return (
  647              True,
  648              "segmentation STOPPED",
  649          )
  650  
  651  
  652      # --------------------------------------------------------
  653      # Services
  654      # --------------------------------------------------------
  655  
  656      def start_segmentation(
  657          self,
  658          request,
  659          response,
  660      ):
  661  
  662          del request
  663  
  664          success, message = (
  665              self.start_owned_segmentation()
  666          )
  667  
  668          if not success:
  669  
  670              response.success = False
  671              response.message = message
  672  
  673              return response
  674  
  675          try:
  676  
  677              self.fusion_enable(
  678                  "segmentation"
  679              )
  680  
  681          except Exception as exc:
  682  
  683              self.stop_owned_segmentation()
  684  
  685              response.success = False
  686  
  687              response.message = (
  688                  "segmentation started but "
  689                  "fusion enable failed; "
  690                  "segmentation stopped again: "
  691                  f"{exc}"
  692              )
  693  
  694              return response
  695  
  696          response.success = True
  697          response.message = (
  698              message
  699              +
  700              "; fusion=ENABLED"
  701          )
  702  
  703          self.get_logger().info(
  704              response.message
  705          )
  706  
  707          return response
  708  
  709  
  710      def stop_segmentation(
  711          self,
  712          request,
  713          response,
  714      ):
  715  
  716          del request
  717  
  718          #
  719          # Remove the overlay/result from fusion BEFORE
  720          # stopping its producer.
  721          #
  722          try:
  723  
  724              self.fusion_disable(
  725                  "segmentation"
  726              )
  727  
  728          except Exception as exc:
  729  
  730              response.success = False
  731  
  732              response.message = (
  733                  "refusing to stop segmentation "
  734                  "because fusion could not first "
  735                  f"be disabled: {exc}"
  736              )
  737  
  738              return response
  739  
  740          success, message = (
  741              self.stop_owned_segmentation()
  742          )
  743  
  744          response.success = success
  745  
  746          response.message = (
  747              message
  748              +
  749              "; fusion=DISABLED"
  750          )
  751  
  752          if success:
  753  
  754              self.get_logger().info(
  755                  response.message
  756              )
  757  
  758          else:
  759  
  760              self.get_logger().warning(
  761                  response.message
  762              )
  763  
  764          return response
  765  
  766  
  767      def status_segmentation(
  768          self,
  769          request,
  770          response,
  771      ):
  772  
  773          del request
  774  
  775          node_running = (
  776              self.node_running(
  777                  self.SEGMENTATION_NODE
  778              )
  779          )
  780  
  781          owned = (
  782              self.owned_process_running()
  783          )
  784  
  785          try:
  786  
  787              active = (
  788                  self.get_active_functions()
  789              )
  790  
  791              in_fusion = (
  792                  "segmentation"
  793                  in active
  794              )
  795  
  796          except Exception:
  797  
  798              in_fusion = False
  799  
  800          if node_running and owned:
  801  
  802              state = "RUNNING_OWNED"
  803  
  804          elif node_running:
  805  
  806              state = "RUNNING_EXTERNAL"
  807  
  808          else:
  809  
  810              state = "STOPPED"
  811  
  812          response.success = True
  813  
  814          response.message = (
  815              f"state={state};"
  816              f"fusion_enabled="
  817              f"{str(in_fusion).lower()}"
  818          )
  819  
  820          return response
  821  
  822  
  823      # --------------------------------------------------------
  824      # Shutdown
  825      # --------------------------------------------------------
  826  
  827      def shutdown_owned_children(
  828          self,
  829      ) -> None:
  830  
  831          try:
  832  
  833              self.fusion_disable(
  834                  "segmentation"
  835              )
  836  
  837          except Exception:
  838  
  839              pass
  840  
  841          self.stop_owned_segmentation()
  842  
  843  
  844  def main() -> None:
  845  
  846      rclpy.init()
  847  
  848      node = (
  849          PerceptionRuntimeManager()
  850      )
  851  
  852      try:
  853  
  854          rclpy.spin(
  855              node
  856          )
  857  
  858      except KeyboardInterrupt:
  859  
  860          pass
  861  
  862      finally:
  863  
  864          node.shutdown_owned_children()
  865  
  866          node.destroy_node()
  867  
  868          if rclpy.ok():
  869  
  870              rclpy.shutdown()
  871  
  872  
  873  if __name__ == "__main__":
  874  
  875      main()
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #!/usr/bin/env python3 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | from __future__ import annotations | Python import | from __future__ import annotations | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | import ast | Python import | import ast | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 | import os | Python import | import os | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 7 | import signal | Python import | import signal | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 | import subprocess | Python import | import subprocess | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 | from typing import Optional | Python import | from typing import Optional | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | import rclpy | Python import | import rclpy | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 13 | from rclpy.node import Node | Python import | from rclpy.node import Node | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 | from std_srvs.srv import Trigger | Python import | from std_srvs.srv import Trigger | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | from booster_t2_perception.paths import package_share, perception_log_dir | Python import | from booster_t2_perception.paths import package_share, perception_log_dir | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 19 | class PerceptionRuntimeManager(Node): | Class definition | Binds PerceptionRuntimeManager with bases Node. | Class body is evaluated when the definition is reached. | PerceptionRuntimeManager |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | SEGMENTATION_NODE = "/yolo_segmentation_node" | Assignment / annotation | Updates SEGMENTATION_NODE from '/yolo_segmentation_node'. | Evaluated in PerceptionRuntimeManager; state changes may affect later calls. | SEGMENTATION_NODE |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | FUSION_NODE = "/perception_fusion_node" | Assignment / annotation | Updates FUSION_NODE from '/perception_fusion_node'. | Evaluated in PerceptionRuntimeManager; state changes may affect later calls. | FUSION_NODE |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | FUSION_PARAMETER = "active_functions" | Assignment / annotation | Updates FUSION_PARAMETER from 'active_functions'. | Evaluated in PerceptionRuntimeManager; state changes may affect later calls. | FUSION_PARAMETER |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | START_SERVICE = ( | Assignment / annotation | Updates START_SERVICE from '/perception/runtime/segmentation/start'. | Evaluated in PerceptionRuntimeManager; state changes may affect later calls. | START_SERVICE |
| 28 | "/perception/runtime/segmentation/start" | Statement / continuation | Contributes "/perception/runtime/segmentation/start" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager; effects depend on adjacent lines. | Enclosing construct |
| 29 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 30 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 31 | STOP_SERVICE = ( | Assignment / annotation | Updates STOP_SERVICE from '/perception/runtime/segmentation/stop'. | Evaluated in PerceptionRuntimeManager; state changes may affect later calls. | STOP_SERVICE |
| 32 | "/perception/runtime/segmentation/stop" | Statement / continuation | Contributes "/perception/runtime/segmentation/stop" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager; effects depend on adjacent lines. | Enclosing construct |
| 33 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 34 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 35 | STATUS_SERVICE = ( | Assignment / annotation | Updates STATUS_SERVICE from '/perception/runtime/segmentation/status'. | Evaluated in PerceptionRuntimeManager; state changes may affect later calls. | STATUS_SERVICE |
| 36 | "/perception/runtime/segmentation/status" | Statement / continuation | Contributes "/perception/runtime/segmentation/status" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager; effects depend on adjacent lines. | Enclosing construct |
| 37 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | def __init__(self) -&gt; None: | Function definition | Binds __init__ with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | super().__init__( | Function or method call | Applies super().__init__ to 'perception_runtime_manager'. | Runs when PerceptionRuntimeManager.__init__ reaches the expression. | super().__init__ |
| 42 | "perception_runtime_manager" | Statement / continuation | Contributes "perception_runtime_manager" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.__init__; effects depend on adjacent lines. | Enclosing construct |
| 43 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 44 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 45 | self.log_dir = perception_log_dir() | Assignment / annotation | Updates self.log_dir from perception_log_dir(). | Evaluated in PerceptionRuntimeManager.__init__; state changes may affect later calls. | self.log_dir |
| 46 | self.log_dir.mkdir(parents=True, exist_ok=True) | Function or method call | Applies self.log_dir.mkdir to the configured arguments. | Runs when PerceptionRuntimeManager.__init__ reaches the expression. | self.log_dir.mkdir |
| 47 | self.segment_model = package_share() / "models/yolov8n-seg.pt" | Assignment / annotation | Updates self.segment_model from package_share() / 'models/yolov8n-seg.pt'. | Evaluated in PerceptionRuntimeManager.__init__; state changes may affect later calls. | self.segment_model |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | self.perception_nice = int( | Assignment / annotation | Updates self.perception_nice from int(os.environ.get('PERCEPTION_NICE') or '10'). | Evaluated in PerceptionRuntimeManager.__init__; state changes may affect later calls. | self.perception_nice |
| 50 | ( | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 51 | os.environ.get( | Function or method call | Applies os.environ.get to 'PERCEPTION_NICE'. | Runs when PerceptionRuntimeManager.__init__ reaches the expression. | os.environ.get |
| 52 | "PERCEPTION_NICE" | Statement / continuation | Contributes "PERCEPTION_NICE" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.__init__; effects depend on adjacent lines. | Enclosing construct |
| 53 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 54 | or | Statement / continuation | Contributes or to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.__init__; effects depend on adjacent lines. | Enclosing construct |
| 55 | "10" | Statement / continuation | Contributes "10" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.__init__; effects depend on adjacent lines. | Enclosing construct |
| 56 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 57 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 58 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 59 | self.segment_threads = int( | Assignment / annotation | Updates self.segment_threads from int(os.environ.get('SEGMENT_TORCH_THREADS') or '4'). | Evaluated in PerceptionRuntimeManager.__init__; state changes may affect later calls. | self.segment_threads |
| 60 | ( | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 61 | os.environ.get( | Function or method call | Applies os.environ.get to 'SEGMENT_TORCH_THREADS'. | Runs when PerceptionRuntimeManager.__init__ reaches the expression. | os.environ.get |
| 62 | "SEGMENT_TORCH_THREADS" | Statement / continuation | Contributes "SEGMENT_TORCH_THREADS" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.__init__; effects depend on adjacent lines. | Enclosing construct |
| 63 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 64 | or | Statement / continuation | Contributes or to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.__init__; effects depend on adjacent lines. | Enclosing construct |
| 65 | "4" | Statement / continuation | Contributes "4" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.__init__; effects depend on adjacent lines. | Enclosing construct |
| 66 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 67 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 | self.segment_process: Optional[ | Assignment / annotation | Updates self.segment_process from None. | Evaluated in PerceptionRuntimeManager.__init__; state changes may affect later calls. | self.segment_process |
| 70 | subprocess.Popen | Statement / continuation | Contributes subprocess.Popen to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.__init__; effects depend on adjacent lines. | Enclosing construct |
| 71 | ] = None | Statement / continuation | Contributes ] = None to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.__init__; effects depend on adjacent lines. | Enclosing construct |
| 72 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 73 | self.segment_log_handle = None | Assignment / annotation | Updates self.segment_log_handle from None. | Evaluated in PerceptionRuntimeManager.__init__; state changes may affect later calls. | self.segment_log_handle |
| 74 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 75 | self.start_service = ( | Assignment / annotation | Updates self.start_service from self.create_service(Trigger, self.START_SERVICE, self.start_segmentation). | Evaluated in PerceptionRuntimeManager.__init__; state changes may affect later calls. | self.start_service |
| 76 | self.create_service( | Service server registration | Registers a request handler returning a typed response. | Trigger, self.START_SERVICE, self.start_segmentation. Runs in PerceptionRuntimeManager.__init__. | self.create_service |
| 77 | Trigger, | Statement / continuation | Contributes Trigger, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.__init__; effects depend on adjacent lines. | Enclosing construct |
| 78 | self.START_SERVICE, | Statement / continuation | Contributes self.START_SERVICE, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.__init__; effects depend on adjacent lines. | Enclosing construct |
| 79 | self.start_segmentation, | Statement / continuation | Contributes self.start_segmentation, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.__init__; effects depend on adjacent lines. | Enclosing construct |
| 80 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 81 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 82 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 83 | self.stop_service = ( | Assignment / annotation | Updates self.stop_service from self.create_service(Trigger, self.STOP_SERVICE, self.stop_segmentation). | Evaluated in PerceptionRuntimeManager.__init__; state changes may affect later calls. | self.stop_service |
| 84 | self.create_service( | Service server registration | Registers a request handler returning a typed response. | Trigger, self.STOP_SERVICE, self.stop_segmentation. Runs in PerceptionRuntimeManager.__init__. | self.create_service |
| 85 | Trigger, | Statement / continuation | Contributes Trigger, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.__init__; effects depend on adjacent lines. | Enclosing construct |
| 86 | self.STOP_SERVICE, | Statement / continuation | Contributes self.STOP_SERVICE, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.__init__; effects depend on adjacent lines. | Enclosing construct |
| 87 | self.stop_segmentation, | Statement / continuation | Contributes self.stop_segmentation, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.__init__; effects depend on adjacent lines. | Enclosing construct |
| 88 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 89 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 90 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 91 | self.status_service = ( | Assignment / annotation | Updates self.status_service from self.create_service(Trigger, self.STATUS_SERVICE, self.status_segmentation). | Evaluated in PerceptionRuntimeManager.__init__; state changes may affect later calls. | self.status_service |
| 92 | self.create_service( | Service server registration | Registers a request handler returning a typed response. | Trigger, self.STATUS_SERVICE, self.status_segmentation. Runs in PerceptionRuntimeManager.__init__. | self.create_service |
| 93 | Trigger, | Statement / continuation | Contributes Trigger, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.__init__; effects depend on adjacent lines. | Enclosing construct |
| 94 | self.STATUS_SERVICE, | Statement / continuation | Contributes self.STATUS_SERVICE, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.__init__; effects depend on adjacent lines. | Enclosing construct |
| 95 | self.status_segmentation, | Statement / continuation | Contributes self.status_segmentation, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.__init__; effects depend on adjacent lines. | Enclosing construct |
| 96 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 97 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 98 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 99 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to 'Perception Runtime Manager started'. | Runs when PerceptionRuntimeManager.__init__ reaches the expression. | self.get_logger().info |
| 100 | "Perception Runtime Manager started" | Statement / continuation | Contributes "Perception Runtime Manager started" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.__init__; effects depend on adjacent lines. | Enclosing construct |
| 101 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 102 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 103 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to 'Segmentation initial policy: STOPPED / dashboard controlled'. | Runs when PerceptionRuntimeManager.__init__ reaches the expression. | self.get_logger().info |
| 104 | "Segmentation initial policy: " | Statement / continuation | Contributes "Segmentation initial policy: " to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.__init__; effects depend on adjacent lines. | Enclosing construct |
| 105 | "STOPPED / dashboard controlled" | Statement / continuation | Contributes "STOPPED / dashboard controlled" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.__init__; effects depend on adjacent lines. | Enclosing construct |
| 106 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 109 | # -------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 110 | # ROS graph helpers | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 111 | # -------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 112 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 113 | def node_running( | Function definition | Binds node_running with arguments self, full_name: str . | Defines the callable during module or class initialization; body runs on invocation. | node_running |
| 114 | self, | Statement / continuation | Contributes self, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.node_running; effects depend on adjacent lines. | Enclosing construct |
| 115 | full_name: str, | Statement / continuation | Contributes full_name: str, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.node_running; effects depend on adjacent lines. | Enclosing construct |
| 116 | ) -&gt; bool: | Statement / continuation | Contributes ) -&gt; bool: to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.node_running; effects depend on adjacent lines. | Enclosing construct |
| 117 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 118 | wanted = full_name.lstrip("/") | Assignment / annotation | Updates wanted from full_name.lstrip('/'). | Evaluated in PerceptionRuntimeManager.node_running; state changes may affect later calls. | wanted |
| 119 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 120 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.node_running; effects depend on adjacent lines. | Enclosing construct |
| 121 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 122 | names = self.get_node_names() | Assignment / annotation | Updates names from self.get_node_names(). | Evaluated in PerceptionRuntimeManager.node_running; state changes may affect later calls. | names |
| 123 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 124 | except Exception: | Statement / continuation | Contributes except Exception: to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.node_running; effects depend on adjacent lines. | Enclosing construct |
| 125 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 126 | return False | Return | Exits with False. | Control and any result return to the caller. | Caller |
| 127 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 128 | return wanted in names | Return | Exits with wanted in names. | Control and any result return to the caller. | Caller |
| 129 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 130 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 131 | def wait_for_node( | Function definition | Binds wait_for_node with arguments self, full_name: str, expected: bool, timeout_sec: float . | Defines the callable during module or class initialization; body runs on invocation. | wait_for_node |
| 132 | self, | Statement / continuation | Contributes self, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.wait_for_node; effects depend on adjacent lines. | Enclosing construct |
| 133 | full_name: str, | Statement / continuation | Contributes full_name: str, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.wait_for_node; effects depend on adjacent lines. | Enclosing construct |
| 134 | expected: bool, | Statement / continuation | Contributes expected: bool, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.wait_for_node; effects depend on adjacent lines. | Enclosing construct |
| 135 | timeout_sec: float, | Statement / continuation | Contributes timeout_sec: float, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.wait_for_node; effects depend on adjacent lines. | Enclosing construct |
| 136 | ) -&gt; bool: | Statement / continuation | Contributes ) -&gt; bool: to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.wait_for_node; effects depend on adjacent lines. | Enclosing construct |
| 137 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 138 | deadline = ( | Assignment / annotation | Updates deadline from time.monotonic() + timeout_sec. | Evaluated in PerceptionRuntimeManager.wait_for_node; state changes may affect later calls. | deadline |
| 139 | time.monotonic() | Function or method call | Applies time.monotonic to the configured arguments. | Runs when PerceptionRuntimeManager.wait_for_node reaches the expression. | time.monotonic |
| 140 | + | Statement / continuation | Contributes + to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.wait_for_node; effects depend on adjacent lines. | Enclosing construct |
| 141 | timeout_sec | Statement / continuation | Contributes timeout_sec to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.wait_for_node; effects depend on adjacent lines. | Enclosing construct |
| 142 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 143 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 144 | while ( | Conditional loop | Repeats while rclpy.ok() and time.monotonic() &lt; deadline is true. | Runs until the guard changes or control exits. | Loop body |
| 145 | rclpy.ok() | Function or method call | Applies rclpy.ok to the configured arguments. | Runs when PerceptionRuntimeManager.wait_for_node reaches the expression. | rclpy.ok |
| 146 | and | Statement / continuation | Contributes and to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.wait_for_node; effects depend on adjacent lines. | Enclosing construct |
| 147 | time.monotonic() | Function or method call | Applies time.monotonic to the configured arguments. | Runs when PerceptionRuntimeManager.wait_for_node reaches the expression. | time.monotonic |
| 148 | &lt; | Statement / continuation | Contributes &lt; to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.wait_for_node; effects depend on adjacent lines. | Enclosing construct |
| 149 | deadline | Statement / continuation | Contributes deadline to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.wait_for_node; effects depend on adjacent lines. | Enclosing construct |
| 150 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.wait_for_node; effects depend on adjacent lines. | Enclosing construct |
| 151 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 152 | state = self.node_running( | Assignment / annotation | Updates state from self.node_running(full_name). | Evaluated in PerceptionRuntimeManager.wait_for_node; state changes may affect later calls. | state |
| 153 | full_name | Statement / continuation | Contributes full_name to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.wait_for_node; effects depend on adjacent lines. | Enclosing construct |
| 154 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 155 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 156 | if state == expected: | Conditional | Checks state == expected. | Only the matching branch executes in PerceptionRuntimeManager.wait_for_node. | Branch body |
| 157 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 158 | return True | Return | Exits with True. | Control and any result return to the caller. | Caller |
| 159 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 160 | time.sleep( | Function or method call | Applies time.sleep to 0.2. | Runs when PerceptionRuntimeManager.wait_for_node reaches the expression. | time.sleep |
| 161 | 0.2 | Statement / continuation | Contributes 0.2 to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.wait_for_node; effects depend on adjacent lines. | Enclosing construct |
| 162 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 163 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 164 | return ( | Return | Exits with self.node_running(full_name) == expected. | Control and any result return to the caller. | Caller |
| 165 | self.node_running( | Function or method call | Applies self.node_running to full_name. | Runs when PerceptionRuntimeManager.wait_for_node reaches the expression. | self.node_running |
| 166 | full_name | Statement / continuation | Contributes full_name to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.wait_for_node; effects depend on adjacent lines. | Enclosing construct |
| 167 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 168 | == | Statement / continuation | Contributes == to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.wait_for_node; effects depend on adjacent lines. | Enclosing construct |
| 169 | expected | Statement / continuation | Contributes expected to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.wait_for_node; effects depend on adjacent lines. | Enclosing construct |
| 170 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 171 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 172 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 173 | # -------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 174 | # Fusion control | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 175 | # -------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 176 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 177 | def get_active_functions( | Function definition | Binds get_active_functions with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | get_active_functions |
| 178 | self, | Statement / continuation | Contributes self, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.get_active_functions; effects depend on adjacent lines. | Enclosing construct |
| 179 | ) -&gt; list[str]: | Statement / continuation | Contributes ) -&gt; list[str]: to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.get_active_functions; effects depend on adjacent lines. | Enclosing construct |
| 180 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 181 | result = subprocess.run( | API call | Invokes subprocess.run with the resolved arguments. | ['ros2', 'param', 'get', self.FUSION_NODE, self.FUSION_PARAMETER], env=os.environ.copy(), text=True, capture_output=True, timeout=10.0. Runs in PerceptionRuntimeManager.get_active_functions. | subprocess.run |
| 182 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 183 | "ros2", | Statement / continuation | Contributes "ros2", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.get_active_functions; effects depend on adjacent lines. | Enclosing construct |
| 184 | "param", | Statement / continuation | Contributes "param", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.get_active_functions; effects depend on adjacent lines. | Enclosing construct |
| 185 | "get", | Statement / continuation | Contributes "get", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.get_active_functions; effects depend on adjacent lines. | Enclosing construct |
| 186 | self.FUSION_NODE, | Statement / continuation | Contributes self.FUSION_NODE, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.get_active_functions; effects depend on adjacent lines. | Enclosing construct |
| 187 | self.FUSION_PARAMETER, | Statement / continuation | Contributes self.FUSION_PARAMETER, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.get_active_functions; effects depend on adjacent lines. | Enclosing construct |
| 188 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 189 | env=os.environ.copy(), | Function or method call | Applies os.environ.copy to the configured arguments. | Runs when PerceptionRuntimeManager.get_active_functions reaches the expression. | os.environ.copy |
| 190 | text=True, | Statement / continuation | Contributes text=True, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.get_active_functions; effects depend on adjacent lines. | Enclosing construct |
| 191 | capture_output=True, | Statement / continuation | Contributes capture_output=True, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.get_active_functions; effects depend on adjacent lines. | Enclosing construct |
| 192 | timeout=10.0, | Statement / continuation | Contributes timeout=10.0, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.get_active_functions; effects depend on adjacent lines. | Enclosing construct |
| 193 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 194 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 195 | if result.returncode != 0: | Conditional | Checks result.returncode != 0. | Only the matching branch executes in PerceptionRuntimeManager.get_active_functions. | Branch body |
| 196 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 197 | raise RuntimeError( | Exception | Raises RuntimeError(f'failed to read fusion active_functions: {result.stderr.strip()}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 198 | "failed to read fusion " | Statement / continuation | Contributes "failed to read fusion " to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.get_active_functions; effects depend on adjacent lines. | Enclosing construct |
| 199 | f"active_functions: " | Statement / continuation | Contributes f"active_functions: " to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.get_active_functions; effects depend on adjacent lines. | Enclosing construct |
| 200 | f"{result.stderr.strip()}" | Function or method call | Applies result.stderr.strip to the configured arguments. | Runs when PerceptionRuntimeManager.get_active_functions reaches the expression. | result.stderr.strip |
| 201 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 202 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 203 | output = ( | Assignment / annotation | Updates output from result.stdout.strip(). | Evaluated in PerceptionRuntimeManager.get_active_functions; state changes may affect later calls. | output |
| 204 | result.stdout.strip() | Function or method call | Applies result.stdout.strip to the configured arguments. | Runs when PerceptionRuntimeManager.get_active_functions reaches the expression. | result.stdout.strip |
| 205 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 206 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 207 | marker = "String values are:" | Assignment / annotation | Updates marker from 'String values are:'. | Evaluated in PerceptionRuntimeManager.get_active_functions; state changes may affect later calls. | marker |
| 208 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 209 | if marker not in output: | Conditional | Checks marker not in output. | Only the matching branch executes in PerceptionRuntimeManager.get_active_functions. | Branch body |
| 210 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 211 | raise RuntimeError( | Exception | Raises RuntimeError(f'unexpected active_functions response: {output}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 212 | "unexpected active_functions " | Statement / continuation | Contributes "unexpected active_functions " to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.get_active_functions; effects depend on adjacent lines. | Enclosing construct |
| 213 | f"response: {output}" | Statement / continuation | Contributes f"response: {output}" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.get_active_functions; effects depend on adjacent lines. | Enclosing construct |
| 214 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 215 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 216 | value = ( | Assignment / annotation | Updates value from output.split(marker, 1)[1].strip(). | Evaluated in PerceptionRuntimeManager.get_active_functions; state changes may affect later calls. | value |
| 217 | output.split( | Function or method call | Applies output.split(marker, 1)[1].strip to the configured arguments. | Runs when PerceptionRuntimeManager.get_active_functions reaches the expression. | output.split(marker, 1)[1].strip |
| 218 | marker, | Statement / continuation | Contributes marker, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.get_active_functions; effects depend on adjacent lines. | Enclosing construct |
| 219 | 1, | Statement / continuation | Contributes 1, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.get_active_functions; effects depend on adjacent lines. | Enclosing construct |
| 220 | )[1] | Statement / continuation | Contributes )[1] to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.get_active_functions; effects depend on adjacent lines. | Enclosing construct |
| 221 | .strip() | Statement / continuation | Contributes .strip() to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.get_active_functions; effects depend on adjacent lines. | Enclosing construct |
| 222 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 223 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 224 | parsed = ast.literal_eval( | Assignment / annotation | Updates parsed from ast.literal_eval(value). | Evaluated in PerceptionRuntimeManager.get_active_functions; state changes may affect later calls. | parsed |
| 225 | value | Statement / continuation | Contributes value to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.get_active_functions; effects depend on adjacent lines. | Enclosing construct |
| 226 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 227 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 228 | return [ | Return | Exits with [str(item) for item in parsed]. | Control and any result return to the caller. | Caller |
| 229 | str(item) | Function or method call | Applies str to item. | Runs when PerceptionRuntimeManager.get_active_functions reaches the expression. | str |
| 230 | for item in parsed | Statement / continuation | Contributes for item in parsed to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.get_active_functions; effects depend on adjacent lines. | Enclosing construct |
| 231 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 232 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 233 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 234 | def set_active_functions( | Function definition | Binds set_active_functions with arguments self, functions: list[str] . | Defines the callable during module or class initialization; body runs on invocation. | set_active_functions |
| 235 | self, | Statement / continuation | Contributes self, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.set_active_functions; effects depend on adjacent lines. | Enclosing construct |
| 236 | functions: list[str], | Statement / continuation | Contributes functions: list[str], to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.set_active_functions; effects depend on adjacent lines. | Enclosing construct |
| 237 | ) -&gt; None: | Statement / continuation | Contributes ) -&gt; None: to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.set_active_functions; effects depend on adjacent lines. | Enclosing construct |
| 238 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 239 | clean = [] | Assignment / annotation | Updates clean from []. | Evaluated in PerceptionRuntimeManager.set_active_functions; state changes may affect later calls. | clean |
| 240 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 241 | for item in functions: | Iteration | Binds item for members of functions. | Repeats the enclosed operations in PerceptionRuntimeManager.set_active_functions. | Loop body |
| 242 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 243 | if ( | Conditional | Checks item and item not in clean. | Only the matching branch executes in PerceptionRuntimeManager.set_active_functions. | Branch body |
| 244 | item | Statement / continuation | Contributes item to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.set_active_functions; effects depend on adjacent lines. | Enclosing construct |
| 245 | and | Statement / continuation | Contributes and to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.set_active_functions; effects depend on adjacent lines. | Enclosing construct |
| 246 | item not in clean | Statement / continuation | Contributes item not in clean to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.set_active_functions; effects depend on adjacent lines. | Enclosing construct |
| 247 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.set_active_functions; effects depend on adjacent lines. | Enclosing construct |
| 248 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 249 | clean.append( | Function or method call | Applies clean.append to item. | Runs when PerceptionRuntimeManager.set_active_functions reaches the expression. | clean.append |
| 250 | item | Statement / continuation | Contributes item to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.set_active_functions; effects depend on adjacent lines. | Enclosing construct |
| 251 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 252 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 253 | value = repr( | Assignment / annotation | Updates value from repr(clean). | Evaluated in PerceptionRuntimeManager.set_active_functions; state changes may affect later calls. | value |
| 254 | clean | Statement / continuation | Contributes clean to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.set_active_functions; effects depend on adjacent lines. | Enclosing construct |
| 255 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 256 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 257 | result = subprocess.run( | API call | Invokes subprocess.run with the resolved arguments. | ['ros2', 'param', 'set', self.FUSION_NODE, self.FUSION_PARAMETER, value], env=os.environ.copy(), text=True, capture_output=True, timeout=10.0. Runs in PerceptionRuntimeManager.set_active_functions. | subprocess.run |
| 258 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 259 | "ros2", | Statement / continuation | Contributes "ros2", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.set_active_functions; effects depend on adjacent lines. | Enclosing construct |
| 260 | "param", | Statement / continuation | Contributes "param", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.set_active_functions; effects depend on adjacent lines. | Enclosing construct |
| 261 | "set", | Statement / continuation | Contributes "set", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.set_active_functions; effects depend on adjacent lines. | Enclosing construct |
| 262 | self.FUSION_NODE, | Statement / continuation | Contributes self.FUSION_NODE, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.set_active_functions; effects depend on adjacent lines. | Enclosing construct |
| 263 | self.FUSION_PARAMETER, | Statement / continuation | Contributes self.FUSION_PARAMETER, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.set_active_functions; effects depend on adjacent lines. | Enclosing construct |
| 264 | value, | Statement / continuation | Contributes value, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.set_active_functions; effects depend on adjacent lines. | Enclosing construct |
| 265 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 266 | env=os.environ.copy(), | Function or method call | Applies os.environ.copy to the configured arguments. | Runs when PerceptionRuntimeManager.set_active_functions reaches the expression. | os.environ.copy |
| 267 | text=True, | Statement / continuation | Contributes text=True, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.set_active_functions; effects depend on adjacent lines. | Enclosing construct |
| 268 | capture_output=True, | Statement / continuation | Contributes capture_output=True, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.set_active_functions; effects depend on adjacent lines. | Enclosing construct |
| 269 | timeout=10.0, | Statement / continuation | Contributes timeout=10.0, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.set_active_functions; effects depend on adjacent lines. | Enclosing construct |
| 270 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 271 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 272 | if result.returncode != 0: | Conditional | Checks result.returncode != 0. | Only the matching branch executes in PerceptionRuntimeManager.set_active_functions. | Branch body |
| 273 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 274 | raise RuntimeError( | Exception | Raises RuntimeError(f'failed to set fusion active_functions: {result.stderr.strip()}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 275 | "failed to set fusion " | Statement / continuation | Contributes "failed to set fusion " to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.set_active_functions; effects depend on adjacent lines. | Enclosing construct |
| 276 | f"active_functions: " | Statement / continuation | Contributes f"active_functions: " to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.set_active_functions; effects depend on adjacent lines. | Enclosing construct |
| 277 | f"{result.stderr.strip()}" | Function or method call | Applies result.stderr.strip to the configured arguments. | Runs when PerceptionRuntimeManager.set_active_functions reaches the expression. | result.stderr.strip |
| 278 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 279 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 280 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 281 | def fusion_enable( | Function definition | Binds fusion_enable with arguments self, function_name: str . | Defines the callable during module or class initialization; body runs on invocation. | fusion_enable |
| 282 | self, | Statement / continuation | Contributes self, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.fusion_enable; effects depend on adjacent lines. | Enclosing construct |
| 283 | function_name: str, | Statement / continuation | Contributes function_name: str, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.fusion_enable; effects depend on adjacent lines. | Enclosing construct |
| 284 | ) -&gt; None: | Statement / continuation | Contributes ) -&gt; None: to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.fusion_enable; effects depend on adjacent lines. | Enclosing construct |
| 285 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 286 | active = ( | Assignment / annotation | Updates active from self.get_active_functions(). | Evaluated in PerceptionRuntimeManager.fusion_enable; state changes may affect later calls. | active |
| 287 | self.get_active_functions() | Function or method call | Applies self.get_active_functions to the configured arguments. | Runs when PerceptionRuntimeManager.fusion_enable reaches the expression. | self.get_active_functions |
| 288 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 289 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 290 | if ( | Conditional | Checks 'object_detection' not in active. | Only the matching branch executes in PerceptionRuntimeManager.fusion_enable. | Branch body |
| 291 | "object_detection" | Statement / continuation | Contributes "object_detection" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.fusion_enable; effects depend on adjacent lines. | Enclosing construct |
| 292 | not in active | Statement / continuation | Contributes not in active to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.fusion_enable; effects depend on adjacent lines. | Enclosing construct |
| 293 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.fusion_enable; effects depend on adjacent lines. | Enclosing construct |
| 294 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 295 | active.insert( | Function or method call | Applies active.insert to 0, 'object_detection'. | Runs when PerceptionRuntimeManager.fusion_enable reaches the expression. | active.insert |
| 296 | 0, | Statement / continuation | Contributes 0, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.fusion_enable; effects depend on adjacent lines. | Enclosing construct |
| 297 | "object_detection", | Statement / continuation | Contributes "object_detection", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.fusion_enable; effects depend on adjacent lines. | Enclosing construct |
| 298 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 299 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 300 | if function_name not in active: | Conditional | Checks function_name not in active. | Only the matching branch executes in PerceptionRuntimeManager.fusion_enable. | Branch body |
| 301 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 302 | active.append( | Function or method call | Applies active.append to function_name. | Runs when PerceptionRuntimeManager.fusion_enable reaches the expression. | active.append |
| 303 | function_name | Statement / continuation | Contributes function_name to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.fusion_enable; effects depend on adjacent lines. | Enclosing construct |
| 304 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 305 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 306 | self.set_active_functions( | Function or method call | Applies self.set_active_functions to active. | Runs when PerceptionRuntimeManager.fusion_enable reaches the expression. | self.set_active_functions |
| 307 | active | Statement / continuation | Contributes active to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.fusion_enable; effects depend on adjacent lines. | Enclosing construct |
| 308 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 309 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 310 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 311 | def fusion_disable( | Function definition | Binds fusion_disable with arguments self, function_name: str . | Defines the callable during module or class initialization; body runs on invocation. | fusion_disable |
| 312 | self, | Statement / continuation | Contributes self, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.fusion_disable; effects depend on adjacent lines. | Enclosing construct |
| 313 | function_name: str, | Statement / continuation | Contributes function_name: str, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.fusion_disable; effects depend on adjacent lines. | Enclosing construct |
| 314 | ) -&gt; None: | Statement / continuation | Contributes ) -&gt; None: to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.fusion_disable; effects depend on adjacent lines. | Enclosing construct |
| 315 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 316 | active = ( | Assignment / annotation | Updates active from self.get_active_functions(). | Evaluated in PerceptionRuntimeManager.fusion_disable; state changes may affect later calls. | active |
| 317 | self.get_active_functions() | Function or method call | Applies self.get_active_functions to the configured arguments. | Runs when PerceptionRuntimeManager.fusion_disable reaches the expression. | self.get_active_functions |
| 318 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 319 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 320 | active = [ | Assignment / annotation | Updates active from [item for item in active if item != function_name]. | Evaluated in PerceptionRuntimeManager.fusion_disable; state changes may affect later calls. | active |
| 321 | item | Statement / continuation | Contributes item to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.fusion_disable; effects depend on adjacent lines. | Enclosing construct |
| 322 | for item in active | Statement / continuation | Contributes for item in active to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.fusion_disable; effects depend on adjacent lines. | Enclosing construct |
| 323 | if item != function_name | Statement / continuation | Contributes if item != function_name to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.fusion_disable; effects depend on adjacent lines. | Enclosing construct |
| 324 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 325 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 326 | if ( | Conditional | Checks 'object_detection' not in active. | Only the matching branch executes in PerceptionRuntimeManager.fusion_disable. | Branch body |
| 327 | "object_detection" | Statement / continuation | Contributes "object_detection" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.fusion_disable; effects depend on adjacent lines. | Enclosing construct |
| 328 | not in active | Statement / continuation | Contributes not in active to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.fusion_disable; effects depend on adjacent lines. | Enclosing construct |
| 329 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.fusion_disable; effects depend on adjacent lines. | Enclosing construct |
| 330 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 331 | active.insert( | Function or method call | Applies active.insert to 0, 'object_detection'. | Runs when PerceptionRuntimeManager.fusion_disable reaches the expression. | active.insert |
| 332 | 0, | Statement / continuation | Contributes 0, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.fusion_disable; effects depend on adjacent lines. | Enclosing construct |
| 333 | "object_detection", | Statement / continuation | Contributes "object_detection", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.fusion_disable; effects depend on adjacent lines. | Enclosing construct |
| 334 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 335 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 336 | self.set_active_functions( | Function or method call | Applies self.set_active_functions to active. | Runs when PerceptionRuntimeManager.fusion_disable reaches the expression. | self.set_active_functions |
| 337 | active | Statement / continuation | Contributes active to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.fusion_disable; effects depend on adjacent lines. | Enclosing construct |
| 338 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 339 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 340 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 341 | # -------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 342 | # Segmentation process | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 343 | # -------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 344 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 345 | def segmentation_command( | Function definition | Binds segmentation_command with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | segmentation_command |
| 346 | self, | Statement / continuation | Contributes self, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.segmentation_command; effects depend on adjacent lines. | Enclosing construct |
| 347 | ) -&gt; list[str]: | Statement / continuation | Contributes ) -&gt; list[str]: to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.segmentation_command; effects depend on adjacent lines. | Enclosing construct |
| 348 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 349 | return [ | Return | Exits with ['nice', '-n', str(self.perception_nice), 'env', f'OMP_NUM_THREADS={self.segment_threads}', f'MKL_NUM_THREADS={self.segment_threads}', 'ros2', '…. | Control and any result return to the caller. | Caller |
| 350 | "nice", | Statement / continuation | Contributes "nice", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.segmentation_command; effects depend on adjacent lines. | Enclosing construct |
| 351 | "-n", | Statement / continuation | Contributes "-n", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.segmentation_command; effects depend on adjacent lines. | Enclosing construct |
| 352 | str( | Function or method call | Applies str to self.perception_nice. | Runs when PerceptionRuntimeManager.segmentation_command reaches the expression. | str |
| 353 | self.perception_nice | Statement / continuation | Contributes self.perception_nice to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.segmentation_command; effects depend on adjacent lines. | Enclosing construct |
| 354 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 355 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 356 | "env", | Statement / continuation | Contributes "env", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.segmentation_command; effects depend on adjacent lines. | Enclosing construct |
| 357 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 358 | ( | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 359 | "OMP_NUM_THREADS=" | Statement / continuation | Contributes "OMP_NUM_THREADS=" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.segmentation_command; effects depend on adjacent lines. | Enclosing construct |
| 360 | f"{self.segment_threads}" | Statement / continuation | Contributes f"{self.segment_threads}" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.segmentation_command; effects depend on adjacent lines. | Enclosing construct |
| 361 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 362 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 363 | ( | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 364 | "MKL_NUM_THREADS=" | Statement / continuation | Contributes "MKL_NUM_THREADS=" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.segmentation_command; effects depend on adjacent lines. | Enclosing construct |
| 365 | f"{self.segment_threads}" | Statement / continuation | Contributes f"{self.segment_threads}" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.segmentation_command; effects depend on adjacent lines. | Enclosing construct |
| 366 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 367 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 368 | "ros2", | Statement / continuation | Contributes "ros2", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.segmentation_command; effects depend on adjacent lines. | Enclosing construct |
| 369 | "run", | Statement / continuation | Contributes "run", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.segmentation_command; effects depend on adjacent lines. | Enclosing construct |
| 370 | "booster_t2_perception", | Statement / continuation | Contributes "booster_t2_perception", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.segmentation_command; effects depend on adjacent lines. | Enclosing construct |
| 371 | "yolo_segmentation_node", | Statement / continuation | Contributes "yolo_segmentation_node", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.segmentation_command; effects depend on adjacent lines. | Enclosing construct |
| 372 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 373 | "--ros-args", | Statement / continuation | Contributes "--ros-args", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.segmentation_command; effects depend on adjacent lines. | Enclosing construct |
| 374 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 375 | "-p", | Statement / continuation | Contributes "-p", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.segmentation_command; effects depend on adjacent lines. | Enclosing construct |
| 376 | ( | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 377 | "model_path:=" | Statement / continuation | Contributes "model_path:=" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.segmentation_command; effects depend on adjacent lines. | Enclosing construct |
| 378 | f"{self.segment_model}" | Statement / continuation | Contributes f"{self.segment_model}" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.segmentation_command; effects depend on adjacent lines. | Enclosing construct |
| 379 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 380 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 381 | "-p", | Statement / continuation | Contributes "-p", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.segmentation_command; effects depend on adjacent lines. | Enclosing construct |
| 382 | "device:=cpu", | Statement / continuation | Contributes "device:=cpu", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.segmentation_command; effects depend on adjacent lines. | Enclosing construct |
| 383 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 384 | "-p", | Statement / continuation | Contributes "-p", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.segmentation_command; effects depend on adjacent lines. | Enclosing construct |
| 385 | "max_fps:=2.0", | Statement / continuation | Contributes "max_fps:=2.0", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.segmentation_command; effects depend on adjacent lines. | Enclosing construct |
| 386 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 387 | "-p", | Statement / continuation | Contributes "-p", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.segmentation_command; effects depend on adjacent lines. | Enclosing construct |
| 388 | "process_every_n_frames:=5", | Statement / continuation | Contributes "process_every_n_frames:=5", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.segmentation_command; effects depend on adjacent lines. | Enclosing construct |
| 389 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 390 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 391 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 392 | def owned_process_running( | Function definition | Binds owned_process_running with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | owned_process_running |
| 393 | self, | Statement / continuation | Contributes self, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.owned_process_running; effects depend on adjacent lines. | Enclosing construct |
| 394 | ) -&gt; bool: | Statement / continuation | Contributes ) -&gt; bool: to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.owned_process_running; effects depend on adjacent lines. | Enclosing construct |
| 395 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 396 | process = ( | Assignment / annotation | Updates process from self.segment_process. | Evaluated in PerceptionRuntimeManager.owned_process_running; state changes may affect later calls. | process |
| 397 | self.segment_process | Statement / continuation | Contributes self.segment_process to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.owned_process_running; effects depend on adjacent lines. | Enclosing construct |
| 398 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 399 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 400 | return ( | Return | Exits with process is not None and process.poll() is None. | Control and any result return to the caller. | Caller |
| 401 | process is not None | Statement / continuation | Contributes process is not None to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.owned_process_running; effects depend on adjacent lines. | Enclosing construct |
| 402 | and | Statement / continuation | Contributes and to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.owned_process_running; effects depend on adjacent lines. | Enclosing construct |
| 403 | process.poll() is None | Function or method call | Applies process.poll to the configured arguments. | Runs when PerceptionRuntimeManager.owned_process_running reaches the expression. | process.poll |
| 404 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 405 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 406 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 407 | def start_owned_segmentation( | Function definition | Binds start_owned_segmentation with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | start_owned_segmentation |
| 408 | self, | Statement / continuation | Contributes self, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.start_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 409 | ) -&gt; tuple[bool, str]: | Statement / continuation | Contributes ) -&gt; tuple[bool, str]: to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.start_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 410 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 411 | if not self.segment_model.is_file(): | Conditional | Checks not self.segment_model.is_file(). | Only the matching branch executes in PerceptionRuntimeManager.start_owned_segmentation. | Branch body |
| 412 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 413 | return ( | Return | Exits with (False, f'segmentation model not found: {self.segment_model}'). | Control and any result return to the caller. | Caller |
| 414 | False, | Statement / continuation | Contributes False, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.start_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 415 | "segmentation model not found: " | Statement / continuation | Contributes "segmentation model not found: " to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.start_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 416 | f"{self.segment_model}", | Statement / continuation | Contributes f"{self.segment_model}", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.start_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 417 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 418 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 419 | if self.node_running( | Conditional | Checks self.node_running(self.SEGMENTATION_NODE). | Only the matching branch executes in PerceptionRuntimeManager.start_owned_segmentation. | Branch body |
| 420 | self.SEGMENTATION_NODE | Statement / continuation | Contributes self.SEGMENTATION_NODE to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.start_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 421 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.start_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 422 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 423 | if self.owned_process_running(): | Conditional | Checks self.owned_process_running(). | Only the matching branch executes in PerceptionRuntimeManager.start_owned_segmentation. | Branch body |
| 424 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 425 | return ( | Return | Exits with (True, 'segmentation already RUNNING_OWNED'). | Control and any result return to the caller. | Caller |
| 426 | True, | Statement / continuation | Contributes True, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.start_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 427 | "segmentation already " | Statement / continuation | Contributes "segmentation already " to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.start_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 428 | "RUNNING_OWNED", | Statement / continuation | Contributes "RUNNING_OWNED", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.start_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 429 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 430 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 431 | return ( | Return | Exits with (False, 'segmentation is already RUNNING_EXTERNAL; manager will not take ownership'). | Control and any result return to the caller. | Caller |
| 432 | False, | Statement / continuation | Contributes False, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.start_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 433 | "segmentation is already " | Statement / continuation | Contributes "segmentation is already " to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.start_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 434 | "RUNNING_EXTERNAL; manager " | Statement / continuation | Contributes "RUNNING_EXTERNAL; manager " to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.start_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 435 | "will not take ownership", | Statement / continuation | Contributes "will not take ownership", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.start_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 436 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 437 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 438 | log_path = ( | Assignment / annotation | Updates log_path from self.log_dir / 'dashboard_yolo_segmentation.log'. | Evaluated in PerceptionRuntimeManager.start_owned_segmentation; state changes may affect later calls. | log_path |
| 439 | self.log_dir / | Statement / continuation | Contributes self.log_dir / to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.start_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 440 | "dashboard_yolo_segmentation.log" | Statement / continuation | Contributes "dashboard_yolo_segmentation.log" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.start_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 441 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 442 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 443 | self.segment_log_handle = open( | Assignment / annotation | Updates self.segment_log_handle from open(log_path, 'a', encoding='utf-8', buffering=1). | Evaluated in PerceptionRuntimeManager.start_owned_segmentation; state changes may affect later calls. | self.segment_log_handle |
| 444 | log_path, | Statement / continuation | Contributes log_path, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.start_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 445 | "a", | Statement / continuation | Contributes "a", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.start_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 446 | encoding="utf-8", | Statement / continuation | Contributes encoding="utf-8", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.start_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 447 | buffering=1, | Statement / continuation | Contributes buffering=1, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.start_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 448 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 449 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 450 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.start_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 451 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 452 | self.segment_process = ( | Assignment / annotation | Updates self.segment_process from subprocess.Popen(self.segmentation_command(), env=os.environ.copy(), stdout=self.segment_log_handle, stderr=subprocess.STDOUT, start_new_session=True). | Evaluated in PerceptionRuntimeManager.start_owned_segmentation; state changes may affect later calls. | self.segment_process |
| 453 | subprocess.Popen( | API call | Invokes subprocess.Popen with the resolved arguments. | self.segmentation_command(), env=os.environ.copy(), stdout=self.segment_log_handle, stderr=subprocess.STDOUT, start_new_session=True. Runs in PerceptionRuntimeManager.start_owned_segmentation. | subprocess.Popen |
| 454 | self.segmentation_command(), | Function or method call | Applies self.segmentation_command to the configured arguments. | Runs when PerceptionRuntimeManager.start_owned_segmentation reaches the expression. | self.segmentation_command |
| 455 | env=os.environ.copy(), | Function or method call | Applies os.environ.copy to the configured arguments. | Runs when PerceptionRuntimeManager.start_owned_segmentation reaches the expression. | os.environ.copy |
| 456 | stdout=( | Statement / continuation | Contributes stdout=( to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.start_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 457 | self.segment_log_handle | Statement / continuation | Contributes self.segment_log_handle to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.start_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 458 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 459 | stderr=( | Statement / continuation | Contributes stderr=( to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.start_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 460 | subprocess.STDOUT | Statement / continuation | Contributes subprocess.STDOUT to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.start_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 461 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 462 | start_new_session=True, | Statement / continuation | Contributes start_new_session=True, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.start_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 463 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 464 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 465 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 466 | except Exception as exc: | Statement / continuation | Contributes except Exception as exc: to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.start_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 467 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 468 | self.segment_process = None | Assignment / annotation | Updates self.segment_process from None. | Evaluated in PerceptionRuntimeManager.start_owned_segmentation; state changes may affect later calls. | self.segment_process |
| 469 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 470 | if ( | Conditional | Checks self.segment_log_handle is not None. | Only the matching branch executes in PerceptionRuntimeManager.start_owned_segmentation. | Branch body |
| 471 | self.segment_log_handle | Statement / continuation | Contributes self.segment_log_handle to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.start_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 472 | is not None | Statement / continuation | Contributes is not None to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.start_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 473 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.start_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 474 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 475 | self.segment_log_handle.close() | Function or method call | Applies self.segment_log_handle.close to the configured arguments. | Runs when PerceptionRuntimeManager.start_owned_segmentation reaches the expression. | self.segment_log_handle.close |
| 476 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 477 | self.segment_log_handle = None | Assignment / annotation | Updates self.segment_log_handle from None. | Evaluated in PerceptionRuntimeManager.start_owned_segmentation; state changes may affect later calls. | self.segment_log_handle |
| 478 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 479 | return ( | Return | Exits with (False, f'start failed: {exc}'). | Control and any result return to the caller. | Caller |
| 480 | False, | Statement / continuation | Contributes False, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.start_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 481 | f"start failed: {exc}", | Statement / continuation | Contributes f"start failed: {exc}", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.start_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 482 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 483 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 484 | process = ( | Assignment / annotation | Updates process from self.segment_process. | Evaluated in PerceptionRuntimeManager.start_owned_segmentation; state changes may affect later calls. | process |
| 485 | self.segment_process | Statement / continuation | Contributes self.segment_process to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.start_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 486 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 487 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 488 | if process is None: | Conditional | Checks process is None. | Only the matching branch executes in PerceptionRuntimeManager.start_owned_segmentation. | Branch body |
| 489 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 490 | return ( | Return | Exits with (False, 'internal process start failure'). | Control and any result return to the caller. | Caller |
| 491 | False, | Statement / continuation | Contributes False, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.start_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 492 | "internal process start failure", | Statement / continuation | Contributes "internal process start failure", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.start_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 493 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 494 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 495 | if not self.wait_for_node( | Conditional | Checks not self.wait_for_node(self.SEGMENTATION_NODE, True, 20.0). | Only the matching branch executes in PerceptionRuntimeManager.start_owned_segmentation. | Branch body |
| 496 | self.SEGMENTATION_NODE, | Statement / continuation | Contributes self.SEGMENTATION_NODE, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.start_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 497 | True, | Statement / continuation | Contributes True, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.start_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 498 | 20.0, | Statement / continuation | Contributes 20.0, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.start_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 499 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.start_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 500 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 501 | return ( | Return | Exits with (False, 'process started but /yolo_segmentation_node was not discovered'). | Control and any result return to the caller. | Caller |
| 502 | False, | Statement / continuation | Contributes False, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.start_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 503 | "process started but " | Statement / continuation | Contributes "process started but " to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.start_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 504 | "/yolo_segmentation_node " | Statement / continuation | Contributes "/yolo_segmentation_node " to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.start_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 505 | "was not discovered", | Statement / continuation | Contributes "was not discovered", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.start_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 506 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 507 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 508 | return ( | Return | Exits with (True, f'segmentation RUNNING_OWNED pid={process.pid} pgid={process.pid}'). | Control and any result return to the caller. | Caller |
| 509 | True, | Statement / continuation | Contributes True, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.start_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 510 | ( | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 511 | "segmentation RUNNING_OWNED " | Statement / continuation | Contributes "segmentation RUNNING_OWNED " to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.start_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 512 | f"pid={process.pid} " | Statement / continuation | Contributes f"pid={process.pid} " to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.start_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 513 | f"pgid={process.pid}" | Statement / continuation | Contributes f"pgid={process.pid}" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.start_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 514 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 515 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 516 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 517 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 518 | def stop_owned_segmentation( | Function definition | Binds stop_owned_segmentation with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | stop_owned_segmentation |
| 519 | self, | Statement / continuation | Contributes self, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.stop_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 520 | ) -&gt; tuple[bool, str]: | Statement / continuation | Contributes ) -&gt; tuple[bool, str]: to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.stop_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 521 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 522 | process = ( | Assignment / annotation | Updates process from self.segment_process. | Evaluated in PerceptionRuntimeManager.stop_owned_segmentation; state changes may affect later calls. | process |
| 523 | self.segment_process | Statement / continuation | Contributes self.segment_process to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.stop_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 524 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 525 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 526 | if process is None: | Conditional | Checks process is None. | Only the matching branch executes in PerceptionRuntimeManager.stop_owned_segmentation. | Branch body |
| 527 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 528 | if self.node_running( | Conditional | Checks self.node_running(self.SEGMENTATION_NODE). | Only the matching branch executes in PerceptionRuntimeManager.stop_owned_segmentation. | Branch body |
| 529 | self.SEGMENTATION_NODE | Statement / continuation | Contributes self.SEGMENTATION_NODE to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.stop_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 530 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.stop_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 531 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 532 | return ( | Return | Exits with (False, 'segmentation is RUNNING_EXTERNAL; manager refuses to kill an unowned process'). | Control and any result return to the caller. | Caller |
| 533 | False, | Statement / continuation | Contributes False, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.stop_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 534 | "segmentation is " | Statement / continuation | Contributes "segmentation is " to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.stop_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 535 | "RUNNING_EXTERNAL; " | Statement / continuation | Contributes "RUNNING_EXTERNAL; " to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.stop_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 536 | "manager refuses to kill " | Statement / continuation | Contributes "manager refuses to kill " to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.stop_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 537 | "an unowned process", | Statement / continuation | Contributes "an unowned process", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.stop_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 538 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 539 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 540 | return ( | Return | Exits with (True, 'segmentation already STOPPED'). | Control and any result return to the caller. | Caller |
| 541 | True, | Statement / continuation | Contributes True, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.stop_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 542 | "segmentation already STOPPED", | Statement / continuation | Contributes "segmentation already STOPPED", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.stop_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 543 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 544 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 545 | if process.poll() is not None: | Conditional | Checks process.poll() is not None. | Only the matching branch executes in PerceptionRuntimeManager.stop_owned_segmentation. | Branch body |
| 546 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 547 | self.segment_process = None | Assignment / annotation | Updates self.segment_process from None. | Evaluated in PerceptionRuntimeManager.stop_owned_segmentation; state changes may affect later calls. | self.segment_process |
| 548 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 549 | return ( | Return | Exits with (True, 'segmentation already STOPPED'). | Control and any result return to the caller. | Caller |
| 550 | True, | Statement / continuation | Contributes True, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.stop_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 551 | "segmentation already STOPPED", | Statement / continuation | Contributes "segmentation already STOPPED", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.stop_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 552 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 553 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 554 | pgid = process.pid | Assignment / annotation | Updates pgid from process.pid. | Evaluated in PerceptionRuntimeManager.stop_owned_segmentation; state changes may affect later calls. | pgid |
| 555 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 556 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.stop_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 557 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 558 | os.killpg( | Function or method call | Applies os.killpg to pgid, signal.SIGINT. | Runs when PerceptionRuntimeManager.stop_owned_segmentation reaches the expression. | os.killpg |
| 559 | pgid, | Statement / continuation | Contributes pgid, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.stop_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 560 | signal.SIGINT, | Statement / continuation | Contributes signal.SIGINT, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.stop_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 561 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 562 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 563 | except ProcessLookupError: | Statement / continuation | Contributes except ProcessLookupError: to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.stop_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 564 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 565 | pass | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 566 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 567 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.stop_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 568 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 569 | process.wait( | Function or method call | Applies process.wait to the configured arguments. | Runs when PerceptionRuntimeManager.stop_owned_segmentation reaches the expression. | process.wait |
| 570 | timeout=5.0 | Statement / continuation | Contributes timeout=5.0 to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.stop_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 571 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 572 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 573 | except subprocess.TimeoutExpired: | Statement / continuation | Contributes except subprocess.TimeoutExpired: to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.stop_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 574 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 575 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.stop_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 576 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 577 | os.killpg( | Function or method call | Applies os.killpg to pgid, signal.SIGTERM. | Runs when PerceptionRuntimeManager.stop_owned_segmentation reaches the expression. | os.killpg |
| 578 | pgid, | Statement / continuation | Contributes pgid, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.stop_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 579 | signal.SIGTERM, | Statement / continuation | Contributes signal.SIGTERM, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.stop_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 580 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 581 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 582 | except ProcessLookupError: | Statement / continuation | Contributes except ProcessLookupError: to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.stop_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 583 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 584 | pass | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 585 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 586 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.stop_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 587 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 588 | process.wait( | Function or method call | Applies process.wait to the configured arguments. | Runs when PerceptionRuntimeManager.stop_owned_segmentation reaches the expression. | process.wait |
| 589 | timeout=3.0 | Statement / continuation | Contributes timeout=3.0 to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.stop_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 590 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 591 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 592 | except subprocess.TimeoutExpired: | Statement / continuation | Contributes except subprocess.TimeoutExpired: to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.stop_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 593 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 594 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.stop_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 595 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 596 | os.killpg( | Function or method call | Applies os.killpg to pgid, signal.SIGKILL. | Runs when PerceptionRuntimeManager.stop_owned_segmentation reaches the expression. | os.killpg |
| 597 | pgid, | Statement / continuation | Contributes pgid, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.stop_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 598 | signal.SIGKILL, | Statement / continuation | Contributes signal.SIGKILL, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.stop_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 599 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 600 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 601 | except ProcessLookupError: | Statement / continuation | Contributes except ProcessLookupError: to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.stop_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 602 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 603 | pass | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 604 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 605 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.stop_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 606 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 607 | process.wait( | Function or method call | Applies process.wait to the configured arguments. | Runs when PerceptionRuntimeManager.stop_owned_segmentation reaches the expression. | process.wait |
| 608 | timeout=2.0 | Statement / continuation | Contributes timeout=2.0 to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.stop_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 609 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 610 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 611 | except subprocess.TimeoutExpired: | Statement / continuation | Contributes except subprocess.TimeoutExpired: to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.stop_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 612 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 613 | pass | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 614 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 615 | self.segment_process = None | Assignment / annotation | Updates self.segment_process from None. | Evaluated in PerceptionRuntimeManager.stop_owned_segmentation; state changes may affect later calls. | self.segment_process |
| 616 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 617 | if ( | Conditional | Checks self.segment_log_handle is not None. | Only the matching branch executes in PerceptionRuntimeManager.stop_owned_segmentation. | Branch body |
| 618 | self.segment_log_handle | Statement / continuation | Contributes self.segment_log_handle to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.stop_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 619 | is not None | Statement / continuation | Contributes is not None to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.stop_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 620 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.stop_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 621 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 622 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.stop_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 623 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 624 | self.segment_log_handle.close() | Function or method call | Applies self.segment_log_handle.close to the configured arguments. | Runs when PerceptionRuntimeManager.stop_owned_segmentation reaches the expression. | self.segment_log_handle.close |
| 625 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 626 | except Exception: | Statement / continuation | Contributes except Exception: to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.stop_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 627 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 628 | pass | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 629 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 630 | self.segment_log_handle = None | Assignment / annotation | Updates self.segment_log_handle from None. | Evaluated in PerceptionRuntimeManager.stop_owned_segmentation; state changes may affect later calls. | self.segment_log_handle |
| 631 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 632 | stopped = self.wait_for_node( | Assignment / annotation | Updates stopped from self.wait_for_node(self.SEGMENTATION_NODE, False, 5.0). | Evaluated in PerceptionRuntimeManager.stop_owned_segmentation; state changes may affect later calls. | stopped |
| 633 | self.SEGMENTATION_NODE, | Statement / continuation | Contributes self.SEGMENTATION_NODE, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.stop_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 634 | False, | Statement / continuation | Contributes False, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.stop_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 635 | 5.0, | Statement / continuation | Contributes 5.0, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.stop_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 636 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 637 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 638 | if not stopped: | Conditional | Checks not stopped. | Only the matching branch executes in PerceptionRuntimeManager.stop_owned_segmentation. | Branch body |
| 639 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 640 | return ( | Return | Exits with (False, 'owned process stopped but ROS node still appears in graph'). | Control and any result return to the caller. | Caller |
| 641 | False, | Statement / continuation | Contributes False, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.stop_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 642 | "owned process stopped but ROS " | Statement / continuation | Contributes "owned process stopped but ROS " to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.stop_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 643 | "node still appears in graph", | Statement / continuation | Contributes "node still appears in graph", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.stop_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 644 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 645 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 646 | return ( | Return | Exits with (True, 'segmentation STOPPED'). | Control and any result return to the caller. | Caller |
| 647 | True, | Statement / continuation | Contributes True, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.stop_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 648 | "segmentation STOPPED", | Statement / continuation | Contributes "segmentation STOPPED", to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.stop_owned_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 649 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 650 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 651 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 652 | # -------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 653 | # Services | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 654 | # -------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 655 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 656 | def start_segmentation( | Function definition | Binds start_segmentation with arguments self, request, response . | Defines the callable during module or class initialization; body runs on invocation. | start_segmentation |
| 657 | self, | Statement / continuation | Contributes self, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.start_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 658 | request, | Statement / continuation | Contributes request, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.start_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 659 | response, | Statement / continuation | Contributes response, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.start_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 660 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.start_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 661 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 662 | del request | Statement / continuation | Contributes del request to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.start_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 663 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 664 | success, message = ( | Assignment / annotation | Updates (success, message) from self.start_owned_segmentation(). | Evaluated in PerceptionRuntimeManager.start_segmentation; state changes may affect later calls. | (success, message) |
| 665 | self.start_owned_segmentation() | Function or method call | Applies self.start_owned_segmentation to the configured arguments. | Runs when PerceptionRuntimeManager.start_segmentation reaches the expression. | self.start_owned_segmentation |
| 666 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 667 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 668 | if not success: | Conditional | Checks not success. | Only the matching branch executes in PerceptionRuntimeManager.start_segmentation. | Branch body |
| 669 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 670 | response.success = False | Assignment / annotation | Updates response.success from False. | Evaluated in PerceptionRuntimeManager.start_segmentation; state changes may affect later calls. | response.success |
| 671 | response.message = message | Assignment / annotation | Updates response.message from message. | Evaluated in PerceptionRuntimeManager.start_segmentation; state changes may affect later calls. | response.message |
| 672 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 673 | return response | Return | Exits with response. | Control and any result return to the caller. | Caller |
| 674 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 675 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.start_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 676 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 677 | self.fusion_enable( | Function or method call | Applies self.fusion_enable to 'segmentation'. | Runs when PerceptionRuntimeManager.start_segmentation reaches the expression. | self.fusion_enable |
| 678 | "segmentation" | Statement / continuation | Contributes "segmentation" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.start_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 679 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 680 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 681 | except Exception as exc: | Statement / continuation | Contributes except Exception as exc: to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.start_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 682 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 683 | self.stop_owned_segmentation() | Function or method call | Applies self.stop_owned_segmentation to the configured arguments. | Runs when PerceptionRuntimeManager.start_segmentation reaches the expression. | self.stop_owned_segmentation |
| 684 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 685 | response.success = False | Assignment / annotation | Updates response.success from False. | Evaluated in PerceptionRuntimeManager.start_segmentation; state changes may affect later calls. | response.success |
| 686 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 687 | response.message = ( | Assignment / annotation | Updates response.message from f'segmentation started but fusion enable failed; segmentation stopped again: {exc}'. | Evaluated in PerceptionRuntimeManager.start_segmentation; state changes may affect later calls. | response.message |
| 688 | "segmentation started but " | Statement / continuation | Contributes "segmentation started but " to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.start_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 689 | "fusion enable failed; " | Statement / continuation | Contributes "fusion enable failed; " to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.start_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 690 | "segmentation stopped again: " | Statement / continuation | Contributes "segmentation stopped again: " to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.start_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 691 | f"{exc}" | Statement / continuation | Contributes f"{exc}" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.start_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 692 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 693 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 694 | return response | Return | Exits with response. | Control and any result return to the caller. | Caller |
| 695 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 696 | response.success = True | Assignment / annotation | Updates response.success from True. | Evaluated in PerceptionRuntimeManager.start_segmentation; state changes may affect later calls. | response.success |
| 697 | response.message = ( | Assignment / annotation | Updates response.message from message + '; fusion=ENABLED'. | Evaluated in PerceptionRuntimeManager.start_segmentation; state changes may affect later calls. | response.message |
| 698 | message | Statement / continuation | Contributes message to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.start_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 699 | + | Statement / continuation | Contributes + to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.start_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 700 | "; fusion=ENABLED" | Statement / continuation | Contributes "; fusion=ENABLED" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.start_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 701 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 702 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 703 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to response.message. | Runs when PerceptionRuntimeManager.start_segmentation reaches the expression. | self.get_logger().info |
| 704 | response.message | Statement / continuation | Contributes response.message to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.start_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 705 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 706 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 707 | return response | Return | Exits with response. | Control and any result return to the caller. | Caller |
| 708 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 709 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 710 | def stop_segmentation( | Function definition | Binds stop_segmentation with arguments self, request, response . | Defines the callable during module or class initialization; body runs on invocation. | stop_segmentation |
| 711 | self, | Statement / continuation | Contributes self, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.stop_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 712 | request, | Statement / continuation | Contributes request, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.stop_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 713 | response, | Statement / continuation | Contributes response, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.stop_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 714 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.stop_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 715 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 716 | del request | Statement / continuation | Contributes del request to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.stop_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 717 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 718 | # | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 719 | # Remove the overlay/result from fusion BEFORE | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 720 | # stopping its producer. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 721 | # | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 722 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.stop_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 723 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 724 | self.fusion_disable( | Function or method call | Applies self.fusion_disable to 'segmentation'. | Runs when PerceptionRuntimeManager.stop_segmentation reaches the expression. | self.fusion_disable |
| 725 | "segmentation" | Statement / continuation | Contributes "segmentation" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.stop_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 726 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 727 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 728 | except Exception as exc: | Statement / continuation | Contributes except Exception as exc: to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.stop_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 729 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 730 | response.success = False | Assignment / annotation | Updates response.success from False. | Evaluated in PerceptionRuntimeManager.stop_segmentation; state changes may affect later calls. | response.success |
| 731 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 732 | response.message = ( | Assignment / annotation | Updates response.message from f'refusing to stop segmentation because fusion could not first be disabled: {exc}'. | Evaluated in PerceptionRuntimeManager.stop_segmentation; state changes may affect later calls. | response.message |
| 733 | "refusing to stop segmentation " | Statement / continuation | Contributes "refusing to stop segmentation " to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.stop_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 734 | "because fusion could not first " | Statement / continuation | Contributes "because fusion could not first " to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.stop_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 735 | f"be disabled: {exc}" | Statement / continuation | Contributes f"be disabled: {exc}" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.stop_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 736 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 737 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 738 | return response | Return | Exits with response. | Control and any result return to the caller. | Caller |
| 739 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 740 | success, message = ( | Assignment / annotation | Updates (success, message) from self.stop_owned_segmentation(). | Evaluated in PerceptionRuntimeManager.stop_segmentation; state changes may affect later calls. | (success, message) |
| 741 | self.stop_owned_segmentation() | Function or method call | Applies self.stop_owned_segmentation to the configured arguments. | Runs when PerceptionRuntimeManager.stop_segmentation reaches the expression. | self.stop_owned_segmentation |
| 742 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 743 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 744 | response.success = success | Assignment / annotation | Updates response.success from success. | Evaluated in PerceptionRuntimeManager.stop_segmentation; state changes may affect later calls. | response.success |
| 745 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 746 | response.message = ( | Assignment / annotation | Updates response.message from message + '; fusion=DISABLED'. | Evaluated in PerceptionRuntimeManager.stop_segmentation; state changes may affect later calls. | response.message |
| 747 | message | Statement / continuation | Contributes message to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.stop_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 748 | + | Statement / continuation | Contributes + to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.stop_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 749 | "; fusion=DISABLED" | Statement / continuation | Contributes "; fusion=DISABLED" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.stop_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 750 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 751 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 752 | if success: | Conditional | Checks success. | Only the matching branch executes in PerceptionRuntimeManager.stop_segmentation. | Branch body |
| 753 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 754 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to response.message. | Runs when PerceptionRuntimeManager.stop_segmentation reaches the expression. | self.get_logger().info |
| 755 | response.message | Statement / continuation | Contributes response.message to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.stop_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 756 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 757 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 758 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.stop_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 759 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 760 | self.get_logger().warning( | Function or method call | Applies self.get_logger().warning to response.message. | Runs when PerceptionRuntimeManager.stop_segmentation reaches the expression. | self.get_logger().warning |
| 761 | response.message | Statement / continuation | Contributes response.message to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.stop_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 762 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 763 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 764 | return response | Return | Exits with response. | Control and any result return to the caller. | Caller |
| 765 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 766 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 767 | def status_segmentation( | Function definition | Binds status_segmentation with arguments self, request, response . | Defines the callable during module or class initialization; body runs on invocation. | status_segmentation |
| 768 | self, | Statement / continuation | Contributes self, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.status_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 769 | request, | Statement / continuation | Contributes request, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.status_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 770 | response, | Statement / continuation | Contributes response, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.status_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 771 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.status_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 772 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 773 | del request | Statement / continuation | Contributes del request to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.status_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 774 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 775 | node_running = ( | Assignment / annotation | Updates node_running from self.node_running(self.SEGMENTATION_NODE). | Evaluated in PerceptionRuntimeManager.status_segmentation; state changes may affect later calls. | node_running |
| 776 | self.node_running( | Function or method call | Applies self.node_running to self.SEGMENTATION_NODE. | Runs when PerceptionRuntimeManager.status_segmentation reaches the expression. | self.node_running |
| 777 | self.SEGMENTATION_NODE | Statement / continuation | Contributes self.SEGMENTATION_NODE to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.status_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 778 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 779 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 780 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 781 | owned = ( | Assignment / annotation | Updates owned from self.owned_process_running(). | Evaluated in PerceptionRuntimeManager.status_segmentation; state changes may affect later calls. | owned |
| 782 | self.owned_process_running() | Function or method call | Applies self.owned_process_running to the configured arguments. | Runs when PerceptionRuntimeManager.status_segmentation reaches the expression. | self.owned_process_running |
| 783 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 784 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 785 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.status_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 786 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 787 | active = ( | Assignment / annotation | Updates active from self.get_active_functions(). | Evaluated in PerceptionRuntimeManager.status_segmentation; state changes may affect later calls. | active |
| 788 | self.get_active_functions() | Function or method call | Applies self.get_active_functions to the configured arguments. | Runs when PerceptionRuntimeManager.status_segmentation reaches the expression. | self.get_active_functions |
| 789 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 790 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 791 | in_fusion = ( | Assignment / annotation | Updates in_fusion from 'segmentation' in active. | Evaluated in PerceptionRuntimeManager.status_segmentation; state changes may affect later calls. | in_fusion |
| 792 | "segmentation" | Statement / continuation | Contributes "segmentation" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.status_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 793 | in active | Statement / continuation | Contributes in active to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.status_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 794 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 795 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 796 | except Exception: | Statement / continuation | Contributes except Exception: to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.status_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 797 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 798 | in_fusion = False | Assignment / annotation | Updates in_fusion from False. | Evaluated in PerceptionRuntimeManager.status_segmentation; state changes may affect later calls. | in_fusion |
| 799 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 800 | if node_running and owned: | Conditional | Checks node_running and owned. | Only the matching branch executes in PerceptionRuntimeManager.status_segmentation. | Branch body |
| 801 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 802 | state = "RUNNING_OWNED" | Assignment / annotation | Updates state from 'RUNNING_OWNED'. | Evaluated in PerceptionRuntimeManager.status_segmentation; state changes may affect later calls. | state |
| 803 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 804 | elif node_running: | Conditional | Checks node_running. | Only the matching branch executes in PerceptionRuntimeManager.status_segmentation. | Branch body |
| 805 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 806 | state = "RUNNING_EXTERNAL" | Assignment / annotation | Updates state from 'RUNNING_EXTERNAL'. | Evaluated in PerceptionRuntimeManager.status_segmentation; state changes may affect later calls. | state |
| 807 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 808 | else: | Statement / continuation | Contributes else: to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.status_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 809 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 810 | state = "STOPPED" | Assignment / annotation | Updates state from 'STOPPED'. | Evaluated in PerceptionRuntimeManager.status_segmentation; state changes may affect later calls. | state |
| 811 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 812 | response.success = True | Assignment / annotation | Updates response.success from True. | Evaluated in PerceptionRuntimeManager.status_segmentation; state changes may affect later calls. | response.success |
| 813 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 814 | response.message = ( | Assignment / annotation | Updates response.message from f'state={state};fusion_enabled={str(in_fusion).lower()}'. | Evaluated in PerceptionRuntimeManager.status_segmentation; state changes may affect later calls. | response.message |
| 815 | f"state={state};" | Statement / continuation | Contributes f"state={state};" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.status_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 816 | f"fusion_enabled=" | Statement / continuation | Contributes f"fusion_enabled=" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.status_segmentation; effects depend on adjacent lines. | Enclosing construct |
| 817 | f"{str(in_fusion).lower()}" | Function or method call | Applies str(in_fusion).lower to the configured arguments. | Runs when PerceptionRuntimeManager.status_segmentation reaches the expression. | str(in_fusion).lower |
| 818 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 819 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 820 | return response | Return | Exits with response. | Control and any result return to the caller. | Caller |
| 821 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 822 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 823 | # -------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 824 | # Shutdown | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 825 | # -------------------------------------------------------- | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 826 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 827 | def shutdown_owned_children( | Function definition | Binds shutdown_owned_children with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | shutdown_owned_children |
| 828 | self, | Statement / continuation | Contributes self, to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.shutdown_owned_children; effects depend on adjacent lines. | Enclosing construct |
| 829 | ) -&gt; None: | Statement / continuation | Contributes ) -&gt; None: to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.shutdown_owned_children; effects depend on adjacent lines. | Enclosing construct |
| 830 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 831 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.shutdown_owned_children; effects depend on adjacent lines. | Enclosing construct |
| 832 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 833 | self.fusion_disable( | Function or method call | Applies self.fusion_disable to 'segmentation'. | Runs when PerceptionRuntimeManager.shutdown_owned_children reaches the expression. | self.fusion_disable |
| 834 | "segmentation" | Statement / continuation | Contributes "segmentation" to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.shutdown_owned_children; effects depend on adjacent lines. | Enclosing construct |
| 835 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 836 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 837 | except Exception: | Statement / continuation | Contributes except Exception: to the surrounding expression, declaration or configuration. | Interpreted in PerceptionRuntimeManager.shutdown_owned_children; effects depend on adjacent lines. | Enclosing construct |
| 838 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 839 | pass | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 840 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 841 | self.stop_owned_segmentation() | Function or method call | Applies self.stop_owned_segmentation to the configured arguments. | Runs when PerceptionRuntimeManager.shutdown_owned_children reaches the expression. | self.stop_owned_segmentation |
| 842 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 843 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 844 | def main() -&gt; None: | Function definition | Binds main with arguments (none) . | Defines the callable during module or class initialization; body runs on invocation. | main |
| 845 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 846 | rclpy.init() | Function or method call | Applies rclpy.init to the configured arguments. | Runs when main reaches the expression. | rclpy.init |
| 847 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 848 | node = ( | Assignment / annotation | Updates node from PerceptionRuntimeManager(). | Evaluated in main; state changes may affect later calls. | node |
| 849 | PerceptionRuntimeManager() | Function or method call | Applies PerceptionRuntimeManager to the configured arguments. | Runs when main reaches the expression. | PerceptionRuntimeManager |
| 850 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 851 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 852 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 853 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 854 | rclpy.spin( | API call | Invokes rclpy.spin with the resolved arguments. | node. Runs in main. | rclpy.spin |
| 855 | node | Statement / continuation | Contributes node to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 856 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 857 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 858 | except KeyboardInterrupt: | Statement / continuation | Contributes except KeyboardInterrupt: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 859 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 860 | pass | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 861 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 862 | finally: | Statement / continuation | Contributes finally: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 863 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 864 | node.shutdown_owned_children() | Function or method call | Applies node.shutdown_owned_children to the configured arguments. | Runs when main reaches the expression. | node.shutdown_owned_children |
| 865 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 866 | node.destroy_node() | Function or method call | Applies node.destroy_node to the configured arguments. | Runs when main reaches the expression. | node.destroy_node |
| 867 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 868 | if rclpy.ok(): | Conditional | Checks rclpy.ok(). | Only the matching branch executes in main. | Branch body |
| 869 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 870 | rclpy.shutdown() | Function or method call | Applies rclpy.shutdown to the configured arguments. | Runs when main reaches the expression. | rclpy.shutdown |
| 871 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 872 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 873 | if __name__ == "__main__": | Conditional | Checks __name__ == '__main__'. | Only the matching branch executes in module / file scope. | Branch body |
| 874 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 875 | main() | Function or method call | Applies main to the configured arguments. | Runs when module / file scope reaches the expression. | main |

<a id="f-b24ad682384e50"></a>

#### 10.66 Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/save_segmentation_image_once.py

- Package and format booster_t2_perception · python · mode depends on caller. 118 lines.
- Role save segmentation image once — ROS 2 node, interface, configuration or launch support.
- Entry Python import / console entry point if registered.
- References No local static filename match.
- Referenced by No incoming static filename match.
- Definitions SaveSegmentationImageOnce L13, main L105, __init__ L14, image_callback L66.

**Original source with line numbers**

```python
    1  #!/usr/bin/env python3
    2  
    3  import os
    4  
    5  import cv2
    6  
    7  import rclpy
    8  from rclpy.node import Node
    9  
   10  from sensor_msgs.msg import Image
   11  from cv_bridge import CvBridge
   12  
   13  class SaveSegmentationImageOnce(Node):
   14      def __init__(self):
   15          super().__init__("save_segmentation_image_once")
   16  
   17          self.declare_parameter(
   18              "topic_name",
   19              "/perception/segmentation/debug_image"
   20          )
   21  
   22          self.declare_parameter(
   23              "output_path",
   24              "/root/robot_project/debug_outputs/segmentation_debug.jpg"
   25          )
   26  
   27          self.declare_parameter(
   28              "encoding",
   29              "bgr8"
   30          )
   31  
   32          self.topic_name = self.get_parameter(
   33              "topic_name"
   34          ).get_parameter_value().string_value
   35  
   36          self.output_path = self.get_parameter(
   37              "output_path"
   38          ).get_parameter_value().string_value
   39  
   40          self.encoding = self.get_parameter(
   41              "encoding"
   42          ).get_parameter_value().string_value
   43  
   44          self.bridge = CvBridge()
   45          self.saved = False
   46  
   47          self.sub = self.create_subscription(
   48              Image,
   49              self.topic_name,
   50              self.image_callback,
   51              10
   52          )
   53  
   54          self.get_logger().info(
   55              f"Waiting for image topic: {self.topic_name}"
   56          )
   57  
   58          self.get_logger().info(
   59              f"Output path: {self.output_path}"
   60          )
   61  
   62          self.get_logger().info(
   63              f"Encoding: {self.encoding}"
   64          )
   65  
   66      def image_callback(self, msg):
   67          if self.saved:
   68              return
   69  
   70          try:
   71              image = self.bridge.imgmsg_to_cv2(
   72                  msg,
   73                  desired_encoding=self.encoding
   74              )
   75  
   76              os.makedirs(
   77                  os.path.dirname(self.output_path),
   78                  exist_ok=True
   79              )
   80  
   81              ok = cv2.imwrite(
   82                  self.output_path,
   83                  image
   84              )
   85  
   86              if not ok:
   87                  self.get_logger().error(
   88                      f"cv2.imwrite failed: {self.output_path}"
   89                  )
   90                  return
   91  
   92              self.get_logger().info(
   93                  f"Saved image: {self.output_path}"
   94              )
   95  
   96              self.saved = True
   97  
   98              rclpy.shutdown()
   99  
  100          except Exception as e:
  101              self.get_logger().error(
  102                  f"Failed to save image: {str(e)}"
  103              )
  104  
  105  def main(args=None):
  106      rclpy.init(args=args)
  107  
  108      node = SaveSegmentationImageOnce()
  109  
  110      try:
  111          rclpy.spin(node)
  112      except KeyboardInterrupt:
  113          pass
  114  
  115      node.destroy_node()
  116  
  117  if __name__ == "__main__":
  118      main()
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | #!/usr/bin/env python3 | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | import os | Python import | import os | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | import cv2 | Python import | import cv2 | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | import rclpy | Python import | import rclpy | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 | from rclpy.node import Node | Python import | from rclpy.node import Node | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | from sensor_msgs.msg import Image | Python import | from sensor_msgs.msg import Image | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 11 | from cv_bridge import CvBridge | Python import | from cv_bridge import CvBridge | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | class SaveSegmentationImageOnce(Node): | Class definition | Binds SaveSegmentationImageOnce with bases Node. | Class body is evaluated when the definition is reached. | SaveSegmentationImageOnce |
| 14 | def __init__(self): | Function definition | Binds __init__ with arguments self . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 15 | super().__init__("save_segmentation_image_once") | Function or method call | Applies super().__init__ to 'save_segmentation_image_once'. | Runs when SaveSegmentationImageOnce.__init__ reaches the expression. | super().__init__ |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | self.declare_parameter( | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'topic_name', '/perception/segmentation/debug_image'. Runs in SaveSegmentationImageOnce.__init__. | self.declare_parameter |
| 18 | "topic_name", | Statement / continuation | Contributes "topic_name", to the surrounding expression, declaration or configuration. | Interpreted in SaveSegmentationImageOnce.__init__; effects depend on adjacent lines. | Enclosing construct |
| 19 | "/perception/segmentation/debug_image" | Statement / continuation | Contributes "/perception/segmentation/debug_image" to the surrounding expression, declaration or configuration. | Interpreted in SaveSegmentationImageOnce.__init__; effects depend on adjacent lines. | Enclosing construct |
| 20 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 22 | self.declare_parameter( | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'output_path', '/root/robot_project/debug_outputs/segmentation_debug.jpg'. Runs in SaveSegmentationImageOnce.__init__. | self.declare_parameter |
| 23 | "output_path", | Statement / continuation | Contributes "output_path", to the surrounding expression, declaration or configuration. | Interpreted in SaveSegmentationImageOnce.__init__; effects depend on adjacent lines. | Enclosing construct |
| 24 | "/root/robot_project/debug_outputs/segmentation_debug.jpg" | Statement / continuation | Contributes "/root/robot_project/debug_outputs/segmentation_debug.jpg" to the surrounding expression, declaration or configuration. | Interpreted in SaveSegmentationImageOnce.__init__; effects depend on adjacent lines. | Enclosing construct |
| 25 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | self.declare_parameter( | ROS parameter declaration | Declares a typed configuration value that a launch or command-line override can supply. | 'encoding', 'bgr8'. Runs in SaveSegmentationImageOnce.__init__. | self.declare_parameter |
| 28 | "encoding", | Statement / continuation | Contributes "encoding", to the surrounding expression, declaration or configuration. | Interpreted in SaveSegmentationImageOnce.__init__; effects depend on adjacent lines. | Enclosing construct |
| 29 | "bgr8" | Statement / continuation | Contributes "bgr8" to the surrounding expression, declaration or configuration. | Interpreted in SaveSegmentationImageOnce.__init__; effects depend on adjacent lines. | Enclosing construct |
| 30 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | self.topic_name = self.get_parameter( | ROS parameter lookup | Reads the current configured value. | 'topic_name'. Runs in SaveSegmentationImageOnce.__init__. | self.get_parameter |
| 33 | "topic_name" | Statement / continuation | Contributes "topic_name" to the surrounding expression, declaration or configuration. | Interpreted in SaveSegmentationImageOnce.__init__; effects depend on adjacent lines. | Enclosing construct |
| 34 | ).get_parameter_value().string_value | Statement / continuation | Contributes ).get_parameter_value().string_value to the surrounding expression, declaration or configuration. | Interpreted in SaveSegmentationImageOnce.__init__; effects depend on adjacent lines. | Enclosing construct |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | self.output_path = self.get_parameter( | ROS parameter lookup | Reads the current configured value. | 'output_path'. Runs in SaveSegmentationImageOnce.__init__. | self.get_parameter |
| 37 | "output_path" | Statement / continuation | Contributes "output_path" to the surrounding expression, declaration or configuration. | Interpreted in SaveSegmentationImageOnce.__init__; effects depend on adjacent lines. | Enclosing construct |
| 38 | ).get_parameter_value().string_value | Statement / continuation | Contributes ).get_parameter_value().string_value to the surrounding expression, declaration or configuration. | Interpreted in SaveSegmentationImageOnce.__init__; effects depend on adjacent lines. | Enclosing construct |
| 39 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 40 | self.encoding = self.get_parameter( | ROS parameter lookup | Reads the current configured value. | 'encoding'. Runs in SaveSegmentationImageOnce.__init__. | self.get_parameter |
| 41 | "encoding" | Statement / continuation | Contributes "encoding" to the surrounding expression, declaration or configuration. | Interpreted in SaveSegmentationImageOnce.__init__; effects depend on adjacent lines. | Enclosing construct |
| 42 | ).get_parameter_value().string_value | Statement / continuation | Contributes ).get_parameter_value().string_value to the surrounding expression, declaration or configuration. | Interpreted in SaveSegmentationImageOnce.__init__; effects depend on adjacent lines. | Enclosing construct |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | self.bridge = CvBridge() | Assignment / annotation | Updates self.bridge from CvBridge(). | Evaluated in SaveSegmentationImageOnce.__init__; state changes may affect later calls. | self.bridge |
| 45 | self.saved = False | Assignment / annotation | Updates self.saved from False. | Evaluated in SaveSegmentationImageOnce.__init__; state changes may affect later calls. | self.saved |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | self.sub = self.create_subscription( | Subscription registration | Registers a reader and hands compatible received messages to the configured callback. | Image, self.topic_name, self.image_callback, 10. Runs in SaveSegmentationImageOnce.__init__. | self.create_subscription |
| 48 | Image, | Statement / continuation | Contributes Image, to the surrounding expression, declaration or configuration. | Interpreted in SaveSegmentationImageOnce.__init__; effects depend on adjacent lines. | Enclosing construct |
| 49 | self.topic_name, | Statement / continuation | Contributes self.topic_name, to the surrounding expression, declaration or configuration. | Interpreted in SaveSegmentationImageOnce.__init__; effects depend on adjacent lines. | Enclosing construct |
| 50 | self.image_callback, | Statement / continuation | Contributes self.image_callback, to the surrounding expression, declaration or configuration. | Interpreted in SaveSegmentationImageOnce.__init__; effects depend on adjacent lines. | Enclosing construct |
| 51 | 10 | Statement / continuation | Contributes 10 to the surrounding expression, declaration or configuration. | Interpreted in SaveSegmentationImageOnce.__init__; effects depend on adjacent lines. | Enclosing construct |
| 52 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to f'Waiting for image topic: {self.topic_name}'. | Runs when SaveSegmentationImageOnce.__init__ reaches the expression. | self.get_logger().info |
| 55 | f"Waiting for image topic: {self.topic_name}" | Statement / continuation | Contributes f"Waiting for image topic: {self.topic_name}" to the surrounding expression, declaration or configuration. | Interpreted in SaveSegmentationImageOnce.__init__; effects depend on adjacent lines. | Enclosing construct |
| 56 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to f'Output path: {self.output_path}'. | Runs when SaveSegmentationImageOnce.__init__ reaches the expression. | self.get_logger().info |
| 59 | f"Output path: {self.output_path}" | Statement / continuation | Contributes f"Output path: {self.output_path}" to the surrounding expression, declaration or configuration. | Interpreted in SaveSegmentationImageOnce.__init__; effects depend on adjacent lines. | Enclosing construct |
| 60 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 61 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 62 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to f'Encoding: {self.encoding}'. | Runs when SaveSegmentationImageOnce.__init__ reaches the expression. | self.get_logger().info |
| 63 | f"Encoding: {self.encoding}" | Statement / continuation | Contributes f"Encoding: {self.encoding}" to the surrounding expression, declaration or configuration. | Interpreted in SaveSegmentationImageOnce.__init__; effects depend on adjacent lines. | Enclosing construct |
| 64 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | def image_callback(self, msg): | Function definition | Binds image_callback with arguments self, msg . | Defines the callable during module or class initialization; body runs on invocation. | image_callback |
| 67 | if self.saved: | Conditional | Checks self.saved. | Only the matching branch executes in SaveSegmentationImageOnce.image_callback. | Branch body |
| 68 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 69 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 70 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in SaveSegmentationImageOnce.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 71 | image = self.bridge.imgmsg_to_cv2( | Assignment / annotation | Updates image from self.bridge.imgmsg_to_cv2(msg, desired_encoding=self.encoding). | Evaluated in SaveSegmentationImageOnce.image_callback; state changes may affect later calls. | image |
| 72 | msg, | Statement / continuation | Contributes msg, to the surrounding expression, declaration or configuration. | Interpreted in SaveSegmentationImageOnce.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 73 | desired_encoding=self.encoding | Statement / continuation | Contributes desired_encoding=self.encoding to the surrounding expression, declaration or configuration. | Interpreted in SaveSegmentationImageOnce.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 74 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 | os.makedirs( | Function or method call | Applies os.makedirs to os.path.dirname(self.output_path). | Runs when SaveSegmentationImageOnce.image_callback reaches the expression. | os.makedirs |
| 77 | os.path.dirname(self.output_path), | Function or method call | Applies os.path.dirname to self.output_path. | Runs when SaveSegmentationImageOnce.image_callback reaches the expression. | os.path.dirname |
| 78 | exist_ok=True | Statement / continuation | Contributes exist_ok=True to the surrounding expression, declaration or configuration. | Interpreted in SaveSegmentationImageOnce.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 79 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 80 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 81 | ok = cv2.imwrite( | Assignment / annotation | Updates ok from cv2.imwrite(self.output_path, image). | Evaluated in SaveSegmentationImageOnce.image_callback; state changes may affect later calls. | ok |
| 82 | self.output_path, | Statement / continuation | Contributes self.output_path, to the surrounding expression, declaration or configuration. | Interpreted in SaveSegmentationImageOnce.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 83 | image | Statement / continuation | Contributes image to the surrounding expression, declaration or configuration. | Interpreted in SaveSegmentationImageOnce.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 84 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 | if not ok: | Conditional | Checks not ok. | Only the matching branch executes in SaveSegmentationImageOnce.image_callback. | Branch body |
| 87 | self.get_logger().error( | Function or method call | Applies self.get_logger().error to f'cv2.imwrite failed: {self.output_path}'. | Runs when SaveSegmentationImageOnce.image_callback reaches the expression. | self.get_logger().error |
| 88 | f"cv2.imwrite failed: {self.output_path}" | Statement / continuation | Contributes f"cv2.imwrite failed: {self.output_path}" to the surrounding expression, declaration or configuration. | Interpreted in SaveSegmentationImageOnce.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 89 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 90 | return | Return | Exits with None. | Control and any result return to the caller. | Caller |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 | self.get_logger().info( | Function or method call | Applies self.get_logger().info to f'Saved image: {self.output_path}'. | Runs when SaveSegmentationImageOnce.image_callback reaches the expression. | self.get_logger().info |
| 93 | f"Saved image: {self.output_path}" | Statement / continuation | Contributes f"Saved image: {self.output_path}" to the surrounding expression, declaration or configuration. | Interpreted in SaveSegmentationImageOnce.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 94 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 95 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 96 | self.saved = True | Assignment / annotation | Updates self.saved from True. | Evaluated in SaveSegmentationImageOnce.image_callback; state changes may affect later calls. | self.saved |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 | rclpy.shutdown() | Function or method call | Applies rclpy.shutdown to the configured arguments. | Runs when SaveSegmentationImageOnce.image_callback reaches the expression. | rclpy.shutdown |
| 99 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 100 | except Exception as e: | Statement / continuation | Contributes except Exception as e: to the surrounding expression, declaration or configuration. | Interpreted in SaveSegmentationImageOnce.image_callback; effects depend on adjacent lines. | Enclosing construct |
| 101 | self.get_logger().error( | Function or method call | Applies self.get_logger().error to f'Failed to save image: {str(e)}'. | Runs when SaveSegmentationImageOnce.image_callback reaches the expression. | self.get_logger().error |
| 102 | f"Failed to save image: {str(e)}" | Function or method call | Applies str to e. | Runs when SaveSegmentationImageOnce.image_callback reaches the expression. | str |
| 103 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 104 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 105 | def main(args=None): | Function definition | Binds main with arguments args=None . | Defines the callable during module or class initialization; body runs on invocation. | main |
| 106 | rclpy.init(args=args) | Function or method call | Applies rclpy.init to the configured arguments. | Runs when main reaches the expression. | rclpy.init |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 | node = SaveSegmentationImageOnce() | Assignment / annotation | Updates node from SaveSegmentationImageOnce(). | Evaluated in main; state changes may affect later calls. | node |
| 109 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 110 | try: | Statement / continuation | Contributes try: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 111 | rclpy.spin(node) | API call | Invokes rclpy.spin with the resolved arguments. | node. Runs in main. | rclpy.spin |
| 112 | except KeyboardInterrupt: | Statement / continuation | Contributes except KeyboardInterrupt: to the surrounding expression, declaration or configuration. | Interpreted in main; effects depend on adjacent lines. | Enclosing construct |
| 113 | pass | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 114 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 115 | node.destroy_node() | Function or method call | Applies node.destroy_node to the configured arguments. | Runs when main reaches the expression. | node.destroy_node |
| 116 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 117 | if __name__ == "__main__": | Conditional | Checks __name__ == '__main__'. | Only the matching branch executes in module / file scope. | Branch body |
| 118 | main() | Function or method call | Applies main to the configured arguments. | Runs when module / file scope reaches the expression. | main |

<a id="f-3e15ff1afd850b"></a>

#### 10.67 Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/yolo_engine.py

- Package and format booster_t2_perception · python · mode depends on caller. 336 lines.
- Role Reusable local YOLO object detection engine..
- Entry Python import / console entry point if registered.
- References [Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/paths.py](part_002.md#f-a4a34ea45a117d).
- Referenced by [Booster_T2/ros2_ws/src/booster_t2_perception/booster_t2_perception/yolo_node.py](part_004.md#f-dfcc743343cd6b), [Booster_T2/tests/validation/yolo/test_static_yolo.py](part_084.md#f-4ec2afa328070c).
- Definitions YOLOEngine L16, __init__ L18, detect L124, detect_file L317, annotate L334.

**Original source with line numbers**

```python
    1  """Reusable local YOLO object detection engine."""
    2  
    3  import math
    4  import time
    5  from pathlib import Path
    6  
    7  import cv2
    8  import numpy as np
    9  import torch
   10  
   11  from ultralytics import YOLO
   12  
   13  from booster_t2_perception.paths import yolo_model
   14  
   15  
   16  class YOLOEngine:
   17  
   18      def __init__(
   19          self,
   20          model_path=None,
   21          device="cuda:0",
   22          image_size=640,
   23          min_confidence=0.25,
   24          iou_threshold=0.45,
   25          max_detections=100,
   26          half_precision=False,
   27      ):
   28  
   29          if model_path is None:
   30              model_path = yolo_model()
   31  
   32          self.model_path = Path(
   33              model_path
   34          ).expanduser().resolve()
   35  
   36          if not self.model_path.is_file():
   37              raise FileNotFoundError(self.model_path)
   38  
   39          if self.model_path.stat().st_size == 0:
   40              raise ValueError("Empty model file")
   41  
   42          self.device = str(device)
   43  
   44          self.image_size = int(image_size)
   45  
   46          self.min_confidence = float(
   47              min_confidence
   48          )
   49  
   50          self.iou_threshold = float(
   51              iou_threshold
   52          )
   53  
   54          self.max_detections = int(
   55              max_detections
   56          )
   57  
   58          if self.image_size <= 0:
   59              raise ValueError("Invalid image size")
   60  
   61          if self.image_size % 32 != 0:
   62              raise ValueError(
   63                  "Image size must be divisible by 32"
   64              )
   65  
   66          if not 0.0 <= self.min_confidence <= 1.0:
   67              raise ValueError(
   68                  "Invalid confidence threshold"
   69              )
   70  
   71          if not 0.0 <= self.iou_threshold <= 1.0:
   72              raise ValueError(
   73                  "Invalid IoU threshold"
   74              )
   75  
   76          if self.max_detections <= 0:
   77              raise ValueError(
   78                  "Invalid maximum detections"
   79              )
   80  
   81          if self.device not in ("cpu", "cuda:0"):
   82              raise ValueError(
   83                  "Supported devices: cpu, cuda:0"
   84              )
   85  
   86          self.use_cuda = (
   87              self.device == "cuda:0"
   88          )
   89  
   90          self.half_precision = (
   91              bool(half_precision)
   92              and self.use_cuda
   93          )
   94  
   95          if self.use_cuda:
   96  
   97              if not torch.cuda.is_available():
   98                  raise RuntimeError(
   99                      "CUDA requested but unavailable"
  100                  )
  101  
  102              torch.cuda.init()
  103  
  104          start = time.perf_counter()
  105  
  106          self.model = YOLO(
  107              str(self.model_path),
  108              task="detect",
  109          )
  110  
  111          if self.model.task != "detect":
  112              raise ValueError(
  113                  "Expected object detection model"
  114              )
  115  
  116          self.class_names = dict(
  117              self.model.names
  118          )
  119  
  120          self.initialization_time = (
  121              time.perf_counter() - start
  122          )
  123  
  124      def detect(self, image):
  125  
  126          if not isinstance(image, np.ndarray):
  127              raise TypeError(
  128                  "Expected NumPy image"
  129              )
  130  
  131          if image.size == 0:
  132              raise ValueError("Empty image")
  133  
  134          if (
  135              image.ndim != 3
  136              or image.shape[2] != 3
  137              or image.dtype != np.uint8
  138          ):
  139              raise ValueError(
  140                  "Expected uint8 BGR image"
  141              )
  142  
  143          height, width = image.shape[:2]
  144  
  145          if self.use_cuda:
  146              torch.cuda.synchronize(0)
  147  
  148          start = time.perf_counter()
  149  
  150          results = self.model.predict(
  151              source=image,
  152              imgsz=self.image_size,
  153              conf=self.min_confidence,
  154              iou=self.iou_threshold,
  155              max_det=self.max_detections,
  156              device=self.device,
  157              half=self.half_precision,
  158              verbose=False,
  159              save=False,
  160          )
  161  
  162          if self.use_cuda:
  163              torch.cuda.synchronize(0)
  164  
  165          elapsed = time.perf_counter() - start
  166  
  167          if len(results) != 1:
  168              raise RuntimeError(
  169                  "Expected exactly one result"
  170              )
  171  
  172          raw_result = results[0]
  173  
  174          detections = []
  175  
  176          if raw_result.boxes is not None:
  177  
  178              boxes = (
  179                  raw_result.boxes.xyxy
  180                  .detach().cpu().numpy()
  181              )
  182  
  183              scores = (
  184                  raw_result.boxes.conf
  185                  .detach().cpu().numpy()
  186              )
  187  
  188              classes = (
  189                  raw_result.boxes.cls
  190                  .detach().cpu().numpy()
  191              )
  192  
  193              if not (
  194                  len(boxes)
  195                  == len(scores)
  196                  == len(classes)
  197              ):
  198                  raise RuntimeError(
  199                      "Inconsistent detection arrays"
  200                  )
  201  
  202              for box, score, class_id in zip(
  203                  boxes,
  204                  scores,
  205                  classes,
  206              ):
  207  
  208                  confidence = float(score)
  209  
  210                  class_id = int(class_id)
  211  
  212                  if not math.isfinite(confidence):
  213                      raise ValueError(
  214                          "Invalid confidence"
  215                      )
  216  
  217                  if not 0.0 <= confidence <= 1.0:
  218                      raise ValueError(
  219                          "Confidence outside valid range"
  220                      )
  221  
  222                  if confidence < self.min_confidence:
  223                      continue
  224  
  225                  if class_id not in self.class_names:
  226                      raise ValueError(
  227                          "Unknown class ID"
  228                      )
  229  
  230                  if not np.isfinite(box).all():
  231                      raise ValueError(
  232                          "Invalid bounding box"
  233                      )
  234  
  235                  x1, y1, x2, y2 = (
  236                      float(value)
  237                      for value in box
  238                  )
  239  
  240                  x1 = max(0.0, min(x1, width))
  241                  x2 = max(0.0, min(x2, width))
  242  
  243                  y1 = max(0.0, min(y1, height))
  244                  y2 = max(0.0, min(y2, height))
  245  
  246                  if x2 <= x1 or y2 <= y1:
  247                      continue
  248  
  249                  detections.append({
  250                      "class_id": class_id,
  251                      "class_name": self.class_names[
  252                          class_id
  253                      ],
  254                      "confidence": confidence,
  255                      "bbox_xyxy": [
  256                          x1, y1, x2, y2
  257                      ],
  258                  })
  259  
  260          parameter = next(
  261              self.model.model.parameters()
  262          )
  263  
  264          actual_device = str(
  265              parameter.device
  266          )
  267  
  268          expected_dtype = (
  269              torch.float16
  270              if self.half_precision
  271              else torch.float32
  272          )
  273  
  274          if parameter.dtype != expected_dtype:
  275  
  276              raise RuntimeError(
  277                  f"Unexpected model precision: "
  278                  f"{parameter.dtype}"
  279              )
  280  
  281          actual_precision = (
  282              "fp16"
  283              if parameter.dtype == torch.float16
  284              else "fp32"
  285          )
  286  
  287          expected_device = (
  288              "cuda" if self.use_cuda else "cpu"
  289          )
  290  
  291          if parameter.device.type != expected_device:
  292              raise RuntimeError(
  293                  f"Unexpected model device: "
  294                  f"{actual_device}"
  295              )
  296  
  297          result = {
  298              "model": self.model_path.name,
  299              "device": actual_device,
  300              "precision": actual_precision,
  301              "width": width,
  302              "height": height,
  303              "inference_size": self.image_size,
  304              "confidence_threshold": (
  305                  self.min_confidence
  306              ),
  307              "iou_threshold": self.iou_threshold,
  308              "bbox_format": "xyxy",
  309              "bbox_coordinate_space": "input_image",
  310              "inference_seconds": elapsed,
  311              "detection_count": len(detections),
  312              "detections": detections,
  313          }
  314  
  315          return result, raw_result
  316  
  317      def detect_file(self, image_path):
  318  
  319          image_path = Path(image_path)
  320  
  321          if not image_path.is_file():
  322              raise FileNotFoundError(image_path)
  323  
  324          image = cv2.imread(str(image_path))
  325  
  326          if image is None:
  327              raise ValueError(
  328                  f"Cannot decode: {image_path}"
  329              )
  330  
  331          return self.detect(image)
  332  
  333      @staticmethod
  334      def annotate(raw_result):
  335  
  336          return raw_result.plot()
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | """Reusable local YOLO object detection engine.""" | Literal/docstring | Documents the scope or supplies a literal statement. | A leading string sets descriptive metadata. | Enclosing scope |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | import math | Python import | import math | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 4 | import time | Python import | import time | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 5 | from pathlib import Path | Python import | from pathlib import Path | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | import cv2 | Python import | import cv2 | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 8 | import numpy as np | Python import | import numpy as np | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 9 | import torch | Python import | import torch | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | from ultralytics import YOLO | Python import | from ultralytics import YOLO | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | from booster_t2_perception.paths import yolo_model | Python import | from booster_t2_perception.paths import yolo_model | Loads or reuses the named module and binds the imported symbols. Missing dependencies can prevent startup. | Import index |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | class YOLOEngine: | Class definition | Binds YOLOEngine with bases object. | Class body is evaluated when the definition is reached. | YOLOEngine |
| 17 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 18 | def __init__( | Function definition | Binds __init__ with arguments self, model_path=None, device='cuda:0', image_size=640, min_confidence=0.25, iou_threshold=0.45, max_detections=100, half_precisi… . | Defines the callable during module or class initialization; body runs on invocation. | __init__ |
| 19 | self, | Statement / continuation | Contributes self, to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.__init__; effects depend on adjacent lines. | Enclosing construct |
| 20 | model_path=None, | Statement / continuation | Contributes model_path=None, to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.__init__; effects depend on adjacent lines. | Enclosing construct |
| 21 | device="cuda:0", | Statement / continuation | Contributes device="cuda:0", to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.__init__; effects depend on adjacent lines. | Enclosing construct |
| 22 | image_size=640, | Statement / continuation | Contributes image_size=640, to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.__init__; effects depend on adjacent lines. | Enclosing construct |
| 23 | min_confidence=0.25, | Statement / continuation | Contributes min_confidence=0.25, to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.__init__; effects depend on adjacent lines. | Enclosing construct |
| 24 | iou_threshold=0.45, | Statement / continuation | Contributes iou_threshold=0.45, to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.__init__; effects depend on adjacent lines. | Enclosing construct |
| 25 | max_detections=100, | Statement / continuation | Contributes max_detections=100, to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.__init__; effects depend on adjacent lines. | Enclosing construct |
| 26 | half_precision=False, | Statement / continuation | Contributes half_precision=False, to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.__init__; effects depend on adjacent lines. | Enclosing construct |
| 27 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.__init__; effects depend on adjacent lines. | Enclosing construct |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | if model_path is None: | Conditional | Checks model_path is None. | Only the matching branch executes in YOLOEngine.__init__. | Branch body |
| 30 | model_path = yolo_model() | Assignment / annotation | Updates model_path from yolo_model(). | Evaluated in YOLOEngine.__init__; state changes may affect later calls. | model_path |
| 31 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 32 | self.model_path = Path( | Assignment / annotation | Updates self.model_path from Path(model_path).expanduser().resolve(). | Evaluated in YOLOEngine.__init__; state changes may affect later calls. | self.model_path |
| 33 | model_path | Statement / continuation | Contributes model_path to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.__init__; effects depend on adjacent lines. | Enclosing construct |
| 34 | ).expanduser().resolve() | Statement / continuation | Contributes ).expanduser().resolve() to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.__init__; effects depend on adjacent lines. | Enclosing construct |
| 35 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 36 | if not self.model_path.is_file(): | Conditional | Checks not self.model_path.is_file(). | Only the matching branch executes in YOLOEngine.__init__. | Branch body |
| 37 | raise FileNotFoundError(self.model_path) | Exception | Raises FileNotFoundError(self.model_path). | Unwinds until a compatible handler catches it. | Exception handlers |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | if self.model_path.stat().st_size == 0: | Conditional | Checks self.model_path.stat().st_size == 0. | Only the matching branch executes in YOLOEngine.__init__. | Branch body |
| 40 | raise ValueError("Empty model file") | Exception | Raises ValueError('Empty model file'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | self.device = str(device) | Assignment / annotation | Updates self.device from str(device). | Evaluated in YOLOEngine.__init__; state changes may affect later calls. | self.device |
| 43 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 44 | self.image_size = int(image_size) | Assignment / annotation | Updates self.image_size from int(image_size). | Evaluated in YOLOEngine.__init__; state changes may affect later calls. | self.image_size |
| 45 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 46 | self.min_confidence = float( | Assignment / annotation | Updates self.min_confidence from float(min_confidence). | Evaluated in YOLOEngine.__init__; state changes may affect later calls. | self.min_confidence |
| 47 | min_confidence | Statement / continuation | Contributes min_confidence to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.__init__; effects depend on adjacent lines. | Enclosing construct |
| 48 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 49 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 50 | self.iou_threshold = float( | Assignment / annotation | Updates self.iou_threshold from float(iou_threshold). | Evaluated in YOLOEngine.__init__; state changes may affect later calls. | self.iou_threshold |
| 51 | iou_threshold | Statement / continuation | Contributes iou_threshold to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.__init__; effects depend on adjacent lines. | Enclosing construct |
| 52 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | self.max_detections = int( | Assignment / annotation | Updates self.max_detections from int(max_detections). | Evaluated in YOLOEngine.__init__; state changes may affect later calls. | self.max_detections |
| 55 | max_detections | Statement / continuation | Contributes max_detections to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.__init__; effects depend on adjacent lines. | Enclosing construct |
| 56 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 57 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 58 | if self.image_size &lt;= 0: | Conditional | Checks self.image_size &lt;= 0. | Only the matching branch executes in YOLOEngine.__init__. | Branch body |
| 59 | raise ValueError("Invalid image size") | Exception | Raises ValueError('Invalid image size'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 60 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 61 | if self.image_size % 32 != 0: | Conditional | Checks self.image_size % 32 != 0. | Only the matching branch executes in YOLOEngine.__init__. | Branch body |
| 62 | raise ValueError( | Exception | Raises ValueError('Image size must be divisible by 32'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 63 | "Image size must be divisible by 32" | Statement / continuation | Contributes "Image size must be divisible by 32" to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.__init__; effects depend on adjacent lines. | Enclosing construct |
| 64 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | if not 0.0 &lt;= self.min_confidence &lt;= 1.0: | Conditional | Checks not 0.0 &lt;= self.min_confidence &lt;= 1.0. | Only the matching branch executes in YOLOEngine.__init__. | Branch body |
| 67 | raise ValueError( | Exception | Raises ValueError('Invalid confidence threshold'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 68 | "Invalid confidence threshold" | Statement / continuation | Contributes "Invalid confidence threshold" to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.__init__; effects depend on adjacent lines. | Enclosing construct |
| 69 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 70 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 71 | if not 0.0 &lt;= self.iou_threshold &lt;= 1.0: | Conditional | Checks not 0.0 &lt;= self.iou_threshold &lt;= 1.0. | Only the matching branch executes in YOLOEngine.__init__. | Branch body |
| 72 | raise ValueError( | Exception | Raises ValueError('Invalid IoU threshold'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 73 | "Invalid IoU threshold" | Statement / continuation | Contributes "Invalid IoU threshold" to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.__init__; effects depend on adjacent lines. | Enclosing construct |
| 74 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 | if self.max_detections &lt;= 0: | Conditional | Checks self.max_detections &lt;= 0. | Only the matching branch executes in YOLOEngine.__init__. | Branch body |
| 77 | raise ValueError( | Exception | Raises ValueError('Invalid maximum detections'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 78 | "Invalid maximum detections" | Statement / continuation | Contributes "Invalid maximum detections" to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.__init__; effects depend on adjacent lines. | Enclosing construct |
| 79 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 80 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 81 | if self.device not in ("cpu", "cuda:0"): | Conditional | Checks self.device not in ('cpu', 'cuda:0'). | Only the matching branch executes in YOLOEngine.__init__. | Branch body |
| 82 | raise ValueError( | Exception | Raises ValueError('Supported devices: cpu, cuda:0'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 83 | "Supported devices: cpu, cuda:0" | Statement / continuation | Contributes "Supported devices: cpu, cuda:0" to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.__init__; effects depend on adjacent lines. | Enclosing construct |
| 84 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 | self.use_cuda = ( | Assignment / annotation | Updates self.use_cuda from self.device == 'cuda:0'. | Evaluated in YOLOEngine.__init__; state changes may affect later calls. | self.use_cuda |
| 87 | self.device == "cuda:0" | Statement / continuation | Contributes self.device == "cuda:0" to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.__init__; effects depend on adjacent lines. | Enclosing construct |
| 88 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 89 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 90 | self.half_precision = ( | Assignment / annotation | Updates self.half_precision from bool(half_precision) and self.use_cuda. | Evaluated in YOLOEngine.__init__; state changes may affect later calls. | self.half_precision |
| 91 | bool(half_precision) | Function or method call | Applies bool to half_precision. | Runs when YOLOEngine.__init__ reaches the expression. | bool |
| 92 | and self.use_cuda | Statement / continuation | Contributes and self.use_cuda to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.__init__; effects depend on adjacent lines. | Enclosing construct |
| 93 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 94 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 95 | if self.use_cuda: | Conditional | Checks self.use_cuda. | Only the matching branch executes in YOLOEngine.__init__. | Branch body |
| 96 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 97 | if not torch.cuda.is_available(): | Conditional | Checks not torch.cuda.is_available(). | Only the matching branch executes in YOLOEngine.__init__. | Branch body |
| 98 | raise RuntimeError( | Exception | Raises RuntimeError('CUDA requested but unavailable'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 99 | "CUDA requested but unavailable" | Statement / continuation | Contributes "CUDA requested but unavailable" to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.__init__; effects depend on adjacent lines. | Enclosing construct |
| 100 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 101 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 102 | torch.cuda.init() | Function or method call | Applies torch.cuda.init to the configured arguments. | Runs when YOLOEngine.__init__ reaches the expression. | torch.cuda.init |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 | start = time.perf_counter() | Assignment / annotation | Updates start from time.perf_counter(). | Evaluated in YOLOEngine.__init__; state changes may affect later calls. | start |
| 105 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 106 | self.model = YOLO( | Assignment / annotation | Updates self.model from YOLO(str(self.model_path), task='detect'). | Evaluated in YOLOEngine.__init__; state changes may affect later calls. | self.model |
| 107 | str(self.model_path), | Function or method call | Applies str to self.model_path. | Runs when YOLOEngine.__init__ reaches the expression. | str |
| 108 | task="detect", | Statement / continuation | Contributes task="detect", to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.__init__; effects depend on adjacent lines. | Enclosing construct |
| 109 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 110 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 111 | if self.model.task != "detect": | Conditional | Checks self.model.task != 'detect'. | Only the matching branch executes in YOLOEngine.__init__. | Branch body |
| 112 | raise ValueError( | Exception | Raises ValueError('Expected object detection model'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 113 | "Expected object detection model" | Statement / continuation | Contributes "Expected object detection model" to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.__init__; effects depend on adjacent lines. | Enclosing construct |
| 114 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 115 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 116 | self.class_names = dict( | Assignment / annotation | Updates self.class_names from dict(self.model.names). | Evaluated in YOLOEngine.__init__; state changes may affect later calls. | self.class_names |
| 117 | self.model.names | Statement / continuation | Contributes self.model.names to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.__init__; effects depend on adjacent lines. | Enclosing construct |
| 118 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 119 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 120 | self.initialization_time = ( | Assignment / annotation | Updates self.initialization_time from time.perf_counter() - start. | Evaluated in YOLOEngine.__init__; state changes may affect later calls. | self.initialization_time |
| 121 | time.perf_counter() - start | Function or method call | Applies time.perf_counter to the configured arguments. | Runs when YOLOEngine.__init__ reaches the expression. | time.perf_counter |
| 122 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 123 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 124 | def detect(self, image): | Function definition | Binds detect with arguments self, image . | Defines the callable during module or class initialization; body runs on invocation. | detect |
| 125 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 126 | if not isinstance(image, np.ndarray): | Conditional | Checks not isinstance(image, np.ndarray). | Only the matching branch executes in YOLOEngine.detect. | Branch body |
| 127 | raise TypeError( | Exception | Raises TypeError('Expected NumPy image'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 128 | "Expected NumPy image" | Statement / continuation | Contributes "Expected NumPy image" to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.detect; effects depend on adjacent lines. | Enclosing construct |
| 129 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 130 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 131 | if image.size == 0: | Conditional | Checks image.size == 0. | Only the matching branch executes in YOLOEngine.detect. | Branch body |
| 132 | raise ValueError("Empty image") | Exception | Raises ValueError('Empty image'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 133 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 134 | if ( | Conditional | Checks image.ndim != 3 or image.shape[2] != 3 or image.dtype != np.uint8. | Only the matching branch executes in YOLOEngine.detect. | Branch body |
| 135 | image.ndim != 3 | Statement / continuation | Contributes image.ndim != 3 to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.detect; effects depend on adjacent lines. | Enclosing construct |
| 136 | or image.shape[2] != 3 | Statement / continuation | Contributes or image.shape[2] != 3 to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.detect; effects depend on adjacent lines. | Enclosing construct |
| 137 | or image.dtype != np.uint8 | Statement / continuation | Contributes or image.dtype != np.uint8 to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.detect; effects depend on adjacent lines. | Enclosing construct |
| 138 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.detect; effects depend on adjacent lines. | Enclosing construct |
| 139 | raise ValueError( | Exception | Raises ValueError('Expected uint8 BGR image'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 140 | "Expected uint8 BGR image" | Statement / continuation | Contributes "Expected uint8 BGR image" to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.detect; effects depend on adjacent lines. | Enclosing construct |
| 141 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 142 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 143 | height, width = image.shape[:2] | Assignment / annotation | Updates (height, width) from image.shape[:2]. | Evaluated in YOLOEngine.detect; state changes may affect later calls. | (height, width) |
| 144 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 145 | if self.use_cuda: | Conditional | Checks self.use_cuda. | Only the matching branch executes in YOLOEngine.detect. | Branch body |
| 146 | torch.cuda.synchronize(0) | Function or method call | Applies torch.cuda.synchronize to 0. | Runs when YOLOEngine.detect reaches the expression. | torch.cuda.synchronize |
| 147 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 148 | start = time.perf_counter() | Assignment / annotation | Updates start from time.perf_counter(). | Evaluated in YOLOEngine.detect; state changes may affect later calls. | start |
| 149 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 150 | results = self.model.predict( | Assignment / annotation | Updates results from self.model.predict(source=image, imgsz=self.image_size, conf=self.min_confidence, iou=self.iou_threshold, max_det=self.max_detections, device=self.device, half…. | Evaluated in YOLOEngine.detect; state changes may affect later calls. | results |
| 151 | source=image, | Statement / continuation | Contributes source=image, to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.detect; effects depend on adjacent lines. | Enclosing construct |
| 152 | imgsz=self.image_size, | Statement / continuation | Contributes imgsz=self.image_size, to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.detect; effects depend on adjacent lines. | Enclosing construct |
| 153 | conf=self.min_confidence, | Statement / continuation | Contributes conf=self.min_confidence, to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.detect; effects depend on adjacent lines. | Enclosing construct |
| 154 | iou=self.iou_threshold, | Statement / continuation | Contributes iou=self.iou_threshold, to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.detect; effects depend on adjacent lines. | Enclosing construct |
| 155 | max_det=self.max_detections, | Statement / continuation | Contributes max_det=self.max_detections, to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.detect; effects depend on adjacent lines. | Enclosing construct |
| 156 | device=self.device, | Statement / continuation | Contributes device=self.device, to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.detect; effects depend on adjacent lines. | Enclosing construct |
| 157 | half=self.half_precision, | Statement / continuation | Contributes half=self.half_precision, to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.detect; effects depend on adjacent lines. | Enclosing construct |
| 158 | verbose=False, | Statement / continuation | Contributes verbose=False, to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.detect; effects depend on adjacent lines. | Enclosing construct |
| 159 | save=False, | Statement / continuation | Contributes save=False, to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.detect; effects depend on adjacent lines. | Enclosing construct |
| 160 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 161 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 162 | if self.use_cuda: | Conditional | Checks self.use_cuda. | Only the matching branch executes in YOLOEngine.detect. | Branch body |
| 163 | torch.cuda.synchronize(0) | Function or method call | Applies torch.cuda.synchronize to 0. | Runs when YOLOEngine.detect reaches the expression. | torch.cuda.synchronize |
| 164 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 165 | elapsed = time.perf_counter() - start | Assignment / annotation | Updates elapsed from time.perf_counter() - start. | Evaluated in YOLOEngine.detect; state changes may affect later calls. | elapsed |
| 166 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 167 | if len(results) != 1: | Conditional | Checks len(results) != 1. | Only the matching branch executes in YOLOEngine.detect. | Branch body |
| 168 | raise RuntimeError( | Exception | Raises RuntimeError('Expected exactly one result'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 169 | "Expected exactly one result" | Statement / continuation | Contributes "Expected exactly one result" to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.detect; effects depend on adjacent lines. | Enclosing construct |
| 170 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 171 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 172 | raw_result = results[0] | Assignment / annotation | Updates raw_result from results[0]. | Evaluated in YOLOEngine.detect; state changes may affect later calls. | raw_result |
| 173 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 174 | detections = [] | Assignment / annotation | Updates detections from []. | Evaluated in YOLOEngine.detect; state changes may affect later calls. | detections |
| 175 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 176 | if raw_result.boxes is not None: | Conditional | Checks raw_result.boxes is not None. | Only the matching branch executes in YOLOEngine.detect. | Branch body |
| 177 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 178 | boxes = ( | Assignment / annotation | Updates boxes from raw_result.boxes.xyxy.detach().cpu().numpy(). | Evaluated in YOLOEngine.detect; state changes may affect later calls. | boxes |
| 179 | raw_result.boxes.xyxy | Function or method call | Applies raw_result.boxes.xyxy.detach().cpu().numpy to the configured arguments. | Runs when YOLOEngine.detect reaches the expression. | raw_result.boxes.xyxy.detach().cpu().numpy |
| 180 | .detach().cpu().numpy() | Statement / continuation | Contributes .detach().cpu().numpy() to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.detect; effects depend on adjacent lines. | Enclosing construct |
| 181 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 182 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 183 | scores = ( | Assignment / annotation | Updates scores from raw_result.boxes.conf.detach().cpu().numpy(). | Evaluated in YOLOEngine.detect; state changes may affect later calls. | scores |
| 184 | raw_result.boxes.conf | Function or method call | Applies raw_result.boxes.conf.detach().cpu().numpy to the configured arguments. | Runs when YOLOEngine.detect reaches the expression. | raw_result.boxes.conf.detach().cpu().numpy |
| 185 | .detach().cpu().numpy() | Statement / continuation | Contributes .detach().cpu().numpy() to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.detect; effects depend on adjacent lines. | Enclosing construct |
| 186 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 187 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 188 | classes = ( | Assignment / annotation | Updates classes from raw_result.boxes.cls.detach().cpu().numpy(). | Evaluated in YOLOEngine.detect; state changes may affect later calls. | classes |
| 189 | raw_result.boxes.cls | Function or method call | Applies raw_result.boxes.cls.detach().cpu().numpy to the configured arguments. | Runs when YOLOEngine.detect reaches the expression. | raw_result.boxes.cls.detach().cpu().numpy |
| 190 | .detach().cpu().numpy() | Statement / continuation | Contributes .detach().cpu().numpy() to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.detect; effects depend on adjacent lines. | Enclosing construct |
| 191 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 192 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 193 | if not ( | Conditional | Checks not len(boxes) == len(scores) == len(classes). | Only the matching branch executes in YOLOEngine.detect. | Branch body |
| 194 | len(boxes) | Function or method call | Applies len to boxes. | Runs when YOLOEngine.detect reaches the expression. | len |
| 195 | == len(scores) | Function or method call | Applies len to scores. | Runs when YOLOEngine.detect reaches the expression. | len |
| 196 | == len(classes) | Function or method call | Applies len to classes. | Runs when YOLOEngine.detect reaches the expression. | len |
| 197 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.detect; effects depend on adjacent lines. | Enclosing construct |
| 198 | raise RuntimeError( | Exception | Raises RuntimeError('Inconsistent detection arrays'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 199 | "Inconsistent detection arrays" | Statement / continuation | Contributes "Inconsistent detection arrays" to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.detect; effects depend on adjacent lines. | Enclosing construct |
| 200 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 201 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 202 | for box, score, class_id in zip( | Iteration | Binds (box, score, class_id) for members of zip(boxes, scores, classes). | Repeats the enclosed operations in YOLOEngine.detect. | Loop body |
| 203 | boxes, | Statement / continuation | Contributes boxes, to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.detect; effects depend on adjacent lines. | Enclosing construct |
| 204 | scores, | Statement / continuation | Contributes scores, to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.detect; effects depend on adjacent lines. | Enclosing construct |
| 205 | classes, | Statement / continuation | Contributes classes, to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.detect; effects depend on adjacent lines. | Enclosing construct |
| 206 | ): | Statement / continuation | Contributes ): to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.detect; effects depend on adjacent lines. | Enclosing construct |
| 207 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 208 | confidence = float(score) | Assignment / annotation | Updates confidence from float(score). | Evaluated in YOLOEngine.detect; state changes may affect later calls. | confidence |
| 209 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 210 | class_id = int(class_id) | Assignment / annotation | Updates class_id from int(class_id). | Evaluated in YOLOEngine.detect; state changes may affect later calls. | class_id |
| 211 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 212 | if not math.isfinite(confidence): | Conditional | Checks not math.isfinite(confidence). | Only the matching branch executes in YOLOEngine.detect. | Branch body |
| 213 | raise ValueError( | Exception | Raises ValueError('Invalid confidence'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 214 | "Invalid confidence" | Statement / continuation | Contributes "Invalid confidence" to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.detect; effects depend on adjacent lines. | Enclosing construct |
| 215 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 216 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 217 | if not 0.0 &lt;= confidence &lt;= 1.0: | Conditional | Checks not 0.0 &lt;= confidence &lt;= 1.0. | Only the matching branch executes in YOLOEngine.detect. | Branch body |
| 218 | raise ValueError( | Exception | Raises ValueError('Confidence outside valid range'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 219 | "Confidence outside valid range" | Statement / continuation | Contributes "Confidence outside valid range" to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.detect; effects depend on adjacent lines. | Enclosing construct |
| 220 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 221 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 222 | if confidence &lt; self.min_confidence: | Conditional | Checks confidence &lt; self.min_confidence. | Only the matching branch executes in YOLOEngine.detect. | Branch body |
| 223 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.detect; effects depend on adjacent lines. | Enclosing construct |
| 224 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 225 | if class_id not in self.class_names: | Conditional | Checks class_id not in self.class_names. | Only the matching branch executes in YOLOEngine.detect. | Branch body |
| 226 | raise ValueError( | Exception | Raises ValueError('Unknown class ID'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 227 | "Unknown class ID" | Statement / continuation | Contributes "Unknown class ID" to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.detect; effects depend on adjacent lines. | Enclosing construct |
| 228 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 229 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 230 | if not np.isfinite(box).all(): | Conditional | Checks not np.isfinite(box).all(). | Only the matching branch executes in YOLOEngine.detect. | Branch body |
| 231 | raise ValueError( | Exception | Raises ValueError('Invalid bounding box'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 232 | "Invalid bounding box" | Statement / continuation | Contributes "Invalid bounding box" to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.detect; effects depend on adjacent lines. | Enclosing construct |
| 233 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 234 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 235 | x1, y1, x2, y2 = ( | Assignment / annotation | Updates (x1, y1, x2, y2) from (float(value) for value in box). | Evaluated in YOLOEngine.detect; state changes may affect later calls. | (x1, y1, x2, y2) |
| 236 | float(value) | Function or method call | Applies float to value. | Runs when YOLOEngine.detect reaches the expression. | float |
| 237 | for value in box | Statement / continuation | Contributes for value in box to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.detect; effects depend on adjacent lines. | Enclosing construct |
| 238 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 239 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 240 | x1 = max(0.0, min(x1, width)) | Assignment / annotation | Updates x1 from max(0.0, min(x1, width)). | Evaluated in YOLOEngine.detect; state changes may affect later calls. | x1 |
| 241 | x2 = max(0.0, min(x2, width)) | Assignment / annotation | Updates x2 from max(0.0, min(x2, width)). | Evaluated in YOLOEngine.detect; state changes may affect later calls. | x2 |
| 242 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 243 | y1 = max(0.0, min(y1, height)) | Assignment / annotation | Updates y1 from max(0.0, min(y1, height)). | Evaluated in YOLOEngine.detect; state changes may affect later calls. | y1 |
| 244 | y2 = max(0.0, min(y2, height)) | Assignment / annotation | Updates y2 from max(0.0, min(y2, height)). | Evaluated in YOLOEngine.detect; state changes may affect later calls. | y2 |
| 245 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 246 | if x2 &lt;= x1 or y2 &lt;= y1: | Conditional | Checks x2 &lt;= x1 or y2 &lt;= y1. | Only the matching branch executes in YOLOEngine.detect. | Branch body |
| 247 | continue | Statement / continuation | Contributes continue to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.detect; effects depend on adjacent lines. | Enclosing construct |
| 248 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 249 | detections.append({ | Function or method call | Applies detections.append to {'class_id': class_id, 'class_name': self.class_names[class_id], 'confidence': confidence, 'bbox_xyxy': [x1, y1, x2, y2]}. | Runs when YOLOEngine.detect reaches the expression. | detections.append |
| 250 | "class_id": class_id, | Statement / continuation | Contributes "class_id": class_id, to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.detect; effects depend on adjacent lines. | Enclosing construct |
| 251 | "class_name": self.class_names[ | Statement / continuation | Contributes "class_name": self.class_names[ to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.detect; effects depend on adjacent lines. | Enclosing construct |
| 252 | class_id | Statement / continuation | Contributes class_id to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.detect; effects depend on adjacent lines. | Enclosing construct |
| 253 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 254 | "confidence": confidence, | Statement / continuation | Contributes "confidence": confidence, to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.detect; effects depend on adjacent lines. | Enclosing construct |
| 255 | "bbox_xyxy": [ | Statement / continuation | Contributes "bbox_xyxy": [ to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.detect; effects depend on adjacent lines. | Enclosing construct |
| 256 | x1, y1, x2, y2 | Statement / continuation | Contributes x1, y1, x2, y2 to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.detect; effects depend on adjacent lines. | Enclosing construct |
| 257 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 258 | }) | Statement / continuation | Contributes }) to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.detect; effects depend on adjacent lines. | Enclosing construct |
| 259 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 260 | parameter = next( | Assignment / annotation | Updates parameter from next(self.model.model.parameters()). | Evaluated in YOLOEngine.detect; state changes may affect later calls. | parameter |
| 261 | self.model.model.parameters() | Function or method call | Applies self.model.model.parameters to the configured arguments. | Runs when YOLOEngine.detect reaches the expression. | self.model.model.parameters |
| 262 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 263 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 264 | actual_device = str( | Assignment / annotation | Updates actual_device from str(parameter.device). | Evaluated in YOLOEngine.detect; state changes may affect later calls. | actual_device |
| 265 | parameter.device | Statement / continuation | Contributes parameter.device to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.detect; effects depend on adjacent lines. | Enclosing construct |
| 266 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 267 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 268 | expected_dtype = ( | Assignment / annotation | Updates expected_dtype from torch.float16 if self.half_precision else torch.float32. | Evaluated in YOLOEngine.detect; state changes may affect later calls. | expected_dtype |
| 269 | torch.float16 | Statement / continuation | Contributes torch.float16 to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.detect; effects depend on adjacent lines. | Enclosing construct |
| 270 | if self.half_precision | Statement / continuation | Contributes if self.half_precision to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.detect; effects depend on adjacent lines. | Enclosing construct |
| 271 | else torch.float32 | Statement / continuation | Contributes else torch.float32 to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.detect; effects depend on adjacent lines. | Enclosing construct |
| 272 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 273 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 274 | if parameter.dtype != expected_dtype: | Conditional | Checks parameter.dtype != expected_dtype. | Only the matching branch executes in YOLOEngine.detect. | Branch body |
| 275 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 276 | raise RuntimeError( | Exception | Raises RuntimeError(f'Unexpected model precision: {parameter.dtype}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 277 | f"Unexpected model precision: " | Statement / continuation | Contributes f"Unexpected model precision: " to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.detect; effects depend on adjacent lines. | Enclosing construct |
| 278 | f"{parameter.dtype}" | Statement / continuation | Contributes f"{parameter.dtype}" to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.detect; effects depend on adjacent lines. | Enclosing construct |
| 279 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 280 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 281 | actual_precision = ( | Assignment / annotation | Updates actual_precision from 'fp16' if parameter.dtype == torch.float16 else 'fp32'. | Evaluated in YOLOEngine.detect; state changes may affect later calls. | actual_precision |
| 282 | "fp16" | Statement / continuation | Contributes "fp16" to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.detect; effects depend on adjacent lines. | Enclosing construct |
| 283 | if parameter.dtype == torch.float16 | Statement / continuation | Contributes if parameter.dtype == torch.float16 to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.detect; effects depend on adjacent lines. | Enclosing construct |
| 284 | else "fp32" | Statement / continuation | Contributes else "fp32" to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.detect; effects depend on adjacent lines. | Enclosing construct |
| 285 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 286 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 287 | expected_device = ( | Assignment / annotation | Updates expected_device from 'cuda' if self.use_cuda else 'cpu'. | Evaluated in YOLOEngine.detect; state changes may affect later calls. | expected_device |
| 288 | "cuda" if self.use_cuda else "cpu" | Statement / continuation | Contributes "cuda" if self.use_cuda else "cpu" to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.detect; effects depend on adjacent lines. | Enclosing construct |
| 289 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 290 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 291 | if parameter.device.type != expected_device: | Conditional | Checks parameter.device.type != expected_device. | Only the matching branch executes in YOLOEngine.detect. | Branch body |
| 292 | raise RuntimeError( | Exception | Raises RuntimeError(f'Unexpected model device: {actual_device}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 293 | f"Unexpected model device: " | Statement / continuation | Contributes f"Unexpected model device: " to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.detect; effects depend on adjacent lines. | Enclosing construct |
| 294 | f"{actual_device}" | Statement / continuation | Contributes f"{actual_device}" to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.detect; effects depend on adjacent lines. | Enclosing construct |
| 295 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 296 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 297 | result = { | Assignment / annotation | Updates result from {'model': self.model_path.name, 'device': actual_device, 'precision': actual_precision, 'width': width, 'height': height, 'inference_size': self.image_size, 'c…. | Evaluated in YOLOEngine.detect; state changes may affect later calls. | result |
| 298 | "model": self.model_path.name, | Statement / continuation | Contributes "model": self.model_path.name, to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.detect; effects depend on adjacent lines. | Enclosing construct |
| 299 | "device": actual_device, | Statement / continuation | Contributes "device": actual_device, to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.detect; effects depend on adjacent lines. | Enclosing construct |
| 300 | "precision": actual_precision, | Statement / continuation | Contributes "precision": actual_precision, to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.detect; effects depend on adjacent lines. | Enclosing construct |
| 301 | "width": width, | Statement / continuation | Contributes "width": width, to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.detect; effects depend on adjacent lines. | Enclosing construct |
| 302 | "height": height, | Statement / continuation | Contributes "height": height, to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.detect; effects depend on adjacent lines. | Enclosing construct |
| 303 | "inference_size": self.image_size, | Statement / continuation | Contributes "inference_size": self.image_size, to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.detect; effects depend on adjacent lines. | Enclosing construct |
| 304 | "confidence_threshold": ( | Statement / continuation | Contributes "confidence_threshold": ( to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.detect; effects depend on adjacent lines. | Enclosing construct |
| 305 | self.min_confidence | Statement / continuation | Contributes self.min_confidence to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.detect; effects depend on adjacent lines. | Enclosing construct |
| 306 | ), | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 307 | "iou_threshold": self.iou_threshold, | Statement / continuation | Contributes "iou_threshold": self.iou_threshold, to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.detect; effects depend on adjacent lines. | Enclosing construct |
| 308 | "bbox_format": "xyxy", | Statement / continuation | Contributes "bbox_format": "xyxy", to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.detect; effects depend on adjacent lines. | Enclosing construct |
| 309 | "bbox_coordinate_space": "input_image", | Statement / continuation | Contributes "bbox_coordinate_space": "input_image", to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.detect; effects depend on adjacent lines. | Enclosing construct |
| 310 | "inference_seconds": elapsed, | Statement / continuation | Contributes "inference_seconds": elapsed, to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.detect; effects depend on adjacent lines. | Enclosing construct |
| 311 | "detection_count": len(detections), | Function or method call | Applies len to detections. | Runs when YOLOEngine.detect reaches the expression. | len |
| 312 | "detections": detections, | Statement / continuation | Contributes "detections": detections, to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.detect; effects depend on adjacent lines. | Enclosing construct |
| 313 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 314 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 315 | return result, raw_result | Return | Exits with (result, raw_result). | Control and any result return to the caller. | Caller |
| 316 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 317 | def detect_file(self, image_path): | Function definition | Binds detect_file with arguments self, image_path . | Defines the callable during module or class initialization; body runs on invocation. | detect_file |
| 318 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 319 | image_path = Path(image_path) | Assignment / annotation | Updates image_path from Path(image_path). | Evaluated in YOLOEngine.detect_file; state changes may affect later calls. | image_path |
| 320 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 321 | if not image_path.is_file(): | Conditional | Checks not image_path.is_file(). | Only the matching branch executes in YOLOEngine.detect_file. | Branch body |
| 322 | raise FileNotFoundError(image_path) | Exception | Raises FileNotFoundError(image_path). | Unwinds until a compatible handler catches it. | Exception handlers |
| 323 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 324 | image = cv2.imread(str(image_path)) | Assignment / annotation | Updates image from cv2.imread(str(image_path)). | Evaluated in YOLOEngine.detect_file; state changes may affect later calls. | image |
| 325 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 326 | if image is None: | Conditional | Checks image is None. | Only the matching branch executes in YOLOEngine.detect_file. | Branch body |
| 327 | raise ValueError( | Exception | Raises ValueError(f'Cannot decode: {image_path}'). | Unwinds until a compatible handler catches it. | Exception handlers |
| 328 | f"Cannot decode: {image_path}" | Statement / continuation | Contributes f"Cannot decode: {image_path}" to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine.detect_file; effects depend on adjacent lines. | Enclosing construct |
| 329 | ) | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 330 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 331 | return self.detect(image) | Return | Exits with self.detect(image). | Control and any result return to the caller. | Caller |
| 332 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 333 | @staticmethod | Statement / continuation | Contributes @staticmethod to the surrounding expression, declaration or configuration. | Interpreted in YOLOEngine; effects depend on adjacent lines. | Enclosing construct |
| 334 | def annotate(raw_result): | Function definition | Binds annotate with arguments raw_result . | Defines the callable during module or class initialization; body runs on invocation. | annotate |
| 335 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 336 | return raw_result.plot() | Return | Exits with raw_result.plot(). | Control and any result return to the caller. | Caller |

