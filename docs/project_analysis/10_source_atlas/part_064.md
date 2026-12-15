# Source atlas · Part 64

[Complete project analysis](../../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md) · [Section 10 index](../10_source_atlas.md) · [Previous part](part_063.md) · [Next part](part_065.md)

<a id="f-d82b085804fd22"></a>

#### 10.656 Booster_T2/dashboard/frontend/src/test/fixtures/mapping_booster_saved.json

- Package and format — · json · test/development. 394 lines.
- Role mapping booster saved — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```json
    1  {
    2   "robot_id": "booster_t2",
    3   "server_time": 1791424392094.1914,
    4   "available": true,
    5   "active": true,
    6   "state": "IDLE",
    7   "detail": "Ready: start a new map, or continue the working map or a saved one",
    8   "mode": null,
    9   "elapsed_s": null,
   10   "pid": null,
   11   "cpu_percent": null,
   12   "inputs": [
   13    {
   14     "key": "color",
   15     "label": "Head colour",
   16     "state": "OK",
   17     "source": "/camera/head/color/image_raw",
   18     "value": null,
   19     "detail": ""
   20    },
   21    {
   22     "key": "depth",
   23     "label": "Head depth",
   24     "state": "OK",
   25     "source": "/camera/head/aligned_depth_to_color/image_raw",
   26     "value": null,
   27     "detail": ""
   28    },
   29    {
   30     "key": "camera_info",
   31     "label": "Camera info",
   32     "state": "OK",
   33     "source": "/camera/head/color/camera_info",
   34     "value": null,
   35     "detail": ""
   36    },
   37    {
   38     "key": "imu",
   39     "label": "IMU",
   40     "state": "OK",
   41     "source": "/low_state",
   42     "value": null,
   43     "detail": "/low_state's IMU, converted by the T2 mapping node"
   44    },
   45    {
   46     "key": "tf",
   47     "label": "Camera TF",
   48     "state": "WAITING",
   49     "source": null,
   50     "value": null,
   51     "detail": "Decided at start: the robot's /tf where it places the head camera, the T2 URDF and joint angles elsewhere"
   52    },
   53    {
   54     "key": "clock",
   55     "label": "Robot clock",
   56     "state": "WAITING",
   57     "source": null,
   58     "value": null,
   59     "detail": "Measured at start from the camera's stamps"
   60    }
   61   ],
   62   "odometry": null,
   63   "slam": {
   64    "nodes": 69,
   65    "working_memory": 60,
   66    "loop_closures": 37,
   67    "last_loop_id": 40,
   68    "time_ms": null,
   69    "rate_hz": null,
   70    "path_length_m": 22.21
   71   },
   72   "body": null,
   73   "pose": null,
   74   "path": [
   75    [
   76     0.14,
   77     -0.828
   78    ],
   79    [
   80     0.253,
   81     -0.56
   82    ],
   83    [
   84     0.222,
   85     -0.33
   86    ],
   87    [
   88     0.091,
   89     -0.115
   90    ],
   91    [
   92     -0.168,
   93     0.092
   94    ],
   95    [
   96     -0.449,
   97     0.251
   98    ],
   99    [
  100     -0.764,
  101     0.363
  102    ],
  103    [
  104     -1.164,
  105     0.443
  106    ],
  107    [
  108     -1.524,
  109     0.471
  110    ],
  111    [
  112     -2.029,
  113     0.452
  114    ],
  115    [
  116     -2.406,
  117     0.394
  118    ],
  119    [
  120     -2.778,
  121     0.286
  122    ],
  123    [
  124     -3.095,
  125     0.134
  126    ],
  127    [
  128     -3.348,
  129     -0.041
  130    ],
  131    [
  132     -3.501,
  133     -0.231
  134    ],
  135    [
  136     -3.554,
  137     -0.453
  138    ],
  139    [
  140     -3.566,
  141     -0.701
  142    ],
  143    [
  144     -3.462,
  145     -0.911
  146    ],
  147    [
  148     -3.266,
  149     -1.107
  150    ],
  151    [
  152     -3.032,
  153     -1.252
  154    ],
  155    [
  156     -2.656,
  157     -1.409
  158    ],
  159    [
  160     -2.279,
  161     -1.499
  162    ],
  163    [
  164     -1.909,
  165     -1.543
  166    ],
  167    [
  168     -1.484,
  169     -1.545
  170    ],
  171    [
  172     -1.124,
  173     -1.499
  174    ],
  175    [
  176     -0.736,
  177     -1.412
  178    ],
  179    [
  180     -0.381,
  181     -1.283
  182    ],
  183    [
  184     -0.058,
  185     -1.073
  186    ],
  187    [
  188     0.132,
  189     -0.867
  190    ],
  191    [
  192     0.229,
  193     -0.653
  194    ],
  195    [
  196     0.242,
  197     -0.436
  198    ],
  199    [
  200     0.17,
  201     -0.216
  202    ],
  203    [
  204     0.003,
  205     -0.022
  206    ],
  207    [
  208     -0.258,
  209     0.158
  210    ],
  211    [
  212     -0.579,
  213     0.304
  214    ],
  215    [
  216     -0.938,
  217     0.404
  218    ],
  219    [
  220     -1.355,
  221     0.458
  222    ],
  223    [
  224     -1.778,
  225     0.462
  226    ],
  227    [
  228     -2.175,
  229     0.437
  230    ],
  231    [
  232     -2.561,
  233     0.349
  234    ],
  235    [
  236     -2.897,
  237     0.243
  238    ],
  239    [
  240     -3.179,
  241     0.101
  242    ],
  243    [
  244     -3.374,
  245     -0.08
  246    ],
  247    [
  248     -3.528,
  249     -0.287
  250    ],
  251    [
  252     -3.59,
  253     -0.505
  254    ],
  255    [
  256     -3.546,
  257     -0.762
  258    ],
  259    [
  260     -3.41,
  261     -0.963
  262    ],
  263    [
  264     -3.217,
  265     -1.139
  266    ],
  267    [
  268     -2.941,
  269     -1.288
  270    ],
  271    [
  272     -2.624,
  273     -1.406
  274    ],
  275    [
  276     -2.236,
  277     -1.494
  278    ],
  279    [
  280     -1.823,
  281     -1.54
  282    ],
  283    [
  284     -1.452,
  285     -1.524
  286    ],
  287    [
  288     -1.058,
  289     -1.473
  290    ],
  291    [
  292     -0.683,
  293     -1.384
  294    ],
  295    [
  296     -0.357,
  297     -1.242
  298    ],
  299    [
  300     -0.097,
  301     -1.081
  302    ],
  303    [
  304     0.093,
  305     -0.887
  306    ],
  307    [
  308     0.198,
  309     -0.682
  310    ],
  311    [
  312     0.219,
  313     -0.47
  314    ],
  315    [
  316     0.146,
  317     -0.257
  318    ],
  319    [
  320     0.006,
  321     -0.071
  322    ],
  323    [
  324     -0.237,
  325     0.11
  326    ],
  327    [
  328     -0.533,
  329     0.252
  330    ],
  331    [
  332     -0.87,
  333     0.354
  334    ],
  335    [
  336     -1.221,
  337     0.42
  338    ],
  339    [
  340     -1.595,
  341     0.445
  342    ],
  343    [
  344     -2.066,
  345     0.416
  346    ],
  347    [
  348     -2.457,
  349     0.343
  350    ]
  351   ],
  352   "grid": {
  353    "seq": 69,
  354    "width": 182,
  355    "height": 143,
  356    "resolution_m": 0.05000000074505806,
  357    "origin_x": -6.221843719482422,
  358    "origin_y": -4.004765510559082,
  359    "url": "/api/robots/booster_t2/navigation/mapping/grid?seq=69",
  360    "age_s": 8.6,
  361    "free_m2": 37.72,
  362    "occupied_m2": 5.03
  363   },
  364   "database": {
  365    "path": "/home/member1/.local/share/robot_dashboard/mapping/rtabmap.db",
  366    "exists": true,
  367    "size_mb": 16.5,
  368    "unsaved": false,
  369    "loaded_from": "Lab room"
  370   },
  371   "maps": [
  372    {
  373     "name": "Lab room",
  374     "created_ms": 1791424392064.678,
  375     "size_mb": 16.5,
  376     "width": 182,
  377     "height": 143,
  378     "resolution_m": 0.05000000074505806,
  379     "nodes": 69,
  380     "grid_url": "/api/robots/booster_t2/navigation/maps/Lab%20room/grid"
  381    }
  382   ],
  383   "log": [
  384    "[rgbd_odometry-3] [ WARN] (2026-10-07 18:52:38.464) MsgConversion.cpp:2026::getTransform() (getting transform \"t2_ground\" -> \"head_camera_color_optical_frame\") Lookup would require extrapolation into the future.  Requested time 1791424359.340109 but the latest data is at time 1791424359.173550, when looking up transform from frame [head_camera_color_optical_frame] to frame [t2_ground] (wait_for_transform=0.200000)",
  385    "[WARNING] [launch]: user interrupted with ctrl-c (SIGINT)",
  386    "[t2_mapping-1] Traceback (most recent call last):",
  387    "[ERROR] [rgbd_odometry-3]: process has died [pid 211628, exit code -2, cmd '/opt/ros/humble/lib/rtabmap_odom/rgbd_odometry --ros-args --log-level warn --ros-args -r __node:=rgbd_odometry -r __ns:=/booster_t2/mapping --params-file /tmp/launch_params_03k13rf6 -r imu:=/booster_t2/mapping/imu'].",
  388    "[ERROR] [rtabmap-4]: process has died [pid 211630, exit code -2, cmd '/opt/ros/humble/lib/rtabmap_slam/rtabmap --delete_db_on_start --ros-args --log-level warn --ros-args -r __node:=rtabmap -r __ns:=/booster_t2/mapping --params-file /tmp/launch_params_xd79wif0 -r imu:=/booster_t2/mapping/imu'].",
  389    "[ERROR] [t2_mapping-1]: process has died [pid 211624, exit code -2, cmd 'python3 -m mapping.t2_mapping_node --ros-args -r __ns:=/booster_t2/mapping -p camera_info_topic:=/camera/head/color/camera_info -p low_state_topic:=/low_state -p robot_imu_topic:=/imu/data -p imu_source:=auto -p ground_frame:=t2_ground -p odom_frame:=t2_vo_odom -p map_frame:=map']."
  390   ],
  391   "can_start": true,
  392   "can_stop": false,
  393   "can_save": true
  394  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 2 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3 | "server_time": 1791424392094.1914, | Configuration field | Sets server_time to 1791424392094.1914,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 4 | "available": true, | Configuration field | Sets available to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 5 | "active": true, | Configuration field | Sets active to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 6 | "state": "IDLE", | Configuration field | Sets state to "IDLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 7 | "detail": "Ready: start a new map, or continue the working map or a saved one", | Configuration field | Sets detail to "Ready: start a new map, or continue the working map or a saved one",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 8 | "mode": null, | Configuration field | Sets mode to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 9 | "elapsed_s": null, | Configuration field | Sets elapsed_s to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 10 | "pid": null, | Configuration field | Sets pid to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 11 | "cpu_percent": null, | Configuration field | Sets cpu_percent to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 12 | "inputs": [ | Configuration field | Sets inputs to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 13 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 14 | "key": "color", | Configuration field | Sets key to "color",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 15 | "label": "Head colour", | Configuration field | Sets label to "Head colour",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 16 | "state": "OK", | Configuration field | Sets state to "OK",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 17 | "source": "/camera/head/color/image_raw", | Configuration field | Sets source to "/camera/head/color/image_raw",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 18 | "value": null, | Configuration field | Sets value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 19 | "detail": "" | Configuration field | Sets detail to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 20 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 22 | "key": "depth", | Configuration field | Sets key to "depth",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 23 | "label": "Head depth", | Configuration field | Sets label to "Head depth",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 24 | "state": "OK", | Configuration field | Sets state to "OK",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 25 | "source": "/camera/head/aligned_depth_to_color/image_raw", | Configuration field | Sets source to "/camera/head/aligned_depth_to_color/image_raw",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 26 | "value": null, | Configuration field | Sets value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 27 | "detail": "" | Configuration field | Sets detail to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 28 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 29 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 30 | "key": "camera_info", | Configuration field | Sets key to "camera_info",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 31 | "label": "Camera info", | Configuration field | Sets label to "Camera info",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 32 | "state": "OK", | Configuration field | Sets state to "OK",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 33 | "source": "/camera/head/color/camera_info", | Configuration field | Sets source to "/camera/head/color/camera_info",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 34 | "value": null, | Configuration field | Sets value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 35 | "detail": "" | Configuration field | Sets detail to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 36 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 37 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 38 | "key": "imu", | Configuration field | Sets key to "imu",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 39 | "label": "IMU", | Configuration field | Sets label to "IMU",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 40 | "state": "OK", | Configuration field | Sets state to "OK",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 41 | "source": "/low_state", | Configuration field | Sets source to "/low_state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 42 | "value": null, | Configuration field | Sets value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 43 | "detail": "/low_state's IMU, converted by the T2 mapping node" | Configuration field | Sets detail to "/low_state's IMU, converted by the T2 mapping node". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 44 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 45 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 46 | "key": "tf", | Configuration field | Sets key to "tf",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 47 | "label": "Camera TF", | Configuration field | Sets label to "Camera TF",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 48 | "state": "WAITING", | Configuration field | Sets state to "WAITING",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 49 | "source": null, | Configuration field | Sets source to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 50 | "value": null, | Configuration field | Sets value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 51 | "detail": "Decided at start: the robot's /tf where it places the head camera, the T2 URDF and joint angles elsewhere" | Configuration field | Sets detail to "Decided at start: the robot's /tf where it places the head camera, the T2 URDF and joint angles elsewhere". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 52 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 53 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 54 | "key": "clock", | Configuration field | Sets key to "clock",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 55 | "label": "Robot clock", | Configuration field | Sets label to "Robot clock",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 56 | "state": "WAITING", | Configuration field | Sets state to "WAITING",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 57 | "source": null, | Configuration field | Sets source to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 58 | "value": null, | Configuration field | Sets value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 59 | "detail": "Measured at start from the camera's stamps" | Configuration field | Sets detail to "Measured at start from the camera's stamps". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 60 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 61 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 62 | "odometry": null, | Configuration field | Sets odometry to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 63 | "slam": { | Configuration field | Sets slam to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 64 | "nodes": 69, | Configuration field | Sets nodes to 69,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 65 | "working_memory": 60, | Configuration field | Sets working_memory to 60,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 66 | "loop_closures": 37, | Configuration field | Sets loop_closures to 37,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 67 | "last_loop_id": 40, | Configuration field | Sets last_loop_id to 40,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 68 | "time_ms": null, | Configuration field | Sets time_ms to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 69 | "rate_hz": null, | Configuration field | Sets rate_hz to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 70 | "path_length_m": 22.21 | Configuration field | Sets path_length_m to 22.21. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 71 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 72 | "body": null, | Configuration field | Sets body to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 73 | "pose": null, | Configuration field | Sets pose to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 74 | "path": [ | Configuration field | Sets path to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 75 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 76 | 0.14, | Statement / continuation | Contributes 0.14, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 | -0.828 | Statement / continuation | Contributes -0.828 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 79 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 80 | 0.253, | Statement / continuation | Contributes 0.253, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 81 | -0.56 | Statement / continuation | Contributes -0.56 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 82 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 83 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 84 | 0.222, | Statement / continuation | Contributes 0.222, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 85 | -0.33 | Statement / continuation | Contributes -0.33 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 86 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 87 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 88 | 0.091, | Statement / continuation | Contributes 0.091, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 89 | -0.115 | Statement / continuation | Contributes -0.115 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 90 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 91 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 92 | -0.168, | Statement / continuation | Contributes -0.168, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 93 | 0.092 | Statement / continuation | Contributes 0.092 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 94 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 95 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 96 | -0.449, | Statement / continuation | Contributes -0.449, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 97 | 0.251 | Statement / continuation | Contributes 0.251 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 98 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 99 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 100 | -0.764, | Statement / continuation | Contributes -0.764, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 101 | 0.363 | Statement / continuation | Contributes 0.363 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 102 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 103 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 104 | -1.164, | Statement / continuation | Contributes -1.164, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 105 | 0.443 | Statement / continuation | Contributes 0.443 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 106 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 107 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 108 | -1.524, | Statement / continuation | Contributes -1.524, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 109 | 0.471 | Statement / continuation | Contributes 0.471 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 110 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 111 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 112 | -2.029, | Statement / continuation | Contributes -2.029, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 113 | 0.452 | Statement / continuation | Contributes 0.452 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 114 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 115 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 116 | -2.406, | Statement / continuation | Contributes -2.406, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 117 | 0.394 | Statement / continuation | Contributes 0.394 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 118 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 119 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 120 | -2.778, | Statement / continuation | Contributes -2.778, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 121 | 0.286 | Statement / continuation | Contributes 0.286 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 122 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 123 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 124 | -3.095, | Statement / continuation | Contributes -3.095, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 125 | 0.134 | Statement / continuation | Contributes 0.134 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 126 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 127 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 128 | -3.348, | Statement / continuation | Contributes -3.348, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 129 | -0.041 | Statement / continuation | Contributes -0.041 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 130 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 131 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 132 | -3.501, | Statement / continuation | Contributes -3.501, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 133 | -0.231 | Statement / continuation | Contributes -0.231 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 134 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 135 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 136 | -3.554, | Statement / continuation | Contributes -3.554, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 137 | -0.453 | Statement / continuation | Contributes -0.453 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 138 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 139 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 140 | -3.566, | Statement / continuation | Contributes -3.566, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 141 | -0.701 | Statement / continuation | Contributes -0.701 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 142 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 143 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 144 | -3.462, | Statement / continuation | Contributes -3.462, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 145 | -0.911 | Statement / continuation | Contributes -0.911 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 146 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 147 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 148 | -3.266, | Statement / continuation | Contributes -3.266, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 149 | -1.107 | Statement / continuation | Contributes -1.107 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 150 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 151 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 152 | -3.032, | Statement / continuation | Contributes -3.032, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 153 | -1.252 | Statement / continuation | Contributes -1.252 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 154 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 155 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 156 | -2.656, | Statement / continuation | Contributes -2.656, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 157 | -1.409 | Statement / continuation | Contributes -1.409 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 158 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 159 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 160 | -2.279, | Statement / continuation | Contributes -2.279, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 161 | -1.499 | Statement / continuation | Contributes -1.499 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 162 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 163 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 164 | -1.909, | Statement / continuation | Contributes -1.909, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 165 | -1.543 | Statement / continuation | Contributes -1.543 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 166 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 167 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 168 | -1.484, | Statement / continuation | Contributes -1.484, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 169 | -1.545 | Statement / continuation | Contributes -1.545 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 170 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 171 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 172 | -1.124, | Statement / continuation | Contributes -1.124, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 173 | -1.499 | Statement / continuation | Contributes -1.499 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 174 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 175 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 176 | -0.736, | Statement / continuation | Contributes -0.736, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 177 | -1.412 | Statement / continuation | Contributes -1.412 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 178 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 179 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 180 | -0.381, | Statement / continuation | Contributes -0.381, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 181 | -1.283 | Statement / continuation | Contributes -1.283 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 182 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 183 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 184 | -0.058, | Statement / continuation | Contributes -0.058, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 185 | -1.073 | Statement / continuation | Contributes -1.073 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 186 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 187 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 188 | 0.132, | Statement / continuation | Contributes 0.132, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 189 | -0.867 | Statement / continuation | Contributes -0.867 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 190 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 191 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 192 | 0.229, | Statement / continuation | Contributes 0.229, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 193 | -0.653 | Statement / continuation | Contributes -0.653 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 194 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 195 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 196 | 0.242, | Statement / continuation | Contributes 0.242, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 197 | -0.436 | Statement / continuation | Contributes -0.436 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 198 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 199 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 200 | 0.17, | Statement / continuation | Contributes 0.17, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 201 | -0.216 | Statement / continuation | Contributes -0.216 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 202 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 203 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 204 | 0.003, | Statement / continuation | Contributes 0.003, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 205 | -0.022 | Statement / continuation | Contributes -0.022 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 206 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 207 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 208 | -0.258, | Statement / continuation | Contributes -0.258, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 209 | 0.158 | Statement / continuation | Contributes 0.158 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 210 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 211 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 212 | -0.579, | Statement / continuation | Contributes -0.579, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 213 | 0.304 | Statement / continuation | Contributes 0.304 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 214 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 215 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 216 | -0.938, | Statement / continuation | Contributes -0.938, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 217 | 0.404 | Statement / continuation | Contributes 0.404 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 218 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 219 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 220 | -1.355, | Statement / continuation | Contributes -1.355, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 221 | 0.458 | Statement / continuation | Contributes 0.458 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 222 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 223 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 224 | -1.778, | Statement / continuation | Contributes -1.778, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 225 | 0.462 | Statement / continuation | Contributes 0.462 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 226 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 227 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 228 | -2.175, | Statement / continuation | Contributes -2.175, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 229 | 0.437 | Statement / continuation | Contributes 0.437 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 230 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 231 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 232 | -2.561, | Statement / continuation | Contributes -2.561, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 233 | 0.349 | Statement / continuation | Contributes 0.349 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 234 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 235 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 236 | -2.897, | Statement / continuation | Contributes -2.897, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 237 | 0.243 | Statement / continuation | Contributes 0.243 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 238 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 239 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 240 | -3.179, | Statement / continuation | Contributes -3.179, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 241 | 0.101 | Statement / continuation | Contributes 0.101 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 242 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 243 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 244 | -3.374, | Statement / continuation | Contributes -3.374, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 245 | -0.08 | Statement / continuation | Contributes -0.08 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 246 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 247 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 248 | -3.528, | Statement / continuation | Contributes -3.528, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 249 | -0.287 | Statement / continuation | Contributes -0.287 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 250 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 251 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 252 | -3.59, | Statement / continuation | Contributes -3.59, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 253 | -0.505 | Statement / continuation | Contributes -0.505 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 254 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 255 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 256 | -3.546, | Statement / continuation | Contributes -3.546, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 257 | -0.762 | Statement / continuation | Contributes -0.762 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 258 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 259 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 260 | -3.41, | Statement / continuation | Contributes -3.41, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 261 | -0.963 | Statement / continuation | Contributes -0.963 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 262 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 263 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 264 | -3.217, | Statement / continuation | Contributes -3.217, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 265 | -1.139 | Statement / continuation | Contributes -1.139 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 266 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 267 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 268 | -2.941, | Statement / continuation | Contributes -2.941, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 269 | -1.288 | Statement / continuation | Contributes -1.288 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 270 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 271 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 272 | -2.624, | Statement / continuation | Contributes -2.624, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 273 | -1.406 | Statement / continuation | Contributes -1.406 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 274 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 275 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 276 | -2.236, | Statement / continuation | Contributes -2.236, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 277 | -1.494 | Statement / continuation | Contributes -1.494 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 278 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 279 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 280 | -1.823, | Statement / continuation | Contributes -1.823, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 281 | -1.54 | Statement / continuation | Contributes -1.54 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 282 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 283 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 284 | -1.452, | Statement / continuation | Contributes -1.452, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 285 | -1.524 | Statement / continuation | Contributes -1.524 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 286 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 287 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 288 | -1.058, | Statement / continuation | Contributes -1.058, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 289 | -1.473 | Statement / continuation | Contributes -1.473 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 290 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 291 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 292 | -0.683, | Statement / continuation | Contributes -0.683, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 293 | -1.384 | Statement / continuation | Contributes -1.384 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 294 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 295 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 296 | -0.357, | Statement / continuation | Contributes -0.357, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 297 | -1.242 | Statement / continuation | Contributes -1.242 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 298 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 299 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 300 | -0.097, | Statement / continuation | Contributes -0.097, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 301 | -1.081 | Statement / continuation | Contributes -1.081 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 302 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 303 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 304 | 0.093, | Statement / continuation | Contributes 0.093, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 305 | -0.887 | Statement / continuation | Contributes -0.887 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 306 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 307 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 308 | 0.198, | Statement / continuation | Contributes 0.198, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 309 | -0.682 | Statement / continuation | Contributes -0.682 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 310 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 311 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 312 | 0.219, | Statement / continuation | Contributes 0.219, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 313 | -0.47 | Statement / continuation | Contributes -0.47 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 314 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 315 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 316 | 0.146, | Statement / continuation | Contributes 0.146, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 317 | -0.257 | Statement / continuation | Contributes -0.257 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 318 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 319 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 320 | 0.006, | Statement / continuation | Contributes 0.006, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 321 | -0.071 | Statement / continuation | Contributes -0.071 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 322 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 323 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 324 | -0.237, | Statement / continuation | Contributes -0.237, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 325 | 0.11 | Statement / continuation | Contributes 0.11 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 326 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 327 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 328 | -0.533, | Statement / continuation | Contributes -0.533, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 329 | 0.252 | Statement / continuation | Contributes 0.252 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 330 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 331 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 332 | -0.87, | Statement / continuation | Contributes -0.87, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 333 | 0.354 | Statement / continuation | Contributes 0.354 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 334 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 335 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 336 | -1.221, | Statement / continuation | Contributes -1.221, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 337 | 0.42 | Statement / continuation | Contributes 0.42 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 338 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 339 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 340 | -1.595, | Statement / continuation | Contributes -1.595, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 341 | 0.445 | Statement / continuation | Contributes 0.445 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 342 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 343 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 344 | -2.066, | Statement / continuation | Contributes -2.066, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 345 | 0.416 | Statement / continuation | Contributes 0.416 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 346 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 347 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 348 | -2.457, | Statement / continuation | Contributes -2.457, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 349 | 0.343 | Statement / continuation | Contributes 0.343 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 350 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 351 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 352 | "grid": { | Configuration field | Sets grid to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 353 | "seq": 69, | Configuration field | Sets seq to 69,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 354 | "width": 182, | Configuration field | Sets width to 182,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 355 | "height": 143, | Configuration field | Sets height to 143,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 356 | "resolution_m": 0.05000000074505806, | Configuration field | Sets resolution_m to 0.05000000074505806,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 357 | "origin_x": -6.221843719482422, | Configuration field | Sets origin_x to -6.221843719482422,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 358 | "origin_y": -4.004765510559082, | Configuration field | Sets origin_y to -4.004765510559082,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 359 | "url": "/api/robots/booster_t2/navigation/mapping/grid?seq=69", | Configuration field | Sets url to "/api/robots/booster_t2/navigation/mapping/grid?seq=69",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 360 | "age_s": 8.6, | Configuration field | Sets age_s to 8.6,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 361 | "free_m2": 37.72, | Configuration field | Sets free_m2 to 37.72,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 362 | "occupied_m2": 5.03 | Configuration field | Sets occupied_m2 to 5.03. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 363 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 364 | "database": { | Configuration field | Sets database to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 365 | "path": "/home/member1/.local/share/robot_dashboard/mapping/rtabmap.db", | Configuration field | Sets path to "/home/member1/.local/share/robot_dashboard/mapping/rtabmap.db",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 366 | "exists": true, | Configuration field | Sets exists to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 367 | "size_mb": 16.5, | Configuration field | Sets size_mb to 16.5,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 368 | "unsaved": false, | Configuration field | Sets unsaved to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 369 | "loaded_from": "Lab room" | Configuration field | Sets loaded_from to "Lab room". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 370 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 371 | "maps": [ | Configuration field | Sets maps to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 372 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 373 | "name": "Lab room", | Configuration field | Sets name to "Lab room",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 374 | "created_ms": 1791424392064.678, | Configuration field | Sets created_ms to 1791424392064.678,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 375 | "size_mb": 16.5, | Configuration field | Sets size_mb to 16.5,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 376 | "width": 182, | Configuration field | Sets width to 182,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 377 | "height": 143, | Configuration field | Sets height to 143,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 378 | "resolution_m": 0.05000000074505806, | Configuration field | Sets resolution_m to 0.05000000074505806,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 379 | "nodes": 69, | Configuration field | Sets nodes to 69,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 380 | "grid_url": "/api/robots/booster_t2/navigation/maps/Lab%20room/grid" | Configuration field | Sets grid_url to "/api/robots/booster_t2/navigation/maps/Lab%20room/grid". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 381 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 382 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 383 | "log": [ | Configuration field | Sets log to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 384 | "[rgbd_odometry-3] [ WARN] (2026-10-07 18:52:38.464) MsgConversion.cpp:2026::getTransform() (getting transform \\"t2_ground\\" -&gt; \\"head_camera_color_optical_frame\\") Lookup would require extrapolation into the future.  Requested time 1791424359.340109 but the latest data is at time 1791424359.173550, when looking up transform from frame [head_camera_color_optical_frame] to frame [t2_ground] (wait_for_transform=0.200000)", | Statement / continuation | Contributes "[rgbd_odometry-3] [ WARN] (2026-10-07 18:52:38.464) MsgConversion.cpp:2026::getTransform() (getting transform \\"t2_ground\\" -&gt; \\"head_camera_color_o… to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 385 | "[WARNING] [launch]: user interrupted with ctrl-c (SIGINT)", | Statement / continuation | Contributes "[WARNING] [launch]: user interrupted with ctrl-c (SIGINT)", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 386 | "[t2_mapping-1] Traceback (most recent call last):", | Statement / continuation | Contributes "[t2_mapping-1] Traceback (most recent call last):", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 387 | "[ERROR] [rgbd_odometry-3]: process has died [pid 211628, exit code -2, cmd '/opt/ros/humble/lib/rtabmap_odom/rgbd_odometry --ros-args --log-level warn --ros-args -r __node:=rgbd_odometry -r __ns:=/booster_t2/mapping --params-file /tmp/launch_params_03k13rf6 -r imu:=/booster_t2/mapping/imu'].", | Statement / continuation | Contributes "[ERROR] [rgbd_odometry-3]: process has died [pid 211628, exit code -2, cmd '/opt/ros/humble/lib/rtabmap_odom/rgbd_odometry --ros-args --log-level wa… to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 388 | "[ERROR] [rtabmap-4]: process has died [pid 211630, exit code -2, cmd '/opt/ros/humble/lib/rtabmap_slam/rtabmap --delete_db_on_start --ros-args --log-level warn --ros-args -r __node:=rtabmap -r __ns:=/booster_t2/mapping --params-file /tmp/launch_params_xd79wif0 -r imu:=/booster_t2/mapping/imu'].", | Statement / continuation | Contributes "[ERROR] [rtabmap-4]: process has died [pid 211630, exit code -2, cmd '/opt/ros/humble/lib/rtabmap_slam/rtabmap --delete_db_on_start --ros-args --log… to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 389 | "[ERROR] [t2_mapping-1]: process has died [pid 211624, exit code -2, cmd 'python3 -m mapping.t2_mapping_node --ros-args -r __ns:=/booster_t2/mapping -p camera_info_topic:=/camera/head/color/camera_info -p low_state_topic:=/low_state -p robot_imu_topic:=/imu/data -p imu_source:=auto -p ground_frame:=t2_ground -p odom_frame:=t2_vo_odom -p map_frame:=map']." | Statement / continuation | Contributes "[ERROR] [t2_mapping-1]: process has died [pid 211624, exit code -2, cmd 'python3 -m mapping.t2_mapping_node --ros-args -r __ns:=/booster_t2/mapping … to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 390 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 391 | "can_start": true, | Configuration field | Sets can_start to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 392 | "can_stop": false, | Configuration field | Sets can_stop to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 393 | "can_save": true | Configuration field | Sets can_save to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 394 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-2b0df2ecf768b1"></a>

#### 10.657 Booster_T2/dashboard/frontend/src/test/fixtures/mapping_mock_unavailable.json

- Package and format — · json · test/development. 31 lines.
- Role mapping mock unavailable — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```json
    1  {
    2   "robot_id": "booster_t2",
    3   "server_time": 1791424571761.301,
    4   "available": false,
    5   "active": true,
    6   "state": "UNAVAILABLE",
    7   "detail": "Mock mode: mapping needs the robot's head camera and IMU (start the dashboard with --ros)",
    8   "mode": null,
    9   "elapsed_s": null,
   10   "pid": null,
   11   "cpu_percent": null,
   12   "inputs": [],
   13   "odometry": null,
   14   "slam": null,
   15   "body": null,
   16   "pose": null,
   17   "path": [],
   18   "grid": null,
   19   "database": {
   20    "path": "/home/member1/.local/share/robot_dashboard/mapping/rtabmap.db",
   21    "exists": false,
   22    "size_mb": null,
   23    "unsaved": false,
   24    "loaded_from": null
   25   },
   26   "maps": [],
   27   "log": [],
   28   "can_start": false,
   29   "can_stop": false,
   30   "can_save": false
   31  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 2 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3 | "server_time": 1791424571761.301, | Configuration field | Sets server_time to 1791424571761.301,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 4 | "available": false, | Configuration field | Sets available to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 5 | "active": true, | Configuration field | Sets active to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 6 | "state": "UNAVAILABLE", | Configuration field | Sets state to "UNAVAILABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 7 | "detail": "Mock mode: mapping needs the robot's head camera and IMU (start the dashboard with --ros)", | Configuration field | Sets detail to "Mock mode: mapping needs the robot's head camera and IMU (start the dashboard with --ros)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 8 | "mode": null, | Configuration field | Sets mode to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 9 | "elapsed_s": null, | Configuration field | Sets elapsed_s to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 10 | "pid": null, | Configuration field | Sets pid to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 11 | "cpu_percent": null, | Configuration field | Sets cpu_percent to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 12 | "inputs": [], | Configuration field | Sets inputs to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 13 | "odometry": null, | Configuration field | Sets odometry to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 14 | "slam": null, | Configuration field | Sets slam to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 15 | "body": null, | Configuration field | Sets body to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 16 | "pose": null, | Configuration field | Sets pose to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 17 | "path": [], | Configuration field | Sets path to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 18 | "grid": null, | Configuration field | Sets grid to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 19 | "database": { | Configuration field | Sets database to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 20 | "path": "/home/member1/.local/share/robot_dashboard/mapping/rtabmap.db", | Configuration field | Sets path to "/home/member1/.local/share/robot_dashboard/mapping/rtabmap.db",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 21 | "exists": false, | Configuration field | Sets exists to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 22 | "size_mb": null, | Configuration field | Sets size_mb to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 23 | "unsaved": false, | Configuration field | Sets unsaved to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 24 | "loaded_from": null | Configuration field | Sets loaded_from to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 25 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 26 | "maps": [], | Configuration field | Sets maps to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 27 | "log": [], | Configuration field | Sets log to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 28 | "can_start": false, | Configuration field | Sets can_start to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 29 | "can_stop": false, | Configuration field | Sets can_stop to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 30 | "can_save": false | Configuration field | Sets can_save to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 31 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-c63255401637c8"></a>

#### 10.658 Booster_T2/dashboard/frontend/src/test/fixtures/motion_catalog.json

- Package and format — · json · test/development. 975 lines.
- Role motion catalog — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```json
    1  {
    2    "robot_id": "booster_t2",
    3    "categories": [
    4      {
    5        "key": "posture",
    6        "label": "Posture",
    7        "total": 7,
    8        "available": 6
    9      },
   10      {
   11        "key": "builtin",
   12        "label": "Built-in Actions",
   13        "total": 11,
   14        "available": 5
   15      },
   16      {
   17        "key": "head",
   18        "label": "Head",
   19        "total": 5,
   20        "available": 5
   21      },
   22      {
   23        "key": "arms",
   24        "label": "Arms",
   25        "total": 4,
   26        "available": 0
   27      },
   28      {
   29        "key": "gripper",
   30        "label": "Gripper",
   31        "total": 4,
   32        "available": 4
   33      },
   34      {
   35        "key": "dexterous_hand",
   36        "label": "Dexterous Hand",
   37        "total": 6,
   38        "available": 6
   39      },
   40      {
   41        "key": "trajectory",
   42        "label": "Custom Trajectory",
   43        "total": 6,
   44        "available": 1
   45      }
   46    ],
   47    "actions": [
   48      {
   49        "id": "mode_prepare",
   50        "label": "Prepare (Stand)",
   51        "category": "posture",
   52        "group": "Robot Modes",
   53        "description": "Two-foot standing posture before walking",
   54        "availability": "DRY_RUN",
   55        "availability_detail": "T2-supported: dry-run validation only",
   56        "requirement": null,
   57        "hazard": null,
   58        "param": null,
   59        "modes": [
   60          "dry_run",
   61          "simulate"
   62        ],
   63        "mode_detail": null,
   64        "extensions": {
   65          "t2_support": "SUPPORTED",
   66          "sdk_call": "ChangeMode(RobotMode::kPrepare)",
   67          "section": "Section 12"
   68        }
   69      },
   70      {
   71        "id": "mode_walking",
   72        "label": "Walking Mode",
   73        "category": "posture",
   74        "group": "Robot Modes",
   75        "description": "Enable locomotion and walking-mode actions",
   76        "availability": "DRY_RUN",
   77        "availability_detail": "T2-supported: dry-run validation only",
   78        "requirement": null,
   79        "hazard": null,
   80        "param": null,
   81        "modes": [
   82          "dry_run",
   83          "simulate"
   84        ],
   85        "mode_detail": null,
   86        "extensions": {
   87          "t2_support": "SUPPORTED",
   88          "sdk_call": "ChangeMode(RobotMode::kWalking)",
   89          "section": "Sections 13-17"
   90        }
   91      },
   92      {
   93        "id": "mode_damping",
   94        "label": "Damping",
   95        "category": "posture",
   96        "group": "Robot Modes",
   97        "description": "All motors enter damping mode",
   98        "availability": "DRY_RUN",
   99        "availability_detail": "T2-supported: dry-run validation only",
  100        "requirement": null,
  101        "hazard": "Motors go limp: the robot may fall unless supported",
  102        "param": null,
  103        "modes": [
  104          "dry_run"
  105        ],
  106        "mode_detail": "Protected: may drop the robot. Dry run only until operator protection exists.",
  107        "extensions": {
  108          "t2_support": "SUPPORTED",
  109          "sdk_call": "ChangeMode(RobotMode::kDamping)",
  110          "section": "SDK"
  111        }
  112      },
  113      {
  114        "id": "get_up",
  115        "label": "Get Up",
  116        "category": "posture",
  117        "group": "Transitions",
  118        "description": "Recover to standing from lying (V1)",
  119        "availability": "DRY_RUN",
  120        "availability_detail": "T2-supported: dry-run validation only",
  121        "requirement": null,
  122        "hazard": null,
  123        "param": null,
  124        "modes": [
  125          "dry_run",
  126          "simulate"
  127        ],
  128        "mode_detail": null,
  129        "extensions": {
  130          "t2_support": "SUPPORTED",
  131          "sdk_call": "GetUp()",
  132          "section": "Section 12"
  133        }
  134      },
  135      {
  136        "id": "get_up_walking",
  137        "label": "Get Up \u2192 Walking",
  138        "category": "posture",
  139        "group": "Transitions",
  140        "description": "Get up and enter walking mode (V1)",
  141        "availability": "DRY_RUN",
  142        "availability_detail": "T2-supported: dry-run validation only",
  143        "requirement": null,
  144        "hazard": null,
  145        "param": null,
  146        "modes": [
  147          "dry_run",
  148          "simulate"
  149        ],
  150        "mode_detail": null,
  151        "extensions": {
  152          "t2_support": "SUPPORTED",
  153          "sdk_call": "GetUpWithMode(RobotMode::kWalking)",
  154          "section": "Section 24"
  155        }
  156      },
  157      {
  158        "id": "lie_down",
  159        "label": "Lie Down",
  160        "category": "posture",
  161        "group": "Transitions",
  162        "description": "Lower the robot to a lying posture",
  163        "availability": "DRY_RUN",
  164        "availability_detail": "T2-supported: dry-run validation only",
  165        "requirement": null,
  166        "hazard": null,
  167        "param": null,
  168        "modes": [
  169          "dry_run"
  170        ],
  171        "mode_detail": "Protected: may drop the robot. Dry run only until operator protection exists.",
  172        "extensions": {
  173          "t2_support": "SUPPORTED",
  174          "sdk_call": "LieDown()",
  175          "section": "Section 24"
  176        }
  177      },
  178      {
  179        "id": "get_up_soccer",
  180        "label": "Get Up \u2192 Soccer",
  181        "category": "posture",
  182        "group": "Transitions",
  183        "description": "Get up into soccer mode",
  184        "availability": "UNAVAILABLE",
  185        "availability_detail": "Not supported on T2 (SDK 1.7.3)",
  186        "requirement": null,
  187        "hazard": null,
  188        "param": null,
  189        "modes": [
  190          "dry_run"
  191        ],
  192        "mode_detail": null,
  193        "extensions": {
  194          "t2_support": "NOT_T2_SUPPORTED",
  195          "sdk_call": "GetUpWithMode(RobotMode::kSoccer)",
  196          "section": "Section 24"
  197        }
  198      },
  199      {
  200        "id": "wave_hand",
  201        "label": "Wave Hand",
  202        "category": "builtin",
  203        "group": "Gestures",
  204        "description": "Built-in hand-waving gesture",
  205        "availability": "DRY_RUN",
  206        "availability_detail": "T2-supported: dry-run validation only",
  207        "requirement": null,
  208        "hazard": null,
  209        "param": null,
  210        "modes": [
  211          "dry_run",
  212          "simulate"
  213        ],
  214        "mode_detail": null,
  215        "extensions": {
  216          "t2_support": "SUPPORTED",
  217          "sdk_call": "WaveHand()",
  218          "section": "Section 20"
  219        }
  220      },
  221      {
  222        "id": "handshake",
  223        "label": "Handshake",
  224        "category": "builtin",
  225        "group": "Gestures",
  226        "description": "Built-in handshake gesture",
  227        "availability": "DRY_RUN",
  228        "availability_detail": "T2-supported: dry-run validation only",
  229        "requirement": null,
  230        "hazard": null,
  231        "param": null,
  232        "modes": [
  233          "dry_run",
  234          "simulate"
  235        ],
  236        "mode_detail": null,
  237        "extensions": {
  238          "t2_support": "SUPPORTED",
  239          "sdk_call": "Handshake()",
  240          "section": "Section 20"
  241        }
  242      },
  243      {
  244        "id": "hand_on_chest",
  245        "label": "Hand on Chest Greeting",
  246        "category": "builtin",
  247        "group": "Gestures",
  248        "description": "Built-in greeting gesture",
  249        "availability": "DRY_RUN",
  250        "availability_detail": "T2-supported: dry-run validation only",
  251        "requirement": null,
  252        "hazard": null,
  253        "param": null,
  254        "modes": [
  255          "dry_run",
  256          "simulate"
  257        ],
  258        "mode_detail": null,
  259        "extensions": {
  260          "t2_support": "SUPPORTED",
  261          "sdk_call": "HandOnChestGreeting()",
  262          "section": "Section 20"
  263        }
  264      },
  265      {
  266        "id": "dance_bow_and_arrow",
  267        "label": "Bow and Arrow",
  268        "category": "builtin",
  269        "group": "Whole-Body Dances",
  270        "description": "Whole-body dance",
  271        "availability": "DRY_RUN",
  272        "availability_detail": "T2-supported: dry-run validation only",
  273        "requirement": null,
  274        "hazard": "Whole-body motion: clear space around the robot",
  275        "param": null,
  276        "modes": [
  277          "dry_run",
  278          "simulate"
  279        ],
  280        "mode_detail": null,
  281        "extensions": {
  282          "t2_support": "SUPPORTED",
  283          "sdk_call": "WholeBodyDance(WholeBodyDanceId::kBowAndArrow)",
  284          "section": "Section 20"
  285        }
  286      },
  287      {
  288        "id": "dance_charleston",
  289        "label": "Charleston",
  290        "category": "builtin",
  291        "group": "Whole-Body Dances",
  292        "description": "Whole-body dance",
  293        "availability": "DRY_RUN",
  294        "availability_detail": "T2-supported: dry-run validation only",
  295        "requirement": null,
  296        "hazard": "Whole-body motion: clear space around the robot",
  297        "param": null,
  298        "modes": [
  299          "dry_run",
  300          "simulate"
  301        ],
  302        "mode_detail": null,
  303        "extensions": {
  304          "t2_support": "SUPPORTED",
  305          "sdk_call": "WholeBodyDance(WholeBodyDanceId::kCharlestonDance)",
  306          "section": "Section 20"
  307        }
  308      },
  309      {
  310        "id": "dance",
  311        "label": "Dance (gesture set)",
  312        "category": "builtin",
  313        "group": "Whole-Body Dances",
  314        "description": "SDK Dance() family",
  315        "availability": "UNAVAILABLE",
  316        "availability_detail": "Not supported on T2 (SDK 1.7.3)",
  317        "requirement": null,
  318        "hazard": null,
  319        "param": null,
  320        "modes": [
  321          "dry_run"
  322        ],
  323        "mode_detail": null,
  324        "extensions": {
  325          "t2_support": "NOT_T2_SUPPORTED",
  326          "sdk_call": "Dance(...)",
  327          "section": "Section 24"
  328        }
  329      },
  330      {
  331        "id": "lion_dance",
  332        "label": "Lion Dance",
  333        "category": "builtin",
  334        "group": "Whole-Body Dances",
  335        "description": "Lion dance prepare / start / move",
  336        "availability": "UNAVAILABLE",
  337        "availability_detail": "Not supported on T2 (SDK 1.7.3)",
  338        "requirement": null,
  339        "hazard": null,
  340        "param": null,
  341        "modes": [
  342          "dry_run"
  343        ],
  344        "mode_detail": null,
  345        "extensions": {
  346          "t2_support": "NOT_T2_SUPPORTED",
  347          "sdk_call": "LionDancePrepare/Start/Move()",
  348          "section": "Section 24"
  349        }
  350      },
  351      {
  352        "id": "shoot",
  353        "label": "Shoot",
  354        "category": "builtin",
  355        "group": "Soccer & Gait",
  356        "description": "Powerful soccer shot",
  357        "availability": "TEST_LATER",
  358        "availability_detail": "Depends on robot configuration: test later",
  359        "requirement": null,
  360        "hazard": null,
  361        "param": null,
  362        "modes": [
  363          "dry_run"
  364        ],
  365        "mode_detail": null,
  366        "extensions": {
  367          "t2_support": "CONFIGURATION_DEPENDENT",
  368          "sdk_call": "Shoot()",
  369          "section": "Section 24"
  370        }
  371      },
  372      {
  373        "id": "visual_kick",
  374        "label": "Visual Kick",
  375        "category": "builtin",
  376        "group": "Soccer & Gait",
  377        "description": "Vision-guided kick",
  378        "availability": "TEST_LATER",
  379        "availability_detail": "Depends on robot configuration: test later",
  380        "requirement": null,
  381        "hazard": null,
  382        "param": null,
  383        "modes": [
  384          "dry_run"
  385        ],
  386        "mode_detail": null,
  387        "extensions": {
  388          "t2_support": "CONFIGURATION_DEPENDENT",
  389          "sdk_call": "VisualKick()",
  390          "section": "Section 24"
  391        }
  392      },
  393      {
  394        "id": "wbc_gait_enter",
  395        "label": "Enter WBC Gait",
  396        "category": "builtin",
  397        "group": "Soccer & Gait",
  398        "description": "Whole-body-control gait",
  399        "availability": "TEST_LATER",
  400        "availability_detail": "Depends on robot configuration: test later",
  401        "requirement": null,
  402        "hazard": null,
  403        "param": null,
  404        "modes": [
  405          "dry_run"
  406        ],
  407        "mode_detail": null,
  408        "extensions": {
  409          "t2_support": "CONFIGURATION_DEPENDENT",
  410          "sdk_call": "EnterWBCGait()",
  411          "section": "Section 24"
  412        }
  413      },
  414      {
  415        "id": "wbc_gait_exit",
  416        "label": "Exit WBC Gait",
  417        "category": "builtin",
  418        "group": "Soccer & Gait",
  419        "description": "Leave whole-body-control gait",
  420        "availability": "TEST_LATER",
  421        "availability_detail": "Depends on robot configuration: test later",
  422        "requirement": null,
  423        "hazard": null,
  424        "param": null,
  425        "modes": [
  426          "dry_run"
  427        ],
  428        "mode_detail": null,
  429        "extensions": {
  430          "t2_support": "CONFIGURATION_DEPENDENT",
  431          "sdk_call": "ExitWBCGait()",
  432          "section": "Section 24"
  433        }
  434      },
  435      {
  436        "id": "head_center",
  437        "label": "Center",
  438        "category": "head",
  439        "group": "Head Presets",
  440        "description": "pitch 0.00, yaw 0.00 rad",
  441        "availability": "DRY_RUN",
  442        "availability_detail": "T2-supported: dry-run validation only",
  443        "requirement": null,
  444        "hazard": null,
  445        "param": null,
  446        "modes": [
  447          "dry_run",
  448          "simulate"
  449        ],
  450        "mode_detail": null,
  451        "extensions": {
  452          "t2_support": "SUPPORTED",
  453          "sdk_call": "RotateHead(0.0, 0.0)",
  454          "section": "Section 18"
  455        }
  456      },
  457      {
  458        "id": "head_yaw_pos",
  459        "label": "Yaw +0.30",
  460        "category": "head",
  461        "group": "Head Presets",
  462        "description": "yaw +0.30 rad (limit)",
  463        "availability": "DRY_RUN",
  464        "availability_detail": "T2-supported: dry-run validation only",
  465        "requirement": null,
  466        "hazard": null,
  467        "param": null,
  468        "modes": [
  469          "dry_run",
  470          "simulate"
  471        ],
  472        "mode_detail": null,
  473        "extensions": {
  474          "t2_support": "SUPPORTED",
  475          "sdk_call": "RotateHead(0.0, +0.30)",
  476          "section": "Section 18"
  477        }
  478      },
  479      {
  480        "id": "head_yaw_neg",
  481        "label": "Yaw \u22120.30",
  482        "category": "head",
  483        "group": "Head Presets",
  484        "description": "yaw \u22120.30 rad (limit)",
  485        "availability": "DRY_RUN",
  486        "availability_detail": "T2-supported: dry-run validation only",
  487        "requirement": null,
  488        "hazard": null,
  489        "param": null,
  490        "modes": [
  491          "dry_run",
  492          "simulate"
  493        ],
  494        "mode_detail": null,
  495        "extensions": {
  496          "t2_support": "SUPPORTED",
  497          "sdk_call": "RotateHead(0.0, -0.30)",
  498          "section": "Section 18"
  499        }
  500      },
  501      {
  502        "id": "head_pitch_pos",
  503        "label": "Pitch +0.30",
  504        "category": "head",
  505        "group": "Head Presets",
  506        "description": "pitch +0.30 rad (limit)",
  507        "availability": "DRY_RUN",
  508        "availability_detail": "T2-supported: dry-run validation only",
  509        "requirement": null,
  510        "hazard": null,
  511        "param": null,
  512        "modes": [
  513          "dry_run",
  514          "simulate"
  515        ],
  516        "mode_detail": null,
  517        "extensions": {
  518          "t2_support": "SUPPORTED",
  519          "sdk_call": "RotateHead(+0.30, 0.0)",
  520          "section": "Section 18"
  521        }
  522      },
  523      {
  524        "id": "head_pitch_neg",
  525        "label": "Pitch \u22120.30",
  526        "category": "head",
  527        "group": "Head Presets",
  528        "description": "pitch \u22120.30 rad (limit)",
  529        "availability": "DRY_RUN",
  530        "availability_detail": "T2-supported: dry-run validation only",
  531        "requirement": null,
  532        "hazard": null,
  533        "param": null,
  534        "modes": [
  535          "dry_run",
  536          "simulate"
  537        ],
  538        "mode_detail": null,
  539        "extensions": {
  540          "t2_support": "SUPPORTED",
  541          "sdk_call": "RotateHead(-0.30, 0.0)",
  542          "section": "Section 18"
  543        }
  544      },
  545      {
  546        "id": "hand_ee_move",
  547        "label": "Hand End-Effector Move",
  548        "category": "arms",
  549        "group": "Cartesian Control",
  550        "description": "Cartesian single-hand motion",
  551        "availability": "UNAVAILABLE",
  552        "availability_detail": "Not supported on T2 (SDK 1.7.3)",
  553        "requirement": null,
  554        "hazard": null,
  555        "param": null,
  556        "modes": [
  557          "dry_run"
  558        ],
  559        "mode_detail": null,
  560        "extensions": {
  561          "t2_support": "NOT_T2_SUPPORTED",
  562          "sdk_call": "MoveHandEndEffector / V2",
  563          "section": "Section 21"
  564        }
  565      },
  566      {
  567        "id": "dual_hand_ee_move",
  568        "label": "Dual-Hand End-Effector Move",
  569        "category": "arms",
  570        "group": "Cartesian Control",
  571        "description": "Cartesian dual-hand motion",
  572        "availability": "UNAVAILABLE",
  573        "availability_detail": "Not supported on T2 (SDK 1.7.3)",
  574        "requirement": null,
  575        "hazard": null,
  576        "param": null,
  577        "modes": [
  578          "dry_run"
  579        ],
  580        "mode_detail": null,
  581        "extensions": {
  582          "t2_support": "NOT_T2_SUPPORTED",
  583          "sdk_call": "MoveDualHandEndEffector",
  584          "section": "Section 21"
  585        }
  586      },
  587      {
  588        "id": "hand_ee_stop",
  589        "label": "Stop Hand End-Effector",
  590        "category": "arms",
  591        "group": "Cartesian Control",
  592        "description": "Stop the K1/T1 Cartesian planner",
  593        "availability": "UNAVAILABLE",
  594        "availability_detail": "Not supported on T2 (SDK 1.7.3)",
  595        "requirement": null,
  596        "hazard": null,
  597        "param": null,
  598        "modes": [
  599          "dry_run"
  600        ],
  601        "mode_detail": null,
  602        "extensions": {
  603          "t2_support": "NOT_T2_SUPPORTED",
  604          "sdk_call": "StopHandEndEffector",
  605          "section": "Section 21"
  606        }
  607      },
  608      {
  609        "id": "upper_body_custom",
  610        "label": "Upper-Body Custom Control",
  611        "category": "arms",
  612        "group": "Custom Control",
  613        "description": "Direct upper-body control",
  614        "availability": "UNAVAILABLE",
  615        "availability_detail": "Excluded by project policy",
  616        "requirement": null,
  617        "hazard": null,
  618        "param": null,
  619        "modes": [
  620          "dry_run"
  621        ],
  622        "mode_detail": null,
  623        "extensions": {
  624          "t2_support": "EXCLUDED_BY_POLICY",
  625          "sdk_call": "UpperBodyCustomControl",
  626          "section": "Section 24"
  627        }
  628      },
  629      {
  630        "id": "gripper_open_left",
  631        "label": "Open Left",
  632        "category": "gripper",
  633        "group": "Gripper",
  634        "description": "Open the left gripper (position mode)",
  635        "availability": "DRY_RUN",
  636        "availability_detail": "T2-supported: dry-run validation only",
  637        "requirement": "Gripper end effector installed (JZ / YS gripper variant)",
  638        "hazard": null,
  639        "param": null,
  640        "modes": [
  641          "dry_run"
  642        ],
  643        "mode_detail": "Not an approved Booster action: dry run only.",
  644        "extensions": {
  645          "t2_support": "SUPPORTED",
  646          "sdk_call": "ControlGripper(LEFT, POSITION)",
  647          "section": "Section 22"
  648        }
  649      },
  650      {
  651        "id": "gripper_close_left",
  652        "label": "Close Left",
  653        "category": "gripper",
  654        "group": "Gripper",
  655        "description": "Close the left gripper (position mode)",
  656        "availability": "DRY_RUN",
  657        "availability_detail": "T2-supported: dry-run validation only",
  658        "requirement": "Gripper end effector installed (JZ / YS gripper variant)",
  659        "hazard": null,
  660        "param": null,
  661        "modes": [
  662          "dry_run"
  663        ],
  664        "mode_detail": "Not an approved Booster action: dry run only.",
  665        "extensions": {
  666          "t2_support": "SUPPORTED",
  667          "sdk_call": "ControlGripper(LEFT, POSITION)",
  668          "section": "Section 22"
  669        }
  670      },
  671      {
  672        "id": "gripper_open_right",
  673        "label": "Open Right",
  674        "category": "gripper",
  675        "group": "Gripper",
  676        "description": "Open the right gripper (position mode)",
  677        "availability": "DRY_RUN",
  678        "availability_detail": "T2-supported: dry-run validation only",
  679        "requirement": "Gripper end effector installed (JZ / YS gripper variant)",
  680        "hazard": null,
  681        "param": null,
  682        "modes": [
  683          "dry_run"
  684        ],
  685        "mode_detail": "Not an approved Booster action: dry run only.",
  686        "extensions": {
  687          "t2_support": "SUPPORTED",
  688          "sdk_call": "ControlGripper(RIGHT, POSITION)",
  689          "section": "Section 22"
  690        }
  691      },
  692      {
  693        "id": "gripper_close_right",
  694        "label": "Close Right",
  695        "category": "gripper",
  696        "group": "Gripper",
  697        "description": "Close the right gripper (position mode)",
  698        "availability": "DRY_RUN",
  699        "availability_detail": "T2-supported: dry-run validation only",
  700        "requirement": "Gripper end effector installed (JZ / YS gripper variant)",
  701        "hazard": null,
  702        "param": null,
  703        "modes": [
  704          "dry_run"
  705        ],
  706        "mode_detail": "Not an approved Booster action: dry run only.",
  707        "extensions": {
  708          "t2_support": "SUPPORTED",
  709          "sdk_call": "ControlGripper(RIGHT, POSITION)",
  710          "section": "Section 22"
  711        }
  712      },
  713      {
  714        "id": "hand_open_left",
  715        "label": "Open Left Hand",
  716        "category": "dexterous_hand",
  717        "group": "Dexterous Hand",
  718        "description": "Open the left hand (all axes)",
  719        "availability": "DRY_RUN",
  720        "availability_detail": "T2-supported: dry-run validation only",
  721        "requirement": "Dexterous hand installed and hand type verified (Section 23)",
  722        "hazard": null,
  723        "param": null,
  724        "modes": [
  725          "dry_run"
  726        ],
  727        "mode_detail": "Not an approved Booster action: dry run only.",
  728        "extensions": {
  729          "t2_support": "SUPPORTED",
  730          "sdk_call": "ControlDexterousHand(LEFT, ...)",
  731          "section": "Section 23"
  732        }
  733      },
  734      {
  735        "id": "hand_close_left",
  736        "label": "Close Left Hand",
  737        "category": "dexterous_hand",
  738        "group": "Dexterous Hand",
  739        "description": "Close the left hand (all axes)",
  740        "availability": "DRY_RUN",
  741        "availability_detail": "T2-supported: dry-run validation only",
  742        "requirement": "Dexterous hand installed and hand type verified (Section 23)",
  743        "hazard": null,
  744        "param": null,
  745        "modes": [
  746          "dry_run"
  747        ],
  748        "mode_detail": "Not an approved Booster action: dry run only.",
  749        "extensions": {
  750          "t2_support": "SUPPORTED",
  751          "sdk_call": "ControlDexterousHand(LEFT, ...)",
  752          "section": "Section 23"
  753        }
  754      },
  755      {
  756        "id": "hand_open_right",
  757        "label": "Open Right Hand",
  758        "category": "dexterous_hand",
  759        "group": "Dexterous Hand",
  760        "description": "Open the right hand (all axes)",
  761        "availability": "DRY_RUN",
  762        "availability_detail": "T2-supported: dry-run validation only",
  763        "requirement": "Dexterous hand installed and hand type verified (Section 23)",
  764        "hazard": null,
  765        "param": null,
  766        "modes": [
  767          "dry_run"
  768        ],
  769        "mode_detail": "Not an approved Booster action: dry run only.",
  770        "extensions": {
  771          "t2_support": "SUPPORTED",
  772          "sdk_call": "ControlDexterousHand(RIGHT, ...)",
  773          "section": "Section 23"
  774        }
  775      },
  776      {
  777        "id": "hand_close_right",
  778        "label": "Close Right Hand",
  779        "category": "dexterous_hand",
  780        "group": "Dexterous Hand",
  781        "description": "Close the right hand (all axes)",
  782        "availability": "DRY_RUN",
  783        "availability_detail": "T2-supported: dry-run validation only",
  784        "requirement": "Dexterous hand installed and hand type verified (Section 23)",
  785        "hazard": null,
  786        "param": null,
  787        "modes": [
  788          "dry_run"
  789        ],
  790        "mode_detail": "Not an approved Booster action: dry run only.",
  791        "extensions": {
  792          "t2_support": "SUPPORTED",
  793          "sdk_call": "ControlDexterousHand(RIGHT, ...)",
  794          "section": "Section 23"
  795        }
  796      },
  797      {
  798        "id": "hand_grasp_left",
  799        "label": "Custom Grasp Left Hand",
  800        "category": "dexterous_hand",
  801        "group": "Dexterous Hand",
  802        "description": "Close all axes of the left hand to a set closure (0 open, 1 closed)",
  803        "availability": "DRY_RUN",
  804        "availability_detail": "T2-supported: dry-run validation only",
  805        "requirement": "Dexterous hand installed and hand type verified (Section 23)",
  806        "hazard": null,
  807        "param": "closure",
  808        "modes": [
  809          "dry_run"
  810        ],
  811        "mode_detail": "Not an approved Booster action: dry run only.",
  812        "extensions": {
  813          "t2_support": "SUPPORTED",
  814          "sdk_call": "ControlDexterousHand(LEFT, finger angles)",
  815          "section": "Section 23"
  816        }
  817      },
  818      {
  819        "id": "hand_grasp_right",
  820        "label": "Custom Grasp Right Hand",
  821        "category": "dexterous_hand",
  822        "group": "Dexterous Hand",
  823        "description": "Close all axes of the right hand to a set closure (0 open, 1 closed)",
  824        "availability": "DRY_RUN",
  825        "availability_detail": "T2-supported: dry-run validation only",
  826        "requirement": "Dexterous hand installed and hand type verified (Section 23)",
  827        "hazard": null,
  828        "param": "closure",
  829        "modes": [
  830          "dry_run"
  831        ],
  832        "mode_detail": "Not an approved Booster action: dry run only.",
  833        "extensions": {
  834          "t2_support": "SUPPORTED",
  835          "sdk_call": "ControlDexterousHand(RIGHT, finger angles)",
  836          "section": "Section 23"
  837        }
  838      },
  839      {
  840        "id": "traj_load",
  841        "label": "Load Trajectory",
  842        "category": "trajectory",
  843        "group": "Lifecycle",
  844        "description": "Load a custom trained trajectory",
  845        "availability": "NOT_CONFIGURED",
  846        "availability_detail": "Needs a trained trajectory artifact",
  847        "requirement": "Trained trajectory artifact (model + parameters) required",
  848        "hazard": null,
  849        "param": null,
  850        "modes": [
  851          "dry_run"
  852        ],
  853        "mode_detail": null,
  854        "extensions": {
  855          "t2_support": "REQUIRES_ARTIFACT",
  856          "sdk_call": "LoadCustomTrainedTraj",
  857          "section": "Section 27"
  858        }
  859      },
  860      {
  861        "id": "traj_activate",
  862        "label": "Activate Trajectory",
  863        "category": "trajectory",
  864        "group": "Lifecycle",
  865        "description": "Run the loaded trajectory",
  866        "availability": "NOT_CONFIGURED",
  867        "availability_detail": "Needs a trained trajectory artifact",
  868        "requirement": "Trained trajectory artifact (model + parameters) required",
  869        "hazard": null,
  870        "param": null,
  871        "modes": [
  872          "dry_run"
  873        ],
  874        "mode_detail": null,
  875        "extensions": {
  876          "t2_support": "REQUIRES_ARTIFACT",
  877          "sdk_call": "ActivateCustomTrainedTraj",
  878          "section": "Section 27"
  879        }
  880      },
  881      {
  882        "id": "traj_unload",
  883        "label": "Unload Trajectory",
  884        "category": "trajectory",
  885        "group": "Lifecycle",
  886        "description": "Unload the trajectory",
  887        "availability": "NOT_CONFIGURED",
  888        "availability_detail": "Needs a trained trajectory artifact",
  889        "requirement": "Trained trajectory artifact (model + parameters) required",
  890        "hazard": null,
  891        "param": null,
  892        "modes": [
  893          "dry_run"
  894        ],
  895        "mode_detail": null,
  896        "extensions": {
  897          "t2_support": "REQUIRES_ARTIFACT",
  898          "sdk_call": "UnloadCustomTrainedTraj",
  899          "section": "Section 27"
  900        }
  901      },
  902      {
  903        "id": "traj_status",
  904        "label": "Trajectory Status",
  905        "category": "trajectory",
  906        "group": "Lifecycle",
  907        "description": "Query trained trajectory status (read-only)",
  908        "availability": "DRY_RUN",
  909        "availability_detail": "T2-supported: dry-run validation only",
  910        "requirement": null,
  911        "hazard": null,
  912        "param": null,
  913        "modes": [
  914          "dry_run"
  915        ],
  916        "mode_detail": "Not an approved Booster action: dry run only.",
  917        "extensions": {
  918          "t2_support": "SUPPORTED",
  919          "sdk_call": "GetTrainedTrajStatus",
  920          "section": "Section 27"
  921        }
  922      },
  923      {
  924        "id": "traj_record",
  925        "label": "Record Trajectory",
  926        "category": "trajectory",
  927        "group": "Record & Replay",
  928        "description": "Record a demonstration",
  929        "availability": "UNAVAILABLE",
  930        "availability_detail": "Not supported on T2 (SDK 1.7.3)",
  931        "requirement": null,
  932        "hazard": null,
  933        "param": null,
  934        "modes": [
  935          "dry_run"
  936        ],
  937        "mode_detail": null,
  938        "extensions": {
  939          "t2_support": "NOT_T2_SUPPORTED",
  940          "sdk_call": "RecordTrajectory",
  941          "section": "Section 24"
  942        }
  943      },
  944      {
  945        "id": "traj_replay",
  946        "label": "Replay Trajectory",
  947        "category": "trajectory",
  948        "group": "Record & Replay",
  949        "description": "Replay a recorded demonstration",
  950        "availability": "UNAVAILABLE",
  951        "availability_detail": "Not supported on T2 (SDK 1.7.3)",
  952        "requirement": null,
  953        "hazard": null,
  954        "param": null,
  955        "modes": [
  956          "dry_run"
  957        ],
  958        "mode_detail": null,
  959        "extensions": {
  960          "t2_support": "NOT_T2_SUPPORTED",
  961          "sdk_call": "ReplayTrajectory",
  962          "section": "Section 24"
  963        }
  964      }
  965    ],
  966    "execution": {
  967      "dry_run": true,
  968      "software_execution": true,
  969      "simulation": true,
  970      "real_adapter": true,
  971      "physical_execution": false,
  972      "cancel": false,
  973      "detail": "Requests go to the Booster action interface. Simulation runs the action lifecycle without the robot. Hardware adapter: no Booster RPC service is configured for this process; physical execution is disabled by policy. Physical execution is disabled by policy. No cancel: the Booster SDK has none."
  974    }
  975  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 2 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3 | "categories": [ | Configuration field | Sets categories to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 4 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 5 | "key": "posture", | Configuration field | Sets key to "posture",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 6 | "label": "Posture", | Configuration field | Sets label to "Posture",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 7 | "total": 7, | Configuration field | Sets total to 7,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 8 | "available": 6 | Configuration field | Sets available to 6. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 9 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | "key": "builtin", | Configuration field | Sets key to "builtin",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 12 | "label": "Built-in Actions", | Configuration field | Sets label to "Built-in Actions",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 13 | "total": 11, | Configuration field | Sets total to 11,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 14 | "available": 5 | Configuration field | Sets available to 5. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 15 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 16 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 17 | "key": "head", | Configuration field | Sets key to "head",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 18 | "label": "Head", | Configuration field | Sets label to "Head",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 19 | "total": 5, | Configuration field | Sets total to 5,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 20 | "available": 5 | Configuration field | Sets available to 5. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 21 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 22 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 23 | "key": "arms", | Configuration field | Sets key to "arms",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 24 | "label": "Arms", | Configuration field | Sets label to "Arms",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 25 | "total": 4, | Configuration field | Sets total to 4,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 26 | "available": 0 | Configuration field | Sets available to 0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 27 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 28 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 29 | "key": "gripper", | Configuration field | Sets key to "gripper",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 30 | "label": "Gripper", | Configuration field | Sets label to "Gripper",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 31 | "total": 4, | Configuration field | Sets total to 4,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 32 | "available": 4 | Configuration field | Sets available to 4. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 33 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 34 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 35 | "key": "dexterous_hand", | Configuration field | Sets key to "dexterous_hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 36 | "label": "Dexterous Hand", | Configuration field | Sets label to "Dexterous Hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 37 | "total": 6, | Configuration field | Sets total to 6,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 38 | "available": 6 | Configuration field | Sets available to 6. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 39 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 40 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 41 | "key": "trajectory", | Configuration field | Sets key to "trajectory",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 42 | "label": "Custom Trajectory", | Configuration field | Sets label to "Custom Trajectory",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 43 | "total": 6, | Configuration field | Sets total to 6,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 44 | "available": 1 | Configuration field | Sets available to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 45 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 46 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 47 | "actions": [ | Configuration field | Sets actions to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 48 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 49 | "id": "mode_prepare", | Configuration field | Sets id to "mode_prepare",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 50 | "label": "Prepare (Stand)", | Configuration field | Sets label to "Prepare (Stand)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 51 | "category": "posture", | Configuration field | Sets category to "posture",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 52 | "group": "Robot Modes", | Configuration field | Sets group to "Robot Modes",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 53 | "description": "Two-foot standing posture before walking", | Configuration field | Sets description to "Two-foot standing posture before walking",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 54 | "availability": "DRY_RUN", | Configuration field | Sets availability to "DRY_RUN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 55 | "availability_detail": "T2-supported: dry-run validation only", | Configuration field | Sets availability_detail to "T2-supported: dry-run validation only",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 56 | "requirement": null, | Configuration field | Sets requirement to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 57 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 58 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 59 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 60 | "dry_run", | Statement / continuation | Contributes "dry_run", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | "simulate" | Statement / continuation | Contributes "simulate" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 63 | "mode_detail": null, | Configuration field | Sets mode_detail to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 64 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 65 | "t2_support": "SUPPORTED", | Configuration field | Sets t2_support to "SUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 66 | "sdk_call": "ChangeMode(RobotMode::kPrepare)", | Configuration field | Sets sdk_call to "ChangeMode(RobotMode::kPrepare)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 67 | "section": "Section 12" | Configuration field | Sets section to "Section 12". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 68 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 69 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 70 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 71 | "id": "mode_walking", | Configuration field | Sets id to "mode_walking",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 72 | "label": "Walking Mode", | Configuration field | Sets label to "Walking Mode",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 73 | "category": "posture", | Configuration field | Sets category to "posture",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 74 | "group": "Robot Modes", | Configuration field | Sets group to "Robot Modes",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 75 | "description": "Enable locomotion and walking-mode actions", | Configuration field | Sets description to "Enable locomotion and walking-mode actions",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 76 | "availability": "DRY_RUN", | Configuration field | Sets availability to "DRY_RUN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 77 | "availability_detail": "T2-supported: dry-run validation only", | Configuration field | Sets availability_detail to "T2-supported: dry-run validation only",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 78 | "requirement": null, | Configuration field | Sets requirement to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 79 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 80 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 81 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 82 | "dry_run", | Statement / continuation | Contributes "dry_run", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 83 | "simulate" | Statement / continuation | Contributes "simulate" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 85 | "mode_detail": null, | Configuration field | Sets mode_detail to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 86 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 87 | "t2_support": "SUPPORTED", | Configuration field | Sets t2_support to "SUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 88 | "sdk_call": "ChangeMode(RobotMode::kWalking)", | Configuration field | Sets sdk_call to "ChangeMode(RobotMode::kWalking)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 89 | "section": "Sections 13-17" | Configuration field | Sets section to "Sections 13-17". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 90 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 91 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 92 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 93 | "id": "mode_damping", | Configuration field | Sets id to "mode_damping",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 94 | "label": "Damping", | Configuration field | Sets label to "Damping",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 95 | "category": "posture", | Configuration field | Sets category to "posture",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 96 | "group": "Robot Modes", | Configuration field | Sets group to "Robot Modes",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 97 | "description": "All motors enter damping mode", | Configuration field | Sets description to "All motors enter damping mode",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 98 | "availability": "DRY_RUN", | Configuration field | Sets availability to "DRY_RUN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 99 | "availability_detail": "T2-supported: dry-run validation only", | Configuration field | Sets availability_detail to "T2-supported: dry-run validation only",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 100 | "requirement": null, | Configuration field | Sets requirement to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 101 | "hazard": "Motors go limp: the robot may fall unless supported", | Configuration field | Sets hazard to "Motors go limp: the robot may fall unless supported",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 102 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 103 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 104 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 105 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 106 | "mode_detail": "Protected: may drop the robot. Dry run only until operator protection exists.", | Configuration field | Sets mode_detail to "Protected: may drop the robot. Dry run only until operator protection exists.",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 107 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 108 | "t2_support": "SUPPORTED", | Configuration field | Sets t2_support to "SUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 109 | "sdk_call": "ChangeMode(RobotMode::kDamping)", | Configuration field | Sets sdk_call to "ChangeMode(RobotMode::kDamping)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 110 | "section": "SDK" | Configuration field | Sets section to "SDK". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 111 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 112 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 113 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 114 | "id": "get_up", | Configuration field | Sets id to "get_up",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 115 | "label": "Get Up", | Configuration field | Sets label to "Get Up",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 116 | "category": "posture", | Configuration field | Sets category to "posture",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 117 | "group": "Transitions", | Configuration field | Sets group to "Transitions",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 118 | "description": "Recover to standing from lying (V1)", | Configuration field | Sets description to "Recover to standing from lying (V1)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 119 | "availability": "DRY_RUN", | Configuration field | Sets availability to "DRY_RUN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 120 | "availability_detail": "T2-supported: dry-run validation only", | Configuration field | Sets availability_detail to "T2-supported: dry-run validation only",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 121 | "requirement": null, | Configuration field | Sets requirement to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 122 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 123 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 124 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 125 | "dry_run", | Statement / continuation | Contributes "dry_run", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 126 | "simulate" | Statement / continuation | Contributes "simulate" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 127 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 128 | "mode_detail": null, | Configuration field | Sets mode_detail to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 129 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 130 | "t2_support": "SUPPORTED", | Configuration field | Sets t2_support to "SUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 131 | "sdk_call": "GetUp()", | Configuration field | Sets sdk_call to "GetUp()",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 132 | "section": "Section 12" | Configuration field | Sets section to "Section 12". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 133 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 134 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 135 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 136 | "id": "get_up_walking", | Configuration field | Sets id to "get_up_walking",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 137 | "label": "Get Up \\u2192 Walking", | Configuration field | Sets label to "Get Up \\u2192 Walking",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 138 | "category": "posture", | Configuration field | Sets category to "posture",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 139 | "group": "Transitions", | Configuration field | Sets group to "Transitions",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 140 | "description": "Get up and enter walking mode (V1)", | Configuration field | Sets description to "Get up and enter walking mode (V1)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 141 | "availability": "DRY_RUN", | Configuration field | Sets availability to "DRY_RUN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 142 | "availability_detail": "T2-supported: dry-run validation only", | Configuration field | Sets availability_detail to "T2-supported: dry-run validation only",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 143 | "requirement": null, | Configuration field | Sets requirement to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 144 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 145 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 146 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 147 | "dry_run", | Statement / continuation | Contributes "dry_run", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 148 | "simulate" | Statement / continuation | Contributes "simulate" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 149 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 150 | "mode_detail": null, | Configuration field | Sets mode_detail to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 151 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 152 | "t2_support": "SUPPORTED", | Configuration field | Sets t2_support to "SUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 153 | "sdk_call": "GetUpWithMode(RobotMode::kWalking)", | Configuration field | Sets sdk_call to "GetUpWithMode(RobotMode::kWalking)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 154 | "section": "Section 24" | Configuration field | Sets section to "Section 24". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 155 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 156 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 157 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 158 | "id": "lie_down", | Configuration field | Sets id to "lie_down",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 159 | "label": "Lie Down", | Configuration field | Sets label to "Lie Down",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 160 | "category": "posture", | Configuration field | Sets category to "posture",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 161 | "group": "Transitions", | Configuration field | Sets group to "Transitions",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 162 | "description": "Lower the robot to a lying posture", | Configuration field | Sets description to "Lower the robot to a lying posture",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 163 | "availability": "DRY_RUN", | Configuration field | Sets availability to "DRY_RUN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 164 | "availability_detail": "T2-supported: dry-run validation only", | Configuration field | Sets availability_detail to "T2-supported: dry-run validation only",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 165 | "requirement": null, | Configuration field | Sets requirement to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 166 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 167 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 168 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 169 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 170 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 171 | "mode_detail": "Protected: may drop the robot. Dry run only until operator protection exists.", | Configuration field | Sets mode_detail to "Protected: may drop the robot. Dry run only until operator protection exists.",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 172 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 173 | "t2_support": "SUPPORTED", | Configuration field | Sets t2_support to "SUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 174 | "sdk_call": "LieDown()", | Configuration field | Sets sdk_call to "LieDown()",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 175 | "section": "Section 24" | Configuration field | Sets section to "Section 24". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 176 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 177 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 178 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 179 | "id": "get_up_soccer", | Configuration field | Sets id to "get_up_soccer",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 180 | "label": "Get Up \\u2192 Soccer", | Configuration field | Sets label to "Get Up \\u2192 Soccer",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 181 | "category": "posture", | Configuration field | Sets category to "posture",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 182 | "group": "Transitions", | Configuration field | Sets group to "Transitions",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 183 | "description": "Get up into soccer mode", | Configuration field | Sets description to "Get up into soccer mode",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 184 | "availability": "UNAVAILABLE", | Configuration field | Sets availability to "UNAVAILABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 185 | "availability_detail": "Not supported on T2 (SDK 1.7.3)", | Configuration field | Sets availability_detail to "Not supported on T2 (SDK 1.7.3)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 186 | "requirement": null, | Configuration field | Sets requirement to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 187 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 188 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 189 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 190 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 191 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 192 | "mode_detail": null, | Configuration field | Sets mode_detail to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 193 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 194 | "t2_support": "NOT_T2_SUPPORTED", | Configuration field | Sets t2_support to "NOT_T2_SUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 195 | "sdk_call": "GetUpWithMode(RobotMode::kSoccer)", | Configuration field | Sets sdk_call to "GetUpWithMode(RobotMode::kSoccer)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 196 | "section": "Section 24" | Configuration field | Sets section to "Section 24". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 197 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 198 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 199 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 200 | "id": "wave_hand", | Configuration field | Sets id to "wave_hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 201 | "label": "Wave Hand", | Configuration field | Sets label to "Wave Hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 202 | "category": "builtin", | Configuration field | Sets category to "builtin",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 203 | "group": "Gestures", | Configuration field | Sets group to "Gestures",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 204 | "description": "Built-in hand-waving gesture", | Configuration field | Sets description to "Built-in hand-waving gesture",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 205 | "availability": "DRY_RUN", | Configuration field | Sets availability to "DRY_RUN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 206 | "availability_detail": "T2-supported: dry-run validation only", | Configuration field | Sets availability_detail to "T2-supported: dry-run validation only",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 207 | "requirement": null, | Configuration field | Sets requirement to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 208 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 209 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 210 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 211 | "dry_run", | Statement / continuation | Contributes "dry_run", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 212 | "simulate" | Statement / continuation | Contributes "simulate" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 213 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 214 | "mode_detail": null, | Configuration field | Sets mode_detail to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 215 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 216 | "t2_support": "SUPPORTED", | Configuration field | Sets t2_support to "SUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 217 | "sdk_call": "WaveHand()", | Configuration field | Sets sdk_call to "WaveHand()",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 218 | "section": "Section 20" | Configuration field | Sets section to "Section 20". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 219 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 220 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 221 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 222 | "id": "handshake", | Configuration field | Sets id to "handshake",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 223 | "label": "Handshake", | Configuration field | Sets label to "Handshake",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 224 | "category": "builtin", | Configuration field | Sets category to "builtin",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 225 | "group": "Gestures", | Configuration field | Sets group to "Gestures",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 226 | "description": "Built-in handshake gesture", | Configuration field | Sets description to "Built-in handshake gesture",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 227 | "availability": "DRY_RUN", | Configuration field | Sets availability to "DRY_RUN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 228 | "availability_detail": "T2-supported: dry-run validation only", | Configuration field | Sets availability_detail to "T2-supported: dry-run validation only",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 229 | "requirement": null, | Configuration field | Sets requirement to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 230 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 231 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 232 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 233 | "dry_run", | Statement / continuation | Contributes "dry_run", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 234 | "simulate" | Statement / continuation | Contributes "simulate" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 235 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 236 | "mode_detail": null, | Configuration field | Sets mode_detail to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 237 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 238 | "t2_support": "SUPPORTED", | Configuration field | Sets t2_support to "SUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 239 | "sdk_call": "Handshake()", | Configuration field | Sets sdk_call to "Handshake()",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 240 | "section": "Section 20" | Configuration field | Sets section to "Section 20". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 241 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 242 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 243 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 244 | "id": "hand_on_chest", | Configuration field | Sets id to "hand_on_chest",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 245 | "label": "Hand on Chest Greeting", | Configuration field | Sets label to "Hand on Chest Greeting",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 246 | "category": "builtin", | Configuration field | Sets category to "builtin",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 247 | "group": "Gestures", | Configuration field | Sets group to "Gestures",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 248 | "description": "Built-in greeting gesture", | Configuration field | Sets description to "Built-in greeting gesture",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 249 | "availability": "DRY_RUN", | Configuration field | Sets availability to "DRY_RUN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 250 | "availability_detail": "T2-supported: dry-run validation only", | Configuration field | Sets availability_detail to "T2-supported: dry-run validation only",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 251 | "requirement": null, | Configuration field | Sets requirement to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 252 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 253 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 254 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 255 | "dry_run", | Statement / continuation | Contributes "dry_run", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 256 | "simulate" | Statement / continuation | Contributes "simulate" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 257 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 258 | "mode_detail": null, | Configuration field | Sets mode_detail to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 259 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 260 | "t2_support": "SUPPORTED", | Configuration field | Sets t2_support to "SUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 261 | "sdk_call": "HandOnChestGreeting()", | Configuration field | Sets sdk_call to "HandOnChestGreeting()",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 262 | "section": "Section 20" | Configuration field | Sets section to "Section 20". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 263 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 264 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 265 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 266 | "id": "dance_bow_and_arrow", | Configuration field | Sets id to "dance_bow_and_arrow",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 267 | "label": "Bow and Arrow", | Configuration field | Sets label to "Bow and Arrow",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 268 | "category": "builtin", | Configuration field | Sets category to "builtin",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 269 | "group": "Whole-Body Dances", | Configuration field | Sets group to "Whole-Body Dances",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 270 | "description": "Whole-body dance", | Configuration field | Sets description to "Whole-body dance",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 271 | "availability": "DRY_RUN", | Configuration field | Sets availability to "DRY_RUN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 272 | "availability_detail": "T2-supported: dry-run validation only", | Configuration field | Sets availability_detail to "T2-supported: dry-run validation only",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 273 | "requirement": null, | Configuration field | Sets requirement to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 274 | "hazard": "Whole-body motion: clear space around the robot", | Configuration field | Sets hazard to "Whole-body motion: clear space around the robot",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 275 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 276 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 277 | "dry_run", | Statement / continuation | Contributes "dry_run", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 278 | "simulate" | Statement / continuation | Contributes "simulate" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 279 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 280 | "mode_detail": null, | Configuration field | Sets mode_detail to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 281 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 282 | "t2_support": "SUPPORTED", | Configuration field | Sets t2_support to "SUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 283 | "sdk_call": "WholeBodyDance(WholeBodyDanceId::kBowAndArrow)", | Configuration field | Sets sdk_call to "WholeBodyDance(WholeBodyDanceId::kBowAndArrow)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 284 | "section": "Section 20" | Configuration field | Sets section to "Section 20". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 285 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 286 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 287 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 288 | "id": "dance_charleston", | Configuration field | Sets id to "dance_charleston",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 289 | "label": "Charleston", | Configuration field | Sets label to "Charleston",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 290 | "category": "builtin", | Configuration field | Sets category to "builtin",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 291 | "group": "Whole-Body Dances", | Configuration field | Sets group to "Whole-Body Dances",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 292 | "description": "Whole-body dance", | Configuration field | Sets description to "Whole-body dance",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 293 | "availability": "DRY_RUN", | Configuration field | Sets availability to "DRY_RUN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 294 | "availability_detail": "T2-supported: dry-run validation only", | Configuration field | Sets availability_detail to "T2-supported: dry-run validation only",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 295 | "requirement": null, | Configuration field | Sets requirement to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 296 | "hazard": "Whole-body motion: clear space around the robot", | Configuration field | Sets hazard to "Whole-body motion: clear space around the robot",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 297 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 298 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 299 | "dry_run", | Statement / continuation | Contributes "dry_run", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 300 | "simulate" | Statement / continuation | Contributes "simulate" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 301 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 302 | "mode_detail": null, | Configuration field | Sets mode_detail to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 303 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 304 | "t2_support": "SUPPORTED", | Configuration field | Sets t2_support to "SUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 305 | "sdk_call": "WholeBodyDance(WholeBodyDanceId::kCharlestonDance)", | Configuration field | Sets sdk_call to "WholeBodyDance(WholeBodyDanceId::kCharlestonDance)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 306 | "section": "Section 20" | Configuration field | Sets section to "Section 20". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 307 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 308 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 309 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 310 | "id": "dance", | Configuration field | Sets id to "dance",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 311 | "label": "Dance (gesture set)", | Configuration field | Sets label to "Dance (gesture set)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 312 | "category": "builtin", | Configuration field | Sets category to "builtin",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 313 | "group": "Whole-Body Dances", | Configuration field | Sets group to "Whole-Body Dances",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 314 | "description": "SDK Dance() family", | Configuration field | Sets description to "SDK Dance() family",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 315 | "availability": "UNAVAILABLE", | Configuration field | Sets availability to "UNAVAILABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 316 | "availability_detail": "Not supported on T2 (SDK 1.7.3)", | Configuration field | Sets availability_detail to "Not supported on T2 (SDK 1.7.3)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 317 | "requirement": null, | Configuration field | Sets requirement to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 318 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 319 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 320 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 321 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 322 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 323 | "mode_detail": null, | Configuration field | Sets mode_detail to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 324 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 325 | "t2_support": "NOT_T2_SUPPORTED", | Configuration field | Sets t2_support to "NOT_T2_SUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 326 | "sdk_call": "Dance(...)", | Configuration field | Sets sdk_call to "Dance(...)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 327 | "section": "Section 24" | Configuration field | Sets section to "Section 24". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 328 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 329 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 330 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 331 | "id": "lion_dance", | Configuration field | Sets id to "lion_dance",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 332 | "label": "Lion Dance", | Configuration field | Sets label to "Lion Dance",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 333 | "category": "builtin", | Configuration field | Sets category to "builtin",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 334 | "group": "Whole-Body Dances", | Configuration field | Sets group to "Whole-Body Dances",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 335 | "description": "Lion dance prepare / start / move", | Configuration field | Sets description to "Lion dance prepare / start / move",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 336 | "availability": "UNAVAILABLE", | Configuration field | Sets availability to "UNAVAILABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 337 | "availability_detail": "Not supported on T2 (SDK 1.7.3)", | Configuration field | Sets availability_detail to "Not supported on T2 (SDK 1.7.3)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 338 | "requirement": null, | Configuration field | Sets requirement to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 339 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 340 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 341 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 342 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 343 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 344 | "mode_detail": null, | Configuration field | Sets mode_detail to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 345 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 346 | "t2_support": "NOT_T2_SUPPORTED", | Configuration field | Sets t2_support to "NOT_T2_SUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 347 | "sdk_call": "LionDancePrepare/Start/Move()", | Configuration field | Sets sdk_call to "LionDancePrepare/Start/Move()",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 348 | "section": "Section 24" | Configuration field | Sets section to "Section 24". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 349 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 350 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 351 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 352 | "id": "shoot", | Configuration field | Sets id to "shoot",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 353 | "label": "Shoot", | Configuration field | Sets label to "Shoot",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 354 | "category": "builtin", | Configuration field | Sets category to "builtin",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 355 | "group": "Soccer & Gait", | Configuration field | Sets group to "Soccer & Gait",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 356 | "description": "Powerful soccer shot", | Configuration field | Sets description to "Powerful soccer shot",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 357 | "availability": "TEST_LATER", | Configuration field | Sets availability to "TEST_LATER",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 358 | "availability_detail": "Depends on robot configuration: test later", | Configuration field | Sets availability_detail to "Depends on robot configuration: test later",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 359 | "requirement": null, | Configuration field | Sets requirement to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 360 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 361 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 362 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 363 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 364 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 365 | "mode_detail": null, | Configuration field | Sets mode_detail to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 366 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 367 | "t2_support": "CONFIGURATION_DEPENDENT", | Configuration field | Sets t2_support to "CONFIGURATION_DEPENDENT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 368 | "sdk_call": "Shoot()", | Configuration field | Sets sdk_call to "Shoot()",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 369 | "section": "Section 24" | Configuration field | Sets section to "Section 24". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 370 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 371 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 372 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 373 | "id": "visual_kick", | Configuration field | Sets id to "visual_kick",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 374 | "label": "Visual Kick", | Configuration field | Sets label to "Visual Kick",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 375 | "category": "builtin", | Configuration field | Sets category to "builtin",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 376 | "group": "Soccer & Gait", | Configuration field | Sets group to "Soccer & Gait",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 377 | "description": "Vision-guided kick", | Configuration field | Sets description to "Vision-guided kick",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 378 | "availability": "TEST_LATER", | Configuration field | Sets availability to "TEST_LATER",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 379 | "availability_detail": "Depends on robot configuration: test later", | Configuration field | Sets availability_detail to "Depends on robot configuration: test later",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 380 | "requirement": null, | Configuration field | Sets requirement to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 381 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 382 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 383 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 384 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 385 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 386 | "mode_detail": null, | Configuration field | Sets mode_detail to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 387 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 388 | "t2_support": "CONFIGURATION_DEPENDENT", | Configuration field | Sets t2_support to "CONFIGURATION_DEPENDENT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 389 | "sdk_call": "VisualKick()", | Configuration field | Sets sdk_call to "VisualKick()",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 390 | "section": "Section 24" | Configuration field | Sets section to "Section 24". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 391 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 392 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 393 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 394 | "id": "wbc_gait_enter", | Configuration field | Sets id to "wbc_gait_enter",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 395 | "label": "Enter WBC Gait", | Configuration field | Sets label to "Enter WBC Gait",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 396 | "category": "builtin", | Configuration field | Sets category to "builtin",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 397 | "group": "Soccer & Gait", | Configuration field | Sets group to "Soccer & Gait",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 398 | "description": "Whole-body-control gait", | Configuration field | Sets description to "Whole-body-control gait",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 399 | "availability": "TEST_LATER", | Configuration field | Sets availability to "TEST_LATER",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 400 | "availability_detail": "Depends on robot configuration: test later", | Configuration field | Sets availability_detail to "Depends on robot configuration: test later",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 401 | "requirement": null, | Configuration field | Sets requirement to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 402 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 403 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 404 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 405 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 406 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 407 | "mode_detail": null, | Configuration field | Sets mode_detail to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 408 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 409 | "t2_support": "CONFIGURATION_DEPENDENT", | Configuration field | Sets t2_support to "CONFIGURATION_DEPENDENT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 410 | "sdk_call": "EnterWBCGait()", | Configuration field | Sets sdk_call to "EnterWBCGait()",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 411 | "section": "Section 24" | Configuration field | Sets section to "Section 24". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 412 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 413 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 414 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 415 | "id": "wbc_gait_exit", | Configuration field | Sets id to "wbc_gait_exit",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 416 | "label": "Exit WBC Gait", | Configuration field | Sets label to "Exit WBC Gait",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 417 | "category": "builtin", | Configuration field | Sets category to "builtin",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 418 | "group": "Soccer & Gait", | Configuration field | Sets group to "Soccer & Gait",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 419 | "description": "Leave whole-body-control gait", | Configuration field | Sets description to "Leave whole-body-control gait",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 420 | "availability": "TEST_LATER", | Configuration field | Sets availability to "TEST_LATER",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 421 | "availability_detail": "Depends on robot configuration: test later", | Configuration field | Sets availability_detail to "Depends on robot configuration: test later",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 422 | "requirement": null, | Configuration field | Sets requirement to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 423 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 424 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 425 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 426 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 427 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 428 | "mode_detail": null, | Configuration field | Sets mode_detail to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 429 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 430 | "t2_support": "CONFIGURATION_DEPENDENT", | Configuration field | Sets t2_support to "CONFIGURATION_DEPENDENT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 431 | "sdk_call": "ExitWBCGait()", | Configuration field | Sets sdk_call to "ExitWBCGait()",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 432 | "section": "Section 24" | Configuration field | Sets section to "Section 24". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 433 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 434 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 435 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 436 | "id": "head_center", | Configuration field | Sets id to "head_center",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 437 | "label": "Center", | Configuration field | Sets label to "Center",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 438 | "category": "head", | Configuration field | Sets category to "head",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 439 | "group": "Head Presets", | Configuration field | Sets group to "Head Presets",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 440 | "description": "pitch 0.00, yaw 0.00 rad", | Configuration field | Sets description to "pitch 0.00, yaw 0.00 rad",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 441 | "availability": "DRY_RUN", | Configuration field | Sets availability to "DRY_RUN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 442 | "availability_detail": "T2-supported: dry-run validation only", | Configuration field | Sets availability_detail to "T2-supported: dry-run validation only",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 443 | "requirement": null, | Configuration field | Sets requirement to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 444 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 445 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 446 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 447 | "dry_run", | Statement / continuation | Contributes "dry_run", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 448 | "simulate" | Statement / continuation | Contributes "simulate" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 449 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 450 | "mode_detail": null, | Configuration field | Sets mode_detail to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 451 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 452 | "t2_support": "SUPPORTED", | Configuration field | Sets t2_support to "SUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 453 | "sdk_call": "RotateHead(0.0, 0.0)", | Configuration field | Sets sdk_call to "RotateHead(0.0, 0.0)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 454 | "section": "Section 18" | Configuration field | Sets section to "Section 18". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 455 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 456 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 457 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 458 | "id": "head_yaw_pos", | Configuration field | Sets id to "head_yaw_pos",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 459 | "label": "Yaw +0.30", | Configuration field | Sets label to "Yaw +0.30",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 460 | "category": "head", | Configuration field | Sets category to "head",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 461 | "group": "Head Presets", | Configuration field | Sets group to "Head Presets",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 462 | "description": "yaw +0.30 rad (limit)", | Configuration field | Sets description to "yaw +0.30 rad (limit)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 463 | "availability": "DRY_RUN", | Configuration field | Sets availability to "DRY_RUN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 464 | "availability_detail": "T2-supported: dry-run validation only", | Configuration field | Sets availability_detail to "T2-supported: dry-run validation only",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 465 | "requirement": null, | Configuration field | Sets requirement to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 466 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 467 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 468 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 469 | "dry_run", | Statement / continuation | Contributes "dry_run", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 470 | "simulate" | Statement / continuation | Contributes "simulate" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 471 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 472 | "mode_detail": null, | Configuration field | Sets mode_detail to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 473 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 474 | "t2_support": "SUPPORTED", | Configuration field | Sets t2_support to "SUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 475 | "sdk_call": "RotateHead(0.0, +0.30)", | Configuration field | Sets sdk_call to "RotateHead(0.0, +0.30)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 476 | "section": "Section 18" | Configuration field | Sets section to "Section 18". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 477 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 478 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 479 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 480 | "id": "head_yaw_neg", | Configuration field | Sets id to "head_yaw_neg",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 481 | "label": "Yaw \\u22120.30", | Configuration field | Sets label to "Yaw \\u22120.30",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 482 | "category": "head", | Configuration field | Sets category to "head",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 483 | "group": "Head Presets", | Configuration field | Sets group to "Head Presets",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 484 | "description": "yaw \\u22120.30 rad (limit)", | Configuration field | Sets description to "yaw \\u22120.30 rad (limit)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 485 | "availability": "DRY_RUN", | Configuration field | Sets availability to "DRY_RUN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 486 | "availability_detail": "T2-supported: dry-run validation only", | Configuration field | Sets availability_detail to "T2-supported: dry-run validation only",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 487 | "requirement": null, | Configuration field | Sets requirement to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 488 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 489 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 490 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 491 | "dry_run", | Statement / continuation | Contributes "dry_run", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 492 | "simulate" | Statement / continuation | Contributes "simulate" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 493 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 494 | "mode_detail": null, | Configuration field | Sets mode_detail to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 495 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 496 | "t2_support": "SUPPORTED", | Configuration field | Sets t2_support to "SUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 497 | "sdk_call": "RotateHead(0.0, -0.30)", | Configuration field | Sets sdk_call to "RotateHead(0.0, -0.30)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 498 | "section": "Section 18" | Configuration field | Sets section to "Section 18". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 499 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 500 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 501 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 502 | "id": "head_pitch_pos", | Configuration field | Sets id to "head_pitch_pos",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 503 | "label": "Pitch +0.30", | Configuration field | Sets label to "Pitch +0.30",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 504 | "category": "head", | Configuration field | Sets category to "head",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 505 | "group": "Head Presets", | Configuration field | Sets group to "Head Presets",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 506 | "description": "pitch +0.30 rad (limit)", | Configuration field | Sets description to "pitch +0.30 rad (limit)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 507 | "availability": "DRY_RUN", | Configuration field | Sets availability to "DRY_RUN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 508 | "availability_detail": "T2-supported: dry-run validation only", | Configuration field | Sets availability_detail to "T2-supported: dry-run validation only",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 509 | "requirement": null, | Configuration field | Sets requirement to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 510 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 511 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 512 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 513 | "dry_run", | Statement / continuation | Contributes "dry_run", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 514 | "simulate" | Statement / continuation | Contributes "simulate" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 515 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 516 | "mode_detail": null, | Configuration field | Sets mode_detail to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 517 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 518 | "t2_support": "SUPPORTED", | Configuration field | Sets t2_support to "SUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 519 | "sdk_call": "RotateHead(+0.30, 0.0)", | Configuration field | Sets sdk_call to "RotateHead(+0.30, 0.0)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 520 | "section": "Section 18" | Configuration field | Sets section to "Section 18". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 521 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 522 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 523 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 524 | "id": "head_pitch_neg", | Configuration field | Sets id to "head_pitch_neg",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 525 | "label": "Pitch \\u22120.30", | Configuration field | Sets label to "Pitch \\u22120.30",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 526 | "category": "head", | Configuration field | Sets category to "head",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 527 | "group": "Head Presets", | Configuration field | Sets group to "Head Presets",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 528 | "description": "pitch \\u22120.30 rad (limit)", | Configuration field | Sets description to "pitch \\u22120.30 rad (limit)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 529 | "availability": "DRY_RUN", | Configuration field | Sets availability to "DRY_RUN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 530 | "availability_detail": "T2-supported: dry-run validation only", | Configuration field | Sets availability_detail to "T2-supported: dry-run validation only",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 531 | "requirement": null, | Configuration field | Sets requirement to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 532 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 533 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 534 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 535 | "dry_run", | Statement / continuation | Contributes "dry_run", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 536 | "simulate" | Statement / continuation | Contributes "simulate" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 537 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 538 | "mode_detail": null, | Configuration field | Sets mode_detail to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 539 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 540 | "t2_support": "SUPPORTED", | Configuration field | Sets t2_support to "SUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 541 | "sdk_call": "RotateHead(-0.30, 0.0)", | Configuration field | Sets sdk_call to "RotateHead(-0.30, 0.0)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 542 | "section": "Section 18" | Configuration field | Sets section to "Section 18". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 543 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 544 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 545 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 546 | "id": "hand_ee_move", | Configuration field | Sets id to "hand_ee_move",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 547 | "label": "Hand End-Effector Move", | Configuration field | Sets label to "Hand End-Effector Move",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 548 | "category": "arms", | Configuration field | Sets category to "arms",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 549 | "group": "Cartesian Control", | Configuration field | Sets group to "Cartesian Control",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 550 | "description": "Cartesian single-hand motion", | Configuration field | Sets description to "Cartesian single-hand motion",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 551 | "availability": "UNAVAILABLE", | Configuration field | Sets availability to "UNAVAILABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 552 | "availability_detail": "Not supported on T2 (SDK 1.7.3)", | Configuration field | Sets availability_detail to "Not supported on T2 (SDK 1.7.3)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 553 | "requirement": null, | Configuration field | Sets requirement to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 554 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 555 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 556 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 557 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 558 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 559 | "mode_detail": null, | Configuration field | Sets mode_detail to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 560 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 561 | "t2_support": "NOT_T2_SUPPORTED", | Configuration field | Sets t2_support to "NOT_T2_SUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 562 | "sdk_call": "MoveHandEndEffector / V2", | Configuration field | Sets sdk_call to "MoveHandEndEffector / V2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 563 | "section": "Section 21" | Configuration field | Sets section to "Section 21". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 564 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 565 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 566 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 567 | "id": "dual_hand_ee_move", | Configuration field | Sets id to "dual_hand_ee_move",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 568 | "label": "Dual-Hand End-Effector Move", | Configuration field | Sets label to "Dual-Hand End-Effector Move",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 569 | "category": "arms", | Configuration field | Sets category to "arms",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 570 | "group": "Cartesian Control", | Configuration field | Sets group to "Cartesian Control",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 571 | "description": "Cartesian dual-hand motion", | Configuration field | Sets description to "Cartesian dual-hand motion",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 572 | "availability": "UNAVAILABLE", | Configuration field | Sets availability to "UNAVAILABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 573 | "availability_detail": "Not supported on T2 (SDK 1.7.3)", | Configuration field | Sets availability_detail to "Not supported on T2 (SDK 1.7.3)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 574 | "requirement": null, | Configuration field | Sets requirement to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 575 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 576 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 577 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 578 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 579 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 580 | "mode_detail": null, | Configuration field | Sets mode_detail to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 581 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 582 | "t2_support": "NOT_T2_SUPPORTED", | Configuration field | Sets t2_support to "NOT_T2_SUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 583 | "sdk_call": "MoveDualHandEndEffector", | Configuration field | Sets sdk_call to "MoveDualHandEndEffector",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 584 | "section": "Section 21" | Configuration field | Sets section to "Section 21". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 585 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 586 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 587 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 588 | "id": "hand_ee_stop", | Configuration field | Sets id to "hand_ee_stop",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 589 | "label": "Stop Hand End-Effector", | Configuration field | Sets label to "Stop Hand End-Effector",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 590 | "category": "arms", | Configuration field | Sets category to "arms",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 591 | "group": "Cartesian Control", | Configuration field | Sets group to "Cartesian Control",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 592 | "description": "Stop the K1/T1 Cartesian planner", | Configuration field | Sets description to "Stop the K1/T1 Cartesian planner",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 593 | "availability": "UNAVAILABLE", | Configuration field | Sets availability to "UNAVAILABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 594 | "availability_detail": "Not supported on T2 (SDK 1.7.3)", | Configuration field | Sets availability_detail to "Not supported on T2 (SDK 1.7.3)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 595 | "requirement": null, | Configuration field | Sets requirement to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 596 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 597 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 598 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 599 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 600 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 601 | "mode_detail": null, | Configuration field | Sets mode_detail to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 602 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 603 | "t2_support": "NOT_T2_SUPPORTED", | Configuration field | Sets t2_support to "NOT_T2_SUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 604 | "sdk_call": "StopHandEndEffector", | Configuration field | Sets sdk_call to "StopHandEndEffector",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 605 | "section": "Section 21" | Configuration field | Sets section to "Section 21". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 606 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 607 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 608 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 609 | "id": "upper_body_custom", | Configuration field | Sets id to "upper_body_custom",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 610 | "label": "Upper-Body Custom Control", | Configuration field | Sets label to "Upper-Body Custom Control",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 611 | "category": "arms", | Configuration field | Sets category to "arms",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 612 | "group": "Custom Control", | Configuration field | Sets group to "Custom Control",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 613 | "description": "Direct upper-body control", | Configuration field | Sets description to "Direct upper-body control",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 614 | "availability": "UNAVAILABLE", | Configuration field | Sets availability to "UNAVAILABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 615 | "availability_detail": "Excluded by project policy", | Configuration field | Sets availability_detail to "Excluded by project policy",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 616 | "requirement": null, | Configuration field | Sets requirement to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 617 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 618 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 619 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 620 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 621 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 622 | "mode_detail": null, | Configuration field | Sets mode_detail to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 623 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 624 | "t2_support": "EXCLUDED_BY_POLICY", | Configuration field | Sets t2_support to "EXCLUDED_BY_POLICY",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 625 | "sdk_call": "UpperBodyCustomControl", | Configuration field | Sets sdk_call to "UpperBodyCustomControl",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 626 | "section": "Section 24" | Configuration field | Sets section to "Section 24". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 627 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 628 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 629 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 630 | "id": "gripper_open_left", | Configuration field | Sets id to "gripper_open_left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 631 | "label": "Open Left", | Configuration field | Sets label to "Open Left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 632 | "category": "gripper", | Configuration field | Sets category to "gripper",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 633 | "group": "Gripper", | Configuration field | Sets group to "Gripper",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 634 | "description": "Open the left gripper (position mode)", | Configuration field | Sets description to "Open the left gripper (position mode)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 635 | "availability": "DRY_RUN", | Configuration field | Sets availability to "DRY_RUN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 636 | "availability_detail": "T2-supported: dry-run validation only", | Configuration field | Sets availability_detail to "T2-supported: dry-run validation only",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 637 | "requirement": "Gripper end effector installed (JZ / YS gripper variant)", | Configuration field | Sets requirement to "Gripper end effector installed (JZ / YS gripper variant)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 638 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 639 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 640 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 641 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 642 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 643 | "mode_detail": "Not an approved Booster action: dry run only.", | Configuration field | Sets mode_detail to "Not an approved Booster action: dry run only.",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 644 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 645 | "t2_support": "SUPPORTED", | Configuration field | Sets t2_support to "SUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 646 | "sdk_call": "ControlGripper(LEFT, POSITION)", | Configuration field | Sets sdk_call to "ControlGripper(LEFT, POSITION)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 647 | "section": "Section 22" | Configuration field | Sets section to "Section 22". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 648 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 649 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 650 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 651 | "id": "gripper_close_left", | Configuration field | Sets id to "gripper_close_left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 652 | "label": "Close Left", | Configuration field | Sets label to "Close Left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 653 | "category": "gripper", | Configuration field | Sets category to "gripper",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 654 | "group": "Gripper", | Configuration field | Sets group to "Gripper",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 655 | "description": "Close the left gripper (position mode)", | Configuration field | Sets description to "Close the left gripper (position mode)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 656 | "availability": "DRY_RUN", | Configuration field | Sets availability to "DRY_RUN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 657 | "availability_detail": "T2-supported: dry-run validation only", | Configuration field | Sets availability_detail to "T2-supported: dry-run validation only",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 658 | "requirement": "Gripper end effector installed (JZ / YS gripper variant)", | Configuration field | Sets requirement to "Gripper end effector installed (JZ / YS gripper variant)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 659 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 660 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 661 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 662 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 663 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 664 | "mode_detail": "Not an approved Booster action: dry run only.", | Configuration field | Sets mode_detail to "Not an approved Booster action: dry run only.",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 665 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 666 | "t2_support": "SUPPORTED", | Configuration field | Sets t2_support to "SUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 667 | "sdk_call": "ControlGripper(LEFT, POSITION)", | Configuration field | Sets sdk_call to "ControlGripper(LEFT, POSITION)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 668 | "section": "Section 22" | Configuration field | Sets section to "Section 22". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 669 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 670 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 671 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 672 | "id": "gripper_open_right", | Configuration field | Sets id to "gripper_open_right",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 673 | "label": "Open Right", | Configuration field | Sets label to "Open Right",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 674 | "category": "gripper", | Configuration field | Sets category to "gripper",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 675 | "group": "Gripper", | Configuration field | Sets group to "Gripper",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 676 | "description": "Open the right gripper (position mode)", | Configuration field | Sets description to "Open the right gripper (position mode)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 677 | "availability": "DRY_RUN", | Configuration field | Sets availability to "DRY_RUN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 678 | "availability_detail": "T2-supported: dry-run validation only", | Configuration field | Sets availability_detail to "T2-supported: dry-run validation only",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 679 | "requirement": "Gripper end effector installed (JZ / YS gripper variant)", | Configuration field | Sets requirement to "Gripper end effector installed (JZ / YS gripper variant)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 680 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 681 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 682 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 683 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 684 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 685 | "mode_detail": "Not an approved Booster action: dry run only.", | Configuration field | Sets mode_detail to "Not an approved Booster action: dry run only.",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 686 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 687 | "t2_support": "SUPPORTED", | Configuration field | Sets t2_support to "SUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 688 | "sdk_call": "ControlGripper(RIGHT, POSITION)", | Configuration field | Sets sdk_call to "ControlGripper(RIGHT, POSITION)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 689 | "section": "Section 22" | Configuration field | Sets section to "Section 22". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 690 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 691 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 692 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 693 | "id": "gripper_close_right", | Configuration field | Sets id to "gripper_close_right",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 694 | "label": "Close Right", | Configuration field | Sets label to "Close Right",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 695 | "category": "gripper", | Configuration field | Sets category to "gripper",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 696 | "group": "Gripper", | Configuration field | Sets group to "Gripper",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 697 | "description": "Close the right gripper (position mode)", | Configuration field | Sets description to "Close the right gripper (position mode)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 698 | "availability": "DRY_RUN", | Configuration field | Sets availability to "DRY_RUN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 699 | "availability_detail": "T2-supported: dry-run validation only", | Configuration field | Sets availability_detail to "T2-supported: dry-run validation only",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 700 | "requirement": "Gripper end effector installed (JZ / YS gripper variant)", | Configuration field | Sets requirement to "Gripper end effector installed (JZ / YS gripper variant)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 701 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 702 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 703 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 704 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 705 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 706 | "mode_detail": "Not an approved Booster action: dry run only.", | Configuration field | Sets mode_detail to "Not an approved Booster action: dry run only.",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 707 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 708 | "t2_support": "SUPPORTED", | Configuration field | Sets t2_support to "SUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 709 | "sdk_call": "ControlGripper(RIGHT, POSITION)", | Configuration field | Sets sdk_call to "ControlGripper(RIGHT, POSITION)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 710 | "section": "Section 22" | Configuration field | Sets section to "Section 22". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 711 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 712 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 713 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 714 | "id": "hand_open_left", | Configuration field | Sets id to "hand_open_left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 715 | "label": "Open Left Hand", | Configuration field | Sets label to "Open Left Hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 716 | "category": "dexterous_hand", | Configuration field | Sets category to "dexterous_hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 717 | "group": "Dexterous Hand", | Configuration field | Sets group to "Dexterous Hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 718 | "description": "Open the left hand (all axes)", | Configuration field | Sets description to "Open the left hand (all axes)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 719 | "availability": "DRY_RUN", | Configuration field | Sets availability to "DRY_RUN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 720 | "availability_detail": "T2-supported: dry-run validation only", | Configuration field | Sets availability_detail to "T2-supported: dry-run validation only",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 721 | "requirement": "Dexterous hand installed and hand type verified (Section 23)", | Configuration field | Sets requirement to "Dexterous hand installed and hand type verified (Section 23)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 722 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 723 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 724 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 725 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 726 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 727 | "mode_detail": "Not an approved Booster action: dry run only.", | Configuration field | Sets mode_detail to "Not an approved Booster action: dry run only.",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 728 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 729 | "t2_support": "SUPPORTED", | Configuration field | Sets t2_support to "SUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 730 | "sdk_call": "ControlDexterousHand(LEFT, ...)", | Configuration field | Sets sdk_call to "ControlDexterousHand(LEFT, ...)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 731 | "section": "Section 23" | Configuration field | Sets section to "Section 23". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 732 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 733 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 734 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 735 | "id": "hand_close_left", | Configuration field | Sets id to "hand_close_left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 736 | "label": "Close Left Hand", | Configuration field | Sets label to "Close Left Hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 737 | "category": "dexterous_hand", | Configuration field | Sets category to "dexterous_hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 738 | "group": "Dexterous Hand", | Configuration field | Sets group to "Dexterous Hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 739 | "description": "Close the left hand (all axes)", | Configuration field | Sets description to "Close the left hand (all axes)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 740 | "availability": "DRY_RUN", | Configuration field | Sets availability to "DRY_RUN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 741 | "availability_detail": "T2-supported: dry-run validation only", | Configuration field | Sets availability_detail to "T2-supported: dry-run validation only",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 742 | "requirement": "Dexterous hand installed and hand type verified (Section 23)", | Configuration field | Sets requirement to "Dexterous hand installed and hand type verified (Section 23)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 743 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 744 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 745 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 746 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 747 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 748 | "mode_detail": "Not an approved Booster action: dry run only.", | Configuration field | Sets mode_detail to "Not an approved Booster action: dry run only.",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 749 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 750 | "t2_support": "SUPPORTED", | Configuration field | Sets t2_support to "SUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 751 | "sdk_call": "ControlDexterousHand(LEFT, ...)", | Configuration field | Sets sdk_call to "ControlDexterousHand(LEFT, ...)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 752 | "section": "Section 23" | Configuration field | Sets section to "Section 23". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 753 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 754 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 755 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 756 | "id": "hand_open_right", | Configuration field | Sets id to "hand_open_right",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 757 | "label": "Open Right Hand", | Configuration field | Sets label to "Open Right Hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 758 | "category": "dexterous_hand", | Configuration field | Sets category to "dexterous_hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 759 | "group": "Dexterous Hand", | Configuration field | Sets group to "Dexterous Hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 760 | "description": "Open the right hand (all axes)", | Configuration field | Sets description to "Open the right hand (all axes)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 761 | "availability": "DRY_RUN", | Configuration field | Sets availability to "DRY_RUN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 762 | "availability_detail": "T2-supported: dry-run validation only", | Configuration field | Sets availability_detail to "T2-supported: dry-run validation only",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 763 | "requirement": "Dexterous hand installed and hand type verified (Section 23)", | Configuration field | Sets requirement to "Dexterous hand installed and hand type verified (Section 23)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 764 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 765 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 766 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 767 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 768 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 769 | "mode_detail": "Not an approved Booster action: dry run only.", | Configuration field | Sets mode_detail to "Not an approved Booster action: dry run only.",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 770 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 771 | "t2_support": "SUPPORTED", | Configuration field | Sets t2_support to "SUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 772 | "sdk_call": "ControlDexterousHand(RIGHT, ...)", | Configuration field | Sets sdk_call to "ControlDexterousHand(RIGHT, ...)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 773 | "section": "Section 23" | Configuration field | Sets section to "Section 23". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 774 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 775 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 776 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 777 | "id": "hand_close_right", | Configuration field | Sets id to "hand_close_right",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 778 | "label": "Close Right Hand", | Configuration field | Sets label to "Close Right Hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 779 | "category": "dexterous_hand", | Configuration field | Sets category to "dexterous_hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 780 | "group": "Dexterous Hand", | Configuration field | Sets group to "Dexterous Hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 781 | "description": "Close the right hand (all axes)", | Configuration field | Sets description to "Close the right hand (all axes)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 782 | "availability": "DRY_RUN", | Configuration field | Sets availability to "DRY_RUN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 783 | "availability_detail": "T2-supported: dry-run validation only", | Configuration field | Sets availability_detail to "T2-supported: dry-run validation only",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 784 | "requirement": "Dexterous hand installed and hand type verified (Section 23)", | Configuration field | Sets requirement to "Dexterous hand installed and hand type verified (Section 23)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 785 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 786 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 787 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 788 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 789 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 790 | "mode_detail": "Not an approved Booster action: dry run only.", | Configuration field | Sets mode_detail to "Not an approved Booster action: dry run only.",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 791 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 792 | "t2_support": "SUPPORTED", | Configuration field | Sets t2_support to "SUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 793 | "sdk_call": "ControlDexterousHand(RIGHT, ...)", | Configuration field | Sets sdk_call to "ControlDexterousHand(RIGHT, ...)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 794 | "section": "Section 23" | Configuration field | Sets section to "Section 23". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 795 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 796 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 797 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 798 | "id": "hand_grasp_left", | Configuration field | Sets id to "hand_grasp_left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 799 | "label": "Custom Grasp Left Hand", | Configuration field | Sets label to "Custom Grasp Left Hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 800 | "category": "dexterous_hand", | Configuration field | Sets category to "dexterous_hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 801 | "group": "Dexterous Hand", | Configuration field | Sets group to "Dexterous Hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 802 | "description": "Close all axes of the left hand to a set closure (0 open, 1 closed)", | Configuration field | Sets description to "Close all axes of the left hand to a set closure (0 open, 1 closed)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 803 | "availability": "DRY_RUN", | Configuration field | Sets availability to "DRY_RUN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 804 | "availability_detail": "T2-supported: dry-run validation only", | Configuration field | Sets availability_detail to "T2-supported: dry-run validation only",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 805 | "requirement": "Dexterous hand installed and hand type verified (Section 23)", | Configuration field | Sets requirement to "Dexterous hand installed and hand type verified (Section 23)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 806 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 807 | "param": "closure", | Configuration field | Sets param to "closure",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 808 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 809 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 810 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 811 | "mode_detail": "Not an approved Booster action: dry run only.", | Configuration field | Sets mode_detail to "Not an approved Booster action: dry run only.",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 812 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 813 | "t2_support": "SUPPORTED", | Configuration field | Sets t2_support to "SUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 814 | "sdk_call": "ControlDexterousHand(LEFT, finger angles)", | Configuration field | Sets sdk_call to "ControlDexterousHand(LEFT, finger angles)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 815 | "section": "Section 23" | Configuration field | Sets section to "Section 23". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 816 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 817 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 818 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 819 | "id": "hand_grasp_right", | Configuration field | Sets id to "hand_grasp_right",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 820 | "label": "Custom Grasp Right Hand", | Configuration field | Sets label to "Custom Grasp Right Hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 821 | "category": "dexterous_hand", | Configuration field | Sets category to "dexterous_hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 822 | "group": "Dexterous Hand", | Configuration field | Sets group to "Dexterous Hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 823 | "description": "Close all axes of the right hand to a set closure (0 open, 1 closed)", | Configuration field | Sets description to "Close all axes of the right hand to a set closure (0 open, 1 closed)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 824 | "availability": "DRY_RUN", | Configuration field | Sets availability to "DRY_RUN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 825 | "availability_detail": "T2-supported: dry-run validation only", | Configuration field | Sets availability_detail to "T2-supported: dry-run validation only",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 826 | "requirement": "Dexterous hand installed and hand type verified (Section 23)", | Configuration field | Sets requirement to "Dexterous hand installed and hand type verified (Section 23)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 827 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 828 | "param": "closure", | Configuration field | Sets param to "closure",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 829 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 830 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 831 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 832 | "mode_detail": "Not an approved Booster action: dry run only.", | Configuration field | Sets mode_detail to "Not an approved Booster action: dry run only.",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 833 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 834 | "t2_support": "SUPPORTED", | Configuration field | Sets t2_support to "SUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 835 | "sdk_call": "ControlDexterousHand(RIGHT, finger angles)", | Configuration field | Sets sdk_call to "ControlDexterousHand(RIGHT, finger angles)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 836 | "section": "Section 23" | Configuration field | Sets section to "Section 23". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 837 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 838 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 839 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 840 | "id": "traj_load", | Configuration field | Sets id to "traj_load",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 841 | "label": "Load Trajectory", | Configuration field | Sets label to "Load Trajectory",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 842 | "category": "trajectory", | Configuration field | Sets category to "trajectory",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 843 | "group": "Lifecycle", | Configuration field | Sets group to "Lifecycle",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 844 | "description": "Load a custom trained trajectory", | Configuration field | Sets description to "Load a custom trained trajectory",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 845 | "availability": "NOT_CONFIGURED", | Configuration field | Sets availability to "NOT_CONFIGURED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 846 | "availability_detail": "Needs a trained trajectory artifact", | Configuration field | Sets availability_detail to "Needs a trained trajectory artifact",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 847 | "requirement": "Trained trajectory artifact (model + parameters) required", | Configuration field | Sets requirement to "Trained trajectory artifact (model + parameters) required",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 848 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 849 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 850 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 851 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 852 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 853 | "mode_detail": null, | Configuration field | Sets mode_detail to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 854 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 855 | "t2_support": "REQUIRES_ARTIFACT", | Configuration field | Sets t2_support to "REQUIRES_ARTIFACT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 856 | "sdk_call": "LoadCustomTrainedTraj", | Configuration field | Sets sdk_call to "LoadCustomTrainedTraj",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 857 | "section": "Section 27" | Configuration field | Sets section to "Section 27". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 858 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 859 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 860 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 861 | "id": "traj_activate", | Configuration field | Sets id to "traj_activate",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 862 | "label": "Activate Trajectory", | Configuration field | Sets label to "Activate Trajectory",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 863 | "category": "trajectory", | Configuration field | Sets category to "trajectory",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 864 | "group": "Lifecycle", | Configuration field | Sets group to "Lifecycle",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 865 | "description": "Run the loaded trajectory", | Configuration field | Sets description to "Run the loaded trajectory",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 866 | "availability": "NOT_CONFIGURED", | Configuration field | Sets availability to "NOT_CONFIGURED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 867 | "availability_detail": "Needs a trained trajectory artifact", | Configuration field | Sets availability_detail to "Needs a trained trajectory artifact",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 868 | "requirement": "Trained trajectory artifact (model + parameters) required", | Configuration field | Sets requirement to "Trained trajectory artifact (model + parameters) required",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 869 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 870 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 871 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 872 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 873 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 874 | "mode_detail": null, | Configuration field | Sets mode_detail to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 875 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 876 | "t2_support": "REQUIRES_ARTIFACT", | Configuration field | Sets t2_support to "REQUIRES_ARTIFACT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 877 | "sdk_call": "ActivateCustomTrainedTraj", | Configuration field | Sets sdk_call to "ActivateCustomTrainedTraj",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 878 | "section": "Section 27" | Configuration field | Sets section to "Section 27". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 879 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 880 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 881 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 882 | "id": "traj_unload", | Configuration field | Sets id to "traj_unload",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 883 | "label": "Unload Trajectory", | Configuration field | Sets label to "Unload Trajectory",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 884 | "category": "trajectory", | Configuration field | Sets category to "trajectory",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 885 | "group": "Lifecycle", | Configuration field | Sets group to "Lifecycle",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 886 | "description": "Unload the trajectory", | Configuration field | Sets description to "Unload the trajectory",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 887 | "availability": "NOT_CONFIGURED", | Configuration field | Sets availability to "NOT_CONFIGURED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 888 | "availability_detail": "Needs a trained trajectory artifact", | Configuration field | Sets availability_detail to "Needs a trained trajectory artifact",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 889 | "requirement": "Trained trajectory artifact (model + parameters) required", | Configuration field | Sets requirement to "Trained trajectory artifact (model + parameters) required",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 890 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 891 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 892 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 893 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 894 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 895 | "mode_detail": null, | Configuration field | Sets mode_detail to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 896 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 897 | "t2_support": "REQUIRES_ARTIFACT", | Configuration field | Sets t2_support to "REQUIRES_ARTIFACT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 898 | "sdk_call": "UnloadCustomTrainedTraj", | Configuration field | Sets sdk_call to "UnloadCustomTrainedTraj",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 899 | "section": "Section 27" | Configuration field | Sets section to "Section 27". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 900 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 901 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 902 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 903 | "id": "traj_status", | Configuration field | Sets id to "traj_status",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 904 | "label": "Trajectory Status", | Configuration field | Sets label to "Trajectory Status",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 905 | "category": "trajectory", | Configuration field | Sets category to "trajectory",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 906 | "group": "Lifecycle", | Configuration field | Sets group to "Lifecycle",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 907 | "description": "Query trained trajectory status (read-only)", | Configuration field | Sets description to "Query trained trajectory status (read-only)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 908 | "availability": "DRY_RUN", | Configuration field | Sets availability to "DRY_RUN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 909 | "availability_detail": "T2-supported: dry-run validation only", | Configuration field | Sets availability_detail to "T2-supported: dry-run validation only",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 910 | "requirement": null, | Configuration field | Sets requirement to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 911 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 912 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 913 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 914 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 915 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 916 | "mode_detail": "Not an approved Booster action: dry run only.", | Configuration field | Sets mode_detail to "Not an approved Booster action: dry run only.",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 917 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 918 | "t2_support": "SUPPORTED", | Configuration field | Sets t2_support to "SUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 919 | "sdk_call": "GetTrainedTrajStatus", | Configuration field | Sets sdk_call to "GetTrainedTrajStatus",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 920 | "section": "Section 27" | Configuration field | Sets section to "Section 27". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 921 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 922 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 923 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 924 | "id": "traj_record", | Configuration field | Sets id to "traj_record",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 925 | "label": "Record Trajectory", | Configuration field | Sets label to "Record Trajectory",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 926 | "category": "trajectory", | Configuration field | Sets category to "trajectory",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 927 | "group": "Record & Replay", | Configuration field | Sets group to "Record & Replay",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 928 | "description": "Record a demonstration", | Configuration field | Sets description to "Record a demonstration",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 929 | "availability": "UNAVAILABLE", | Configuration field | Sets availability to "UNAVAILABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 930 | "availability_detail": "Not supported on T2 (SDK 1.7.3)", | Configuration field | Sets availability_detail to "Not supported on T2 (SDK 1.7.3)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 931 | "requirement": null, | Configuration field | Sets requirement to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 932 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 933 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 934 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 935 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 936 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 937 | "mode_detail": null, | Configuration field | Sets mode_detail to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 938 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 939 | "t2_support": "NOT_T2_SUPPORTED", | Configuration field | Sets t2_support to "NOT_T2_SUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 940 | "sdk_call": "RecordTrajectory", | Configuration field | Sets sdk_call to "RecordTrajectory",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 941 | "section": "Section 24" | Configuration field | Sets section to "Section 24". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 942 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 943 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 944 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 945 | "id": "traj_replay", | Configuration field | Sets id to "traj_replay",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 946 | "label": "Replay Trajectory", | Configuration field | Sets label to "Replay Trajectory",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 947 | "category": "trajectory", | Configuration field | Sets category to "trajectory",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 948 | "group": "Record & Replay", | Configuration field | Sets group to "Record & Replay",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 949 | "description": "Replay a recorded demonstration", | Configuration field | Sets description to "Replay a recorded demonstration",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 950 | "availability": "UNAVAILABLE", | Configuration field | Sets availability to "UNAVAILABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 951 | "availability_detail": "Not supported on T2 (SDK 1.7.3)", | Configuration field | Sets availability_detail to "Not supported on T2 (SDK 1.7.3)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 952 | "requirement": null, | Configuration field | Sets requirement to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 953 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 954 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 955 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 956 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 957 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 958 | "mode_detail": null, | Configuration field | Sets mode_detail to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 959 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 960 | "t2_support": "NOT_T2_SUPPORTED", | Configuration field | Sets t2_support to "NOT_T2_SUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 961 | "sdk_call": "ReplayTrajectory", | Configuration field | Sets sdk_call to "ReplayTrajectory",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 962 | "section": "Section 24" | Configuration field | Sets section to "Section 24". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 963 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 964 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 965 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 966 | "execution": { | Configuration field | Sets execution to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 967 | "dry_run": true, | Configuration field | Sets dry_run to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 968 | "software_execution": true, | Configuration field | Sets software_execution to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 969 | "simulation": true, | Configuration field | Sets simulation to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 970 | "real_adapter": true, | Configuration field | Sets real_adapter to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 971 | "physical_execution": false, | Configuration field | Sets physical_execution to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 972 | "cancel": false, | Configuration field | Sets cancel to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 973 | "detail": "Requests go to the Booster action interface. Simulation runs the action lifecycle without the robot. Hardware adapter: no Booster RPC service is configured for this process; physical execution is disabled by policy. Physical execution is disabled by policy. No cancel: the Booster SDK has none." | Configuration field | Sets detail to "Requests go to the Booster action interface. Simulation runs the action lifecycle without the robot. Hardware adapter: no Booster RPC serv…. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 974 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 975 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-694afeeaf52a8d"></a>

#### 10.659 Booster_T2/dashboard/frontend/src/test/fixtures/motion_catalog_unitree.json

- Package and format — · json · test/development. 249 lines.
- Role motion catalog unitree — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```json
    1  {
    2    "robot_id": "unitree_r1",
    3    "categories": [
    4      {
    5        "key": "posture",
    6        "label": "Posture",
    7        "total": 6,
    8        "available": 6
    9      },
   10      {
   11        "key": "gesture",
   12        "label": "Gestures",
   13        "total": 4,
   14        "available": 4
   15      }
   16    ],
   17    "actions": [
   18      {
   19        "id": "zero_torque",
   20        "label": "Zero Torque",
   21        "category": "posture",
   22        "group": "State transitions",
   23        "description": "Motors produce no torque.",
   24        "availability": "DRY_RUN",
   25        "availability_detail": "Implemented in the R1 runtime; hardware test later",
   26        "requirement": null,
   27        "hazard": "No motor torque: the robot falls unless supported",
   28        "param": null,
   29        "modes": [
   30          "dry_run"
   31        ],
   32        "mode_detail": "Protected: may drop the robot. Dry run only until operator protection exists.",
   33        "extensions": {
   34          "command": "zero_torque",
   35          "fsm_id": 0,
   36          "fsm_name": "ZeroTorque"
   37        }
   38      },
   39      {
   40        "id": "damp",
   41        "label": "Damp",
   42        "category": "posture",
   43        "group": "State transitions",
   44        "description": "Damped joints; not a normal stop (R1 stop policy).",
   45        "availability": "DRY_RUN",
   46        "availability_detail": "Implemented in the R1 runtime; hardware test later",
   47        "requirement": null,
   48        "hazard": "Damped joints: the robot may sag or fall",
   49        "param": null,
   50        "modes": [
   51          "dry_run"
   52        ],
   53        "mode_detail": "Protected: may drop the robot. Dry run only until operator protection exists.",
   54        "extensions": {
   55          "command": "damp",
   56          "fsm_id": 1,
   57          "fsm_name": "Damp"
   58        }
   59      },
   60      {
   61        "id": "stance",
   62        "label": "Stance",
   63        "category": "posture",
   64        "group": "State transitions",
   65        "description": "Stand in place.",
   66        "availability": "DRY_RUN",
   67        "availability_detail": "Implemented in the R1 runtime; hardware test later",
   68        "requirement": null,
   69        "hazard": "Whole-body motion: clear space around the robot",
   70        "param": null,
   71        "modes": [
   72          "dry_run",
   73          "simulate"
   74        ],
   75        "mode_detail": null,
   76        "extensions": {
   77          "command": "stance",
   78          "fsm_id": 4,
   79          "fsm_name": "Stance"
   80        }
   81      },
   82      {
   83        "id": "start",
   84        "label": "Start",
   85        "category": "posture",
   86        "group": "State transitions",
   87        "description": "Locomotion-ready state (R1Robot.start() is this command).",
   88        "availability": "DRY_RUN",
   89        "availability_detail": "Implemented in the R1 runtime; hardware test later",
   90        "requirement": null,
   91        "hazard": "Whole-body motion: clear space around the robot",
   92        "param": null,
   93        "modes": [
   94          "dry_run",
   95          "simulate"
   96        ],
   97        "mode_detail": null,
   98        "extensions": {
   99          "command": "start",
  100          "fsm_id": 811,
  101          "fsm_name": "Start"
  102        }
  103      },
  104      {
  105        "id": "lie_to_stand",
  106        "label": "Lie to Stand",
  107        "category": "posture",
  108        "group": "Posture transitions",
  109        "description": "Stand up from lying.",
  110        "availability": "DRY_RUN",
  111        "availability_detail": "Implemented in the R1 runtime; hardware test later",
  112        "requirement": null,
  113        "hazard": "Whole-body motion: clear space around the robot",
  114        "param": null,
  115        "modes": [
  116          "dry_run",
  117          "simulate"
  118        ],
  119        "mode_detail": null,
  120        "extensions": {
  121          "command": "lie_to_stand",
  122          "fsm_id": 701,
  123          "fsm_name": "Lie2StandUp"
  124        }
  125      },
  126      {
  127        "id": "stand_to_lie",
  128        "label": "Stand to Lie",
  129        "category": "posture",
  130        "group": "Posture transitions",
  131        "description": "Lie down from standing.",
  132        "availability": "DRY_RUN",
  133        "availability_detail": "Implemented in the R1 runtime; hardware test later",
  134        "requirement": null,
  135        "hazard": "The robot lowers itself to the ground",
  136        "param": null,
  137        "modes": [
  138          "dry_run"
  139        ],
  140        "mode_detail": "Protected: may drop the robot. Dry run only until operator protection exists.",
  141        "extensions": {
  142          "command": "stand_to_lie",
  143          "fsm_id": 702,
  144          "fsm_name": "StandUp2Lie"
  145        }
  146      },
  147      {
  148        "id": "wave_hand_continuous",
  149        "label": "Wave Hand (continuous)",
  150        "category": "gesture",
  151        "group": "Wave",
  152        "description": "Keep waving.",
  153        "availability": "DRY_RUN",
  154        "availability_detail": "Implemented in the R1 runtime; hardware test later",
  155        "requirement": null,
  156        "hazard": null,
  157        "param": null,
  158        "modes": [
  159          "dry_run",
  160          "simulate"
  161        ],
  162        "mode_detail": null,
  163        "extensions": {
  164          "command": "wave_hand",
  165          "continuous": true,
  166          "task_id": 1,
  167          "task_name": "WaveHandContinuous"
  168        }
  169      },
  170      {
  171        "id": "wave_hand_stop",
  172        "label": "Wave Hand Stop",
  173        "category": "gesture",
  174        "group": "Wave",
  175        "description": "Task 0 (WaveHandStop); sent by wave_hand(continuous=False).",
  176        "availability": "DRY_RUN",
  177        "availability_detail": "Implemented in the R1 runtime; hardware test later",
  178        "requirement": null,
  179        "hazard": null,
  180        "param": null,
  181        "modes": [
  182          "dry_run",
  183          "simulate"
  184        ],
  185        "mode_detail": null,
  186        "extensions": {
  187          "command": "wave_hand",
  188          "continuous": false,
  189          "task_id": 0,
  190          "task_name": "WaveHandStop"
  191        }
  192      },
  193      {
  194        "id": "shake_hand_stage_2",
  195        "label": "Shake Hand (stage 2)",
  196        "category": "gesture",
  197        "group": "Shake hand",
  198        "description": "Handshake stage 2.",
  199        "availability": "DRY_RUN",
  200        "availability_detail": "Implemented in the R1 runtime; hardware test later",
  201        "requirement": null,
  202        "hazard": null,
  203        "param": null,
  204        "modes": [
  205          "dry_run",
  206          "simulate"
  207        ],
  208        "mode_detail": null,
  209        "extensions": {
  210          "command": "shake_hand",
  211          "stage": 2,
  212          "task_id": 2,
  213          "task_name": "ShakeHandStage2"
  214        }
  215      },
  216      {
  217        "id": "shake_hand_stage_3",
  218        "label": "Shake Hand (stage 3)",
  219        "category": "gesture",
  220        "group": "Shake hand",
  221        "description": "Handshake stage 3.",
  222        "availability": "DRY_RUN",
  223        "availability_detail": "Implemented in the R1 runtime; hardware test later",
  224        "requirement": null,
  225        "hazard": null,
  226        "param": null,
  227        "modes": [
  228          "dry_run",
  229          "simulate"
  230        ],
  231        "mode_detail": null,
  232        "extensions": {
  233          "command": "shake_hand",
  234          "stage": 3,
  235          "task_id": 3,
  236          "task_name": "ShakeHandStage3"
  237        }
  238      }
  239    ],
  240    "execution": {
  241      "dry_run": true,
  242      "software_execution": true,
  243      "simulation": true,
  244      "real_adapter": true,
  245      "physical_execution": false,
  246      "cancel": false,
  247      "detail": "Requests go to the Unitree R1CommandManager. Simulation runs the real R1 command chain (execution gate, posture and task policies) with a simulated RPC; the R1 controller acknowledges commands and reports no completion. Hardware: R1Robot.command, physical execution disabled by policy. No cancel: the R1 runtime has none."
  248    }
  249  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 2 | "robot_id": "unitree_r1", | Configuration field | Sets robot_id to "unitree_r1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3 | "categories": [ | Configuration field | Sets categories to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 4 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 5 | "key": "posture", | Configuration field | Sets key to "posture",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 6 | "label": "Posture", | Configuration field | Sets label to "Posture",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 7 | "total": 6, | Configuration field | Sets total to 6,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 8 | "available": 6 | Configuration field | Sets available to 6. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 9 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | "key": "gesture", | Configuration field | Sets key to "gesture",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 12 | "label": "Gestures", | Configuration field | Sets label to "Gestures",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 13 | "total": 4, | Configuration field | Sets total to 4,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 14 | "available": 4 | Configuration field | Sets available to 4. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 15 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 16 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 17 | "actions": [ | Configuration field | Sets actions to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 18 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 19 | "id": "zero_torque", | Configuration field | Sets id to "zero_torque",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 20 | "label": "Zero Torque", | Configuration field | Sets label to "Zero Torque",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 21 | "category": "posture", | Configuration field | Sets category to "posture",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 22 | "group": "State transitions", | Configuration field | Sets group to "State transitions",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 23 | "description": "Motors produce no torque.", | Configuration field | Sets description to "Motors produce no torque.",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 24 | "availability": "DRY_RUN", | Configuration field | Sets availability to "DRY_RUN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 25 | "availability_detail": "Implemented in the R1 runtime; hardware test later", | Configuration field | Sets availability_detail to "Implemented in the R1 runtime; hardware test later",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 26 | "requirement": null, | Configuration field | Sets requirement to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 27 | "hazard": "No motor torque: the robot falls unless supported", | Configuration field | Sets hazard to "No motor torque: the robot falls unless supported",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 28 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 29 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 30 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 32 | "mode_detail": "Protected: may drop the robot. Dry run only until operator protection exists.", | Configuration field | Sets mode_detail to "Protected: may drop the robot. Dry run only until operator protection exists.",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 33 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 34 | "command": "zero_torque", | Configuration field | Sets command to "zero_torque",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 35 | "fsm_id": 0, | Configuration field | Sets fsm_id to 0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 36 | "fsm_name": "ZeroTorque" | Configuration field | Sets fsm_name to "ZeroTorque". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 37 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 38 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 39 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 40 | "id": "damp", | Configuration field | Sets id to "damp",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 41 | "label": "Damp", | Configuration field | Sets label to "Damp",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 42 | "category": "posture", | Configuration field | Sets category to "posture",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 43 | "group": "State transitions", | Configuration field | Sets group to "State transitions",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 44 | "description": "Damped joints; not a normal stop (R1 stop policy).", | Configuration field | Sets description to "Damped joints; not a normal stop (R1 stop policy).",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 45 | "availability": "DRY_RUN", | Configuration field | Sets availability to "DRY_RUN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 46 | "availability_detail": "Implemented in the R1 runtime; hardware test later", | Configuration field | Sets availability_detail to "Implemented in the R1 runtime; hardware test later",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 47 | "requirement": null, | Configuration field | Sets requirement to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 48 | "hazard": "Damped joints: the robot may sag or fall", | Configuration field | Sets hazard to "Damped joints: the robot may sag or fall",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 49 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 50 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 51 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 53 | "mode_detail": "Protected: may drop the robot. Dry run only until operator protection exists.", | Configuration field | Sets mode_detail to "Protected: may drop the robot. Dry run only until operator protection exists.",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 54 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 55 | "command": "damp", | Configuration field | Sets command to "damp",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 56 | "fsm_id": 1, | Configuration field | Sets fsm_id to 1,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 57 | "fsm_name": "Damp" | Configuration field | Sets fsm_name to "Damp". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 58 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 59 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 60 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 61 | "id": "stance", | Configuration field | Sets id to "stance",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 62 | "label": "Stance", | Configuration field | Sets label to "Stance",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 63 | "category": "posture", | Configuration field | Sets category to "posture",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 64 | "group": "State transitions", | Configuration field | Sets group to "State transitions",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 65 | "description": "Stand in place.", | Configuration field | Sets description to "Stand in place.",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 66 | "availability": "DRY_RUN", | Configuration field | Sets availability to "DRY_RUN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 67 | "availability_detail": "Implemented in the R1 runtime; hardware test later", | Configuration field | Sets availability_detail to "Implemented in the R1 runtime; hardware test later",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 68 | "requirement": null, | Configuration field | Sets requirement to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 69 | "hazard": "Whole-body motion: clear space around the robot", | Configuration field | Sets hazard to "Whole-body motion: clear space around the robot",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 70 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 71 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 72 | "dry_run", | Statement / continuation | Contributes "dry_run", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 | "simulate" | Statement / continuation | Contributes "simulate" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 75 | "mode_detail": null, | Configuration field | Sets mode_detail to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 76 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 77 | "command": "stance", | Configuration field | Sets command to "stance",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 78 | "fsm_id": 4, | Configuration field | Sets fsm_id to 4,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 79 | "fsm_name": "Stance" | Configuration field | Sets fsm_name to "Stance". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 80 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 81 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 82 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 83 | "id": "start", | Configuration field | Sets id to "start",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 84 | "label": "Start", | Configuration field | Sets label to "Start",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 85 | "category": "posture", | Configuration field | Sets category to "posture",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 86 | "group": "State transitions", | Configuration field | Sets group to "State transitions",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 87 | "description": "Locomotion-ready state (R1Robot.start() is this command).", | Configuration field | Sets description to "Locomotion-ready state (R1Robot.start() is this command).",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 88 | "availability": "DRY_RUN", | Configuration field | Sets availability to "DRY_RUN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 89 | "availability_detail": "Implemented in the R1 runtime; hardware test later", | Configuration field | Sets availability_detail to "Implemented in the R1 runtime; hardware test later",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 90 | "requirement": null, | Configuration field | Sets requirement to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 91 | "hazard": "Whole-body motion: clear space around the robot", | Configuration field | Sets hazard to "Whole-body motion: clear space around the robot",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 92 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 93 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 94 | "dry_run", | Statement / continuation | Contributes "dry_run", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 95 | "simulate" | Statement / continuation | Contributes "simulate" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 96 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 97 | "mode_detail": null, | Configuration field | Sets mode_detail to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 98 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 99 | "command": "start", | Configuration field | Sets command to "start",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 100 | "fsm_id": 811, | Configuration field | Sets fsm_id to 811,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 101 | "fsm_name": "Start" | Configuration field | Sets fsm_name to "Start". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 102 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 103 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 104 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 105 | "id": "lie_to_stand", | Configuration field | Sets id to "lie_to_stand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 106 | "label": "Lie to Stand", | Configuration field | Sets label to "Lie to Stand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 107 | "category": "posture", | Configuration field | Sets category to "posture",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 108 | "group": "Posture transitions", | Configuration field | Sets group to "Posture transitions",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 109 | "description": "Stand up from lying.", | Configuration field | Sets description to "Stand up from lying.",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 110 | "availability": "DRY_RUN", | Configuration field | Sets availability to "DRY_RUN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 111 | "availability_detail": "Implemented in the R1 runtime; hardware test later", | Configuration field | Sets availability_detail to "Implemented in the R1 runtime; hardware test later",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 112 | "requirement": null, | Configuration field | Sets requirement to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 113 | "hazard": "Whole-body motion: clear space around the robot", | Configuration field | Sets hazard to "Whole-body motion: clear space around the robot",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 114 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 115 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 116 | "dry_run", | Statement / continuation | Contributes "dry_run", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 117 | "simulate" | Statement / continuation | Contributes "simulate" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 118 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 119 | "mode_detail": null, | Configuration field | Sets mode_detail to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 120 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 121 | "command": "lie_to_stand", | Configuration field | Sets command to "lie_to_stand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 122 | "fsm_id": 701, | Configuration field | Sets fsm_id to 701,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 123 | "fsm_name": "Lie2StandUp" | Configuration field | Sets fsm_name to "Lie2StandUp". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 124 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 125 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 126 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 127 | "id": "stand_to_lie", | Configuration field | Sets id to "stand_to_lie",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 128 | "label": "Stand to Lie", | Configuration field | Sets label to "Stand to Lie",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 129 | "category": "posture", | Configuration field | Sets category to "posture",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 130 | "group": "Posture transitions", | Configuration field | Sets group to "Posture transitions",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 131 | "description": "Lie down from standing.", | Configuration field | Sets description to "Lie down from standing.",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 132 | "availability": "DRY_RUN", | Configuration field | Sets availability to "DRY_RUN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 133 | "availability_detail": "Implemented in the R1 runtime; hardware test later", | Configuration field | Sets availability_detail to "Implemented in the R1 runtime; hardware test later",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 134 | "requirement": null, | Configuration field | Sets requirement to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 135 | "hazard": "The robot lowers itself to the ground", | Configuration field | Sets hazard to "The robot lowers itself to the ground",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 136 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 137 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 138 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 139 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 140 | "mode_detail": "Protected: may drop the robot. Dry run only until operator protection exists.", | Configuration field | Sets mode_detail to "Protected: may drop the robot. Dry run only until operator protection exists.",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 141 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 142 | "command": "stand_to_lie", | Configuration field | Sets command to "stand_to_lie",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 143 | "fsm_id": 702, | Configuration field | Sets fsm_id to 702,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 144 | "fsm_name": "StandUp2Lie" | Configuration field | Sets fsm_name to "StandUp2Lie". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 145 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 146 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 147 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 148 | "id": "wave_hand_continuous", | Configuration field | Sets id to "wave_hand_continuous",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 149 | "label": "Wave Hand (continuous)", | Configuration field | Sets label to "Wave Hand (continuous)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 150 | "category": "gesture", | Configuration field | Sets category to "gesture",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 151 | "group": "Wave", | Configuration field | Sets group to "Wave",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 152 | "description": "Keep waving.", | Configuration field | Sets description to "Keep waving.",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 153 | "availability": "DRY_RUN", | Configuration field | Sets availability to "DRY_RUN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 154 | "availability_detail": "Implemented in the R1 runtime; hardware test later", | Configuration field | Sets availability_detail to "Implemented in the R1 runtime; hardware test later",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 155 | "requirement": null, | Configuration field | Sets requirement to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 156 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 157 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 158 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 159 | "dry_run", | Statement / continuation | Contributes "dry_run", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 160 | "simulate" | Statement / continuation | Contributes "simulate" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 161 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 162 | "mode_detail": null, | Configuration field | Sets mode_detail to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 163 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 164 | "command": "wave_hand", | Configuration field | Sets command to "wave_hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 165 | "continuous": true, | Configuration field | Sets continuous to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 166 | "task_id": 1, | Configuration field | Sets task_id to 1,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 167 | "task_name": "WaveHandContinuous" | Configuration field | Sets task_name to "WaveHandContinuous". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 168 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 169 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 170 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 171 | "id": "wave_hand_stop", | Configuration field | Sets id to "wave_hand_stop",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 172 | "label": "Wave Hand Stop", | Configuration field | Sets label to "Wave Hand Stop",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 173 | "category": "gesture", | Configuration field | Sets category to "gesture",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 174 | "group": "Wave", | Configuration field | Sets group to "Wave",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 175 | "description": "Task 0 (WaveHandStop); sent by wave_hand(continuous=False).", | Configuration field | Sets description to "Task 0 (WaveHandStop); sent by wave_hand(continuous=False).",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 176 | "availability": "DRY_RUN", | Configuration field | Sets availability to "DRY_RUN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 177 | "availability_detail": "Implemented in the R1 runtime; hardware test later", | Configuration field | Sets availability_detail to "Implemented in the R1 runtime; hardware test later",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 178 | "requirement": null, | Configuration field | Sets requirement to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 179 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 180 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 181 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 182 | "dry_run", | Statement / continuation | Contributes "dry_run", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 183 | "simulate" | Statement / continuation | Contributes "simulate" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 184 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 185 | "mode_detail": null, | Configuration field | Sets mode_detail to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 186 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 187 | "command": "wave_hand", | Configuration field | Sets command to "wave_hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 188 | "continuous": false, | Configuration field | Sets continuous to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 189 | "task_id": 0, | Configuration field | Sets task_id to 0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 190 | "task_name": "WaveHandStop" | Configuration field | Sets task_name to "WaveHandStop". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 191 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 192 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 193 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 194 | "id": "shake_hand_stage_2", | Configuration field | Sets id to "shake_hand_stage_2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 195 | "label": "Shake Hand (stage 2)", | Configuration field | Sets label to "Shake Hand (stage 2)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 196 | "category": "gesture", | Configuration field | Sets category to "gesture",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 197 | "group": "Shake hand", | Configuration field | Sets group to "Shake hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 198 | "description": "Handshake stage 2.", | Configuration field | Sets description to "Handshake stage 2.",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 199 | "availability": "DRY_RUN", | Configuration field | Sets availability to "DRY_RUN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 200 | "availability_detail": "Implemented in the R1 runtime; hardware test later", | Configuration field | Sets availability_detail to "Implemented in the R1 runtime; hardware test later",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 201 | "requirement": null, | Configuration field | Sets requirement to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 202 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 203 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 204 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 205 | "dry_run", | Statement / continuation | Contributes "dry_run", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 206 | "simulate" | Statement / continuation | Contributes "simulate" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 207 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 208 | "mode_detail": null, | Configuration field | Sets mode_detail to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 209 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 210 | "command": "shake_hand", | Configuration field | Sets command to "shake_hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 211 | "stage": 2, | Configuration field | Sets stage to 2,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 212 | "task_id": 2, | Configuration field | Sets task_id to 2,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 213 | "task_name": "ShakeHandStage2" | Configuration field | Sets task_name to "ShakeHandStage2". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 214 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 215 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 216 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 217 | "id": "shake_hand_stage_3", | Configuration field | Sets id to "shake_hand_stage_3",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 218 | "label": "Shake Hand (stage 3)", | Configuration field | Sets label to "Shake Hand (stage 3)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 219 | "category": "gesture", | Configuration field | Sets category to "gesture",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 220 | "group": "Shake hand", | Configuration field | Sets group to "Shake hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 221 | "description": "Handshake stage 3.", | Configuration field | Sets description to "Handshake stage 3.",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 222 | "availability": "DRY_RUN", | Configuration field | Sets availability to "DRY_RUN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 223 | "availability_detail": "Implemented in the R1 runtime; hardware test later", | Configuration field | Sets availability_detail to "Implemented in the R1 runtime; hardware test later",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 224 | "requirement": null, | Configuration field | Sets requirement to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 225 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 226 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 227 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 228 | "dry_run", | Statement / continuation | Contributes "dry_run", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 229 | "simulate" | Statement / continuation | Contributes "simulate" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 230 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 231 | "mode_detail": null, | Configuration field | Sets mode_detail to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 232 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 233 | "command": "shake_hand", | Configuration field | Sets command to "shake_hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 234 | "stage": 3, | Configuration field | Sets stage to 3,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 235 | "task_id": 3, | Configuration field | Sets task_id to 3,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 236 | "task_name": "ShakeHandStage3" | Configuration field | Sets task_name to "ShakeHandStage3". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 237 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 238 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 239 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 240 | "execution": { | Configuration field | Sets execution to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 241 | "dry_run": true, | Configuration field | Sets dry_run to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 242 | "software_execution": true, | Configuration field | Sets software_execution to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 243 | "simulation": true, | Configuration field | Sets simulation to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 244 | "real_adapter": true, | Configuration field | Sets real_adapter to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 245 | "physical_execution": false, | Configuration field | Sets physical_execution to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 246 | "cancel": false, | Configuration field | Sets cancel to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 247 | "detail": "Requests go to the Unitree R1CommandManager. Simulation runs the real R1 command chain (execution gate, posture and task policies) with a simulated RPC; the R1 controller acknowledges commands and reports no completion. Hardware: R1Robot.command, physical execution disabled by policy. No cancel: the R1 runtime has none." | Configuration field | Sets detail to "Requests go to the Unitree R1CommandManager. Simulation runs the real R1 command chain (execution gate, posture and task policies) with a …. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 248 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 249 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-8a639a602fbceb"></a>

#### 10.660 Booster_T2/dashboard/frontend/src/test/fixtures/motion_record_damping.json

- Package and format — · json · test/development. 61 lines.
- Role motion record damping — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```json
    1  {
    2    "robot_id": "booster_t2",
    3    "command": "motion_request",
    4    "accepted": true,
    5    "execution_mode": "MOCK",
    6    "request_id": "op-damping-1",
    7    "message": "Validated only. Nothing was sent to the robot.",
    8    "seq": 1,
    9    "requested_at": 1791059514393.0679,
   10    "started_at": null,
   11    "updated_at": 1791059514393.0679,
   12    "finished_at": 1791059514393.0679,
   13    "action_id": "mode_damping",
   14    "label": "Damping",
   15    "category": "posture",
   16    "mode": "dry_run",
   17    "state": "VALIDATED",
   18    "checks": [
   19      {
   20        "name": "T2 support",
   21        "ok": true,
   22        "detail": "T2-supported: dry-run validation only (SDK, ChangeMode(RobotMode::kDamping))",
   23        "blocking": true
   24      },
   25      {
   26        "name": "Hazard",
   27        "ok": null,
   28        "detail": "Motors go limp: the robot may fall unless supported",
   29        "blocking": false
   30      },
   31      {
   32        "name": "Robot link",
   33        "ok": true,
   34        "detail": "MOCK: No robot, simulated status only",
   35        "blocking": false
   36      },
   37      {
   38        "name": "Robot mode",
   39        "ok": null,
   40        "detail": "PREPARE (body control PREPARE); mode acceptability is decided by the core action validator",
   41        "blocking": false
   42      },
   43      {
   44        "name": "Execution path",
   45        "ok": null,
   46        "detail": "Dry run: validated only. Physical execution is disabled by policy: no request reaches the robot.",
   47        "blocking": false
   48      }
   49    ],
   50    "source": "MOCK",
   51    "closure": null,
   52    "backend": "validation",
   53    "physical": false,
   54    "events": [
   55      {
   56        "state": "VALIDATED",
   57        "at": 1791059514393.0679,
   58        "reason": "Validated only. Nothing was sent to the robot."
   59      }
   60    ]
   61  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 2 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3 | "command": "motion_request", | Configuration field | Sets command to "motion_request",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 4 | "accepted": true, | Configuration field | Sets accepted to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 5 | "execution_mode": "MOCK", | Configuration field | Sets execution_mode to "MOCK",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 6 | "request_id": "op-damping-1", | Configuration field | Sets request_id to "op-damping-1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 7 | "message": "Validated only. Nothing was sent to the robot.", | Configuration field | Sets message to "Validated only. Nothing was sent to the robot.",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 8 | "seq": 1, | Configuration field | Sets seq to 1,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 9 | "requested_at": 1791059514393.0679, | Configuration field | Sets requested_at to 1791059514393.0679,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 10 | "started_at": null, | Configuration field | Sets started_at to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 11 | "updated_at": 1791059514393.0679, | Configuration field | Sets updated_at to 1791059514393.0679,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 12 | "finished_at": 1791059514393.0679, | Configuration field | Sets finished_at to 1791059514393.0679,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 13 | "action_id": "mode_damping", | Configuration field | Sets action_id to "mode_damping",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 14 | "label": "Damping", | Configuration field | Sets label to "Damping",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 15 | "category": "posture", | Configuration field | Sets category to "posture",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 16 | "mode": "dry_run", | Configuration field | Sets mode to "dry_run",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 17 | "state": "VALIDATED", | Configuration field | Sets state to "VALIDATED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 18 | "checks": [ | Configuration field | Sets checks to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 19 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 | "name": "T2 support", | Configuration field | Sets name to "T2 support",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 21 | "ok": true, | Configuration field | Sets ok to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 22 | "detail": "T2-supported: dry-run validation only (SDK, ChangeMode(RobotMode::kDamping))", | Configuration field | Sets detail to "T2-supported: dry-run validation only (SDK, ChangeMode(RobotMode::kDamping))",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 23 | "blocking": true | Configuration field | Sets blocking to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 24 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 25 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 26 | "name": "Hazard", | Configuration field | Sets name to "Hazard",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 27 | "ok": null, | Configuration field | Sets ok to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 28 | "detail": "Motors go limp: the robot may fall unless supported", | Configuration field | Sets detail to "Motors go limp: the robot may fall unless supported",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 29 | "blocking": false | Configuration field | Sets blocking to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 30 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 31 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 32 | "name": "Robot link", | Configuration field | Sets name to "Robot link",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 33 | "ok": true, | Configuration field | Sets ok to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 34 | "detail": "MOCK: No robot, simulated status only", | Configuration field | Sets detail to "MOCK: No robot, simulated status only",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 35 | "blocking": false | Configuration field | Sets blocking to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 36 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 37 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 38 | "name": "Robot mode", | Configuration field | Sets name to "Robot mode",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 39 | "ok": null, | Configuration field | Sets ok to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 40 | "detail": "PREPARE (body control PREPARE); mode acceptability is decided by the core action validator", | Configuration field | Sets detail to "PREPARE (body control PREPARE); mode acceptability is decided by the core action validator",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 41 | "blocking": false | Configuration field | Sets blocking to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 42 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 43 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 44 | "name": "Execution path", | Configuration field | Sets name to "Execution path",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 45 | "ok": null, | Configuration field | Sets ok to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 46 | "detail": "Dry run: validated only. Physical execution is disabled by policy: no request reaches the robot.", | Configuration field | Sets detail to "Dry run: validated only. Physical execution is disabled by policy: no request reaches the robot.",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 47 | "blocking": false | Configuration field | Sets blocking to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 48 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 49 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 50 | "source": "MOCK", | Configuration field | Sets source to "MOCK",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 51 | "closure": null, | Configuration field | Sets closure to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 52 | "backend": "validation", | Configuration field | Sets backend to "validation",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 53 | "physical": false, | Configuration field | Sets physical to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 54 | "events": [ | Configuration field | Sets events to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 55 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 56 | "state": "VALIDATED", | Configuration field | Sets state to "VALIDATED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 57 | "at": 1791059514393.0679, | Configuration field | Sets at to 1791059514393.0679,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 58 | "reason": "Validated only. Nothing was sent to the robot." | Configuration field | Sets reason to "Validated only. Nothing was sent to the robot.". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 59 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 60 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 61 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-c78e6d86cfc062"></a>

#### 10.661 Booster_T2/dashboard/frontend/src/test/fixtures/motion_record_rejected.json

- Package and format — · json · test/development. 55 lines.
- Role motion record rejected — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```json
    1  {
    2    "robot_id": "booster_t2",
    3    "command": "motion_request",
    4    "accepted": false,
    5    "execution_mode": "MOCK",
    6    "request_id": "op-dance-1",
    7    "message": "Rejected: Not supported on T2 (SDK 1.7.3).",
    8    "seq": 2,
    9    "requested_at": 1791059514397.9631,
   10    "started_at": null,
   11    "updated_at": 1791059514397.9631,
   12    "finished_at": 1791059514397.9631,
   13    "action_id": "dance",
   14    "label": "Dance (gesture set)",
   15    "category": "builtin",
   16    "mode": "dry_run",
   17    "state": "REJECTED",
   18    "checks": [
   19      {
   20        "name": "T2 support",
   21        "ok": false,
   22        "detail": "Not supported on T2 (SDK 1.7.3) (Section 24, Dance(...))",
   23        "blocking": true
   24      },
   25      {
   26        "name": "Robot link",
   27        "ok": true,
   28        "detail": "MOCK: No robot, simulated status only",
   29        "blocking": false
   30      },
   31      {
   32        "name": "Robot mode",
   33        "ok": null,
   34        "detail": "PREPARE (body control PREPARE); mode acceptability is decided by the core action validator",
   35        "blocking": false
   36      },
   37      {
   38        "name": "Execution path",
   39        "ok": null,
   40        "detail": "Dry run: validated only. Physical execution is disabled by policy: no request reaches the robot.",
   41        "blocking": false
   42      }
   43    ],
   44    "source": "MOCK",
   45    "closure": null,
   46    "backend": "validation",
   47    "physical": false,
   48    "events": [
   49      {
   50        "state": "REJECTED",
   51        "at": 1791059514397.9631,
   52        "reason": "Rejected: Not supported on T2 (SDK 1.7.3)."
   53      }
   54    ]
   55  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 2 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3 | "command": "motion_request", | Configuration field | Sets command to "motion_request",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 4 | "accepted": false, | Configuration field | Sets accepted to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 5 | "execution_mode": "MOCK", | Configuration field | Sets execution_mode to "MOCK",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 6 | "request_id": "op-dance-1", | Configuration field | Sets request_id to "op-dance-1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 7 | "message": "Rejected: Not supported on T2 (SDK 1.7.3).", | Configuration field | Sets message to "Rejected: Not supported on T2 (SDK 1.7.3).",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 8 | "seq": 2, | Configuration field | Sets seq to 2,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 9 | "requested_at": 1791059514397.9631, | Configuration field | Sets requested_at to 1791059514397.9631,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 10 | "started_at": null, | Configuration field | Sets started_at to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 11 | "updated_at": 1791059514397.9631, | Configuration field | Sets updated_at to 1791059514397.9631,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 12 | "finished_at": 1791059514397.9631, | Configuration field | Sets finished_at to 1791059514397.9631,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 13 | "action_id": "dance", | Configuration field | Sets action_id to "dance",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 14 | "label": "Dance (gesture set)", | Configuration field | Sets label to "Dance (gesture set)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 15 | "category": "builtin", | Configuration field | Sets category to "builtin",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 16 | "mode": "dry_run", | Configuration field | Sets mode to "dry_run",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 17 | "state": "REJECTED", | Configuration field | Sets state to "REJECTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 18 | "checks": [ | Configuration field | Sets checks to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 19 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 | "name": "T2 support", | Configuration field | Sets name to "T2 support",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 21 | "ok": false, | Configuration field | Sets ok to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 22 | "detail": "Not supported on T2 (SDK 1.7.3) (Section 24, Dance(...))", | Configuration field | Sets detail to "Not supported on T2 (SDK 1.7.3) (Section 24, Dance(...))",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 23 | "blocking": true | Configuration field | Sets blocking to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 24 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 25 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 26 | "name": "Robot link", | Configuration field | Sets name to "Robot link",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 27 | "ok": true, | Configuration field | Sets ok to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 28 | "detail": "MOCK: No robot, simulated status only", | Configuration field | Sets detail to "MOCK: No robot, simulated status only",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 29 | "blocking": false | Configuration field | Sets blocking to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 30 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 31 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 32 | "name": "Robot mode", | Configuration field | Sets name to "Robot mode",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 33 | "ok": null, | Configuration field | Sets ok to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 34 | "detail": "PREPARE (body control PREPARE); mode acceptability is decided by the core action validator", | Configuration field | Sets detail to "PREPARE (body control PREPARE); mode acceptability is decided by the core action validator",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 35 | "blocking": false | Configuration field | Sets blocking to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 36 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 37 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 38 | "name": "Execution path", | Configuration field | Sets name to "Execution path",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 39 | "ok": null, | Configuration field | Sets ok to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 40 | "detail": "Dry run: validated only. Physical execution is disabled by policy: no request reaches the robot.", | Configuration field | Sets detail to "Dry run: validated only. Physical execution is disabled by policy: no request reaches the robot.",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 41 | "blocking": false | Configuration field | Sets blocking to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 42 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 43 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 44 | "source": "MOCK", | Configuration field | Sets source to "MOCK",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 45 | "closure": null, | Configuration field | Sets closure to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 46 | "backend": "validation", | Configuration field | Sets backend to "validation",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 47 | "physical": false, | Configuration field | Sets physical to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 48 | "events": [ | Configuration field | Sets events to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 49 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 50 | "state": "REJECTED", | Configuration field | Sets state to "REJECTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 51 | "at": 1791059514397.9631, | Configuration field | Sets at to 1791059514397.9631,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 52 | "reason": "Rejected: Not supported on T2 (SDK 1.7.3)." | Configuration field | Sets reason to "Rejected: Not supported on T2 (SDK 1.7.3).". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 53 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 54 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 55 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-8d8b1b83f8836e"></a>

#### 10.662 Booster_T2/dashboard/frontend/src/test/fixtures/motion_status.json

- Package and format — · json · test/development. 171 lines.
- Role motion status — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```json
    1  {
    2    "robot_id": "booster_t2",
    3    "server_time": 1791059514402.0073,
    4    "execution": {
    5      "dry_run": true,
    6      "software_execution": true,
    7      "simulation": true,
    8      "real_adapter": true,
    9      "physical_execution": false,
   10      "cancel": false,
   11      "detail": "Requests go to the Booster action interface. Simulation runs the action lifecycle without the robot. Hardware adapter: no Booster RPC service is configured for this process; physical execution is disabled by policy. Physical execution is disabled by policy. No cancel: the Booster SDK has none."
   12    },
   13    "active": null,
   14    "last": {
   15      "robot_id": "booster_t2",
   16      "command": "motion_request",
   17      "accepted": false,
   18      "execution_mode": "MOCK",
   19      "request_id": "op-dance-1",
   20      "message": "Rejected: Not supported on T2 (SDK 1.7.3).",
   21      "seq": 2,
   22      "requested_at": 1791059514397.9631,
   23      "started_at": null,
   24      "updated_at": 1791059514397.9631,
   25      "finished_at": 1791059514397.9631,
   26      "action_id": "dance",
   27      "label": "Dance (gesture set)",
   28      "category": "builtin",
   29      "mode": "dry_run",
   30      "state": "REJECTED",
   31      "checks": [
   32        {
   33          "name": "T2 support",
   34          "ok": false,
   35          "detail": "Not supported on T2 (SDK 1.7.3) (Section 24, Dance(...))",
   36          "blocking": true
   37        },
   38        {
   39          "name": "Robot link",
   40          "ok": true,
   41          "detail": "MOCK: No robot, simulated status only",
   42          "blocking": false
   43        },
   44        {
   45          "name": "Robot mode",
   46          "ok": null,
   47          "detail": "PREPARE (body control PREPARE); mode acceptability is decided by the core action validator",
   48          "blocking": false
   49        },
   50        {
   51          "name": "Execution path",
   52          "ok": null,
   53          "detail": "Dry run: validated only. Physical execution is disabled by policy: no request reaches the robot.",
   54          "blocking": false
   55        }
   56      ],
   57      "source": "MOCK",
   58      "closure": null,
   59      "backend": "validation",
   60      "physical": false,
   61      "events": [
   62        {
   63          "state": "REJECTED",
   64          "at": 1791059514397.9631,
   65          "reason": "Rejected: Not supported on T2 (SDK 1.7.3)."
   66        }
   67      ]
   68    },
   69    "robot_reported": {
   70      "actions": [],
   71      "received": true,
   72      "stale": false,
   73      "detail": "/robot_states: actions the robot reports running (not requested by the dashboard)"
   74    },
   75    "prerequisites": [],
   76    "physical": {
   77      "robot_id": "booster_t2",
   78      "software_execution_ready": true,
   79      "physical_backend_configured": false,
   80      "hardware_acceptance": "NOT_ACCEPTED",
   81      "physical_policy_enabled": false,
   82      "physical_execution_allowed": false,
   83      "prerequisites": [
   84        {
   85          "key": "supports_physical",
   86          "name": "Robot has a hardware adapter",
   87          "ok": true,
   88          "detail": ""
   89        },
   90        {
   91          "key": "backend_configured",
   92          "name": "Hardware backend configured",
   93          "ok": false,
   94          "detail": "no Booster RPC service is configured for this process; physical execution is disabled by policy"
   95        },
   96        {
   97          "key": "policy_enabled",
   98          "name": "Physical execution policy enabled",
   99          "ok": false,
  100          "detail": ""
  101        },
  102        {
  103          "key": "target_active",
  104          "name": "Robot is the active robot",
  105          "ok": true,
  106          "detail": ""
  107        },
  108        {
  109          "key": "not_switching",
  110          "name": "No robot switch in progress",
  111          "ok": true,
  112          "detail": ""
  113        },
  114        {
  115          "key": "runtime_ready",
  116          "name": "Runtime running",
  117          "ok": true,
  118          "detail": ""
  119        },
  120        {
  121          "key": "link_connected",
  122          "name": "Command path connected",
  123          "ok": true,
  124          "detail": ""
  125        },
  126        {
  127          "key": "telemetry_fresh",
  128          "name": "Telemetry fresh",
  129          "ok": true,
  130          "detail": ""
  131        },
  132        {
  133          "key": "capability_available",
  134          "name": "Motions capability available",
  135          "ok": true,
  136          "detail": ""
  137        },
  138        {
  139          "key": "robot_prerequisites_met",
  140          "name": "Robot-specific prerequisites met",
  141          "ok": false,
  142          "detail": ""
  143        },
  144        {
  145          "key": "hardware_accepted",
  146          "name": "Hardware acceptance complete",
  147          "ok": false,
  148          "detail": "hardware acceptance NOT_ACCEPTED"
  149        },
  150        {
  151          "key": "action_interface",
  152          "name": "Booster action interface loaded",
  153          "ok": true,
  154          "detail": ""
  155        },
  156        {
  157          "key": "port_physical_gate",
  158          "name": "Booster action port physical switch",
  159          "ok": false,
  160          "detail": "The port is built with physical execution off"
  161        }
  162      ],
  163      "reasons": [
  164        "backend_configured",
  165        "policy_enabled",
  166        "robot_prerequisites_met",
  167        "hardware_accepted"
  168      ],
  169      "detail": "Physical execution disabled: hardware backend configured, physical execution policy enabled, robot-specific prerequisites met, hardware acceptance complete"
  170    }
  171  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 2 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3 | "server_time": 1791059514402.0073, | Configuration field | Sets server_time to 1791059514402.0073,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 4 | "execution": { | Configuration field | Sets execution to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 5 | "dry_run": true, | Configuration field | Sets dry_run to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 6 | "software_execution": true, | Configuration field | Sets software_execution to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 7 | "simulation": true, | Configuration field | Sets simulation to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 8 | "real_adapter": true, | Configuration field | Sets real_adapter to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 9 | "physical_execution": false, | Configuration field | Sets physical_execution to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 10 | "cancel": false, | Configuration field | Sets cancel to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 11 | "detail": "Requests go to the Booster action interface. Simulation runs the action lifecycle without the robot. Hardware adapter: no Booster RPC service is configured for this process; physical execution is disabled by policy. Physical execution is disabled by policy. No cancel: the Booster SDK has none." | Configuration field | Sets detail to "Requests go to the Booster action interface. Simulation runs the action lifecycle without the robot. Hardware adapter: no Booster RPC serv…. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 12 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 | "active": null, | Configuration field | Sets active to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 14 | "last": { | Configuration field | Sets last to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 15 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 16 | "command": "motion_request", | Configuration field | Sets command to "motion_request",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 17 | "accepted": false, | Configuration field | Sets accepted to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 18 | "execution_mode": "MOCK", | Configuration field | Sets execution_mode to "MOCK",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 19 | "request_id": "op-dance-1", | Configuration field | Sets request_id to "op-dance-1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 20 | "message": "Rejected: Not supported on T2 (SDK 1.7.3).", | Configuration field | Sets message to "Rejected: Not supported on T2 (SDK 1.7.3).",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 21 | "seq": 2, | Configuration field | Sets seq to 2,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 22 | "requested_at": 1791059514397.9631, | Configuration field | Sets requested_at to 1791059514397.9631,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 23 | "started_at": null, | Configuration field | Sets started_at to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 24 | "updated_at": 1791059514397.9631, | Configuration field | Sets updated_at to 1791059514397.9631,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 25 | "finished_at": 1791059514397.9631, | Configuration field | Sets finished_at to 1791059514397.9631,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 26 | "action_id": "dance", | Configuration field | Sets action_id to "dance",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 27 | "label": "Dance (gesture set)", | Configuration field | Sets label to "Dance (gesture set)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 28 | "category": "builtin", | Configuration field | Sets category to "builtin",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 29 | "mode": "dry_run", | Configuration field | Sets mode to "dry_run",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 30 | "state": "REJECTED", | Configuration field | Sets state to "REJECTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 31 | "checks": [ | Configuration field | Sets checks to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 32 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 33 | "name": "T2 support", | Configuration field | Sets name to "T2 support",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 34 | "ok": false, | Configuration field | Sets ok to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 35 | "detail": "Not supported on T2 (SDK 1.7.3) (Section 24, Dance(...))", | Configuration field | Sets detail to "Not supported on T2 (SDK 1.7.3) (Section 24, Dance(...))",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 36 | "blocking": true | Configuration field | Sets blocking to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 37 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 38 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 39 | "name": "Robot link", | Configuration field | Sets name to "Robot link",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 40 | "ok": true, | Configuration field | Sets ok to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 41 | "detail": "MOCK: No robot, simulated status only", | Configuration field | Sets detail to "MOCK: No robot, simulated status only",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 42 | "blocking": false | Configuration field | Sets blocking to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 43 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 44 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 45 | "name": "Robot mode", | Configuration field | Sets name to "Robot mode",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 46 | "ok": null, | Configuration field | Sets ok to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 47 | "detail": "PREPARE (body control PREPARE); mode acceptability is decided by the core action validator", | Configuration field | Sets detail to "PREPARE (body control PREPARE); mode acceptability is decided by the core action validator",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 48 | "blocking": false | Configuration field | Sets blocking to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 49 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 50 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 51 | "name": "Execution path", | Configuration field | Sets name to "Execution path",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 52 | "ok": null, | Configuration field | Sets ok to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 53 | "detail": "Dry run: validated only. Physical execution is disabled by policy: no request reaches the robot.", | Configuration field | Sets detail to "Dry run: validated only. Physical execution is disabled by policy: no request reaches the robot.",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 54 | "blocking": false | Configuration field | Sets blocking to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 55 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 56 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 57 | "source": "MOCK", | Configuration field | Sets source to "MOCK",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 58 | "closure": null, | Configuration field | Sets closure to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 59 | "backend": "validation", | Configuration field | Sets backend to "validation",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 60 | "physical": false, | Configuration field | Sets physical to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 61 | "events": [ | Configuration field | Sets events to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 62 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 63 | "state": "REJECTED", | Configuration field | Sets state to "REJECTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 64 | "at": 1791059514397.9631, | Configuration field | Sets at to 1791059514397.9631,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 65 | "reason": "Rejected: Not supported on T2 (SDK 1.7.3)." | Configuration field | Sets reason to "Rejected: Not supported on T2 (SDK 1.7.3).". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 66 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 67 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 68 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 69 | "robot_reported": { | Configuration field | Sets robot_reported to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 70 | "actions": [], | Configuration field | Sets actions to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 71 | "received": true, | Configuration field | Sets received to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 72 | "stale": false, | Configuration field | Sets stale to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 73 | "detail": "/robot_states: actions the robot reports running (not requested by the dashboard)" | Configuration field | Sets detail to "/robot_states: actions the robot reports running (not requested by the dashboard)". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 74 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 75 | "prerequisites": [], | Configuration field | Sets prerequisites to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 76 | "physical": { | Configuration field | Sets physical to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 77 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 78 | "software_execution_ready": true, | Configuration field | Sets software_execution_ready to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 79 | "physical_backend_configured": false, | Configuration field | Sets physical_backend_configured to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 80 | "hardware_acceptance": "NOT_ACCEPTED", | Configuration field | Sets hardware_acceptance to "NOT_ACCEPTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 81 | "physical_policy_enabled": false, | Configuration field | Sets physical_policy_enabled to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 82 | "physical_execution_allowed": false, | Configuration field | Sets physical_execution_allowed to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 83 | "prerequisites": [ | Configuration field | Sets prerequisites to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 84 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 85 | "key": "supports_physical", | Configuration field | Sets key to "supports_physical",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 86 | "name": "Robot has a hardware adapter", | Configuration field | Sets name to "Robot has a hardware adapter",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 87 | "ok": true, | Configuration field | Sets ok to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 88 | "detail": "" | Configuration field | Sets detail to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 89 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 90 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 91 | "key": "backend_configured", | Configuration field | Sets key to "backend_configured",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 92 | "name": "Hardware backend configured", | Configuration field | Sets name to "Hardware backend configured",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 93 | "ok": false, | Configuration field | Sets ok to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 94 | "detail": "no Booster RPC service is configured for this process; physical execution is disabled by policy" | Configuration field | Sets detail to "no Booster RPC service is configured for this process; physical execution is disabled by policy". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 95 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 96 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 97 | "key": "policy_enabled", | Configuration field | Sets key to "policy_enabled",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 98 | "name": "Physical execution policy enabled", | Configuration field | Sets name to "Physical execution policy enabled",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 99 | "ok": false, | Configuration field | Sets ok to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 100 | "detail": "" | Configuration field | Sets detail to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 101 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 102 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 103 | "key": "target_active", | Configuration field | Sets key to "target_active",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 104 | "name": "Robot is the active robot", | Configuration field | Sets name to "Robot is the active robot",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 105 | "ok": true, | Configuration field | Sets ok to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 106 | "detail": "" | Configuration field | Sets detail to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 107 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 108 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 109 | "key": "not_switching", | Configuration field | Sets key to "not_switching",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 110 | "name": "No robot switch in progress", | Configuration field | Sets name to "No robot switch in progress",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 111 | "ok": true, | Configuration field | Sets ok to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 112 | "detail": "" | Configuration field | Sets detail to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 113 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 114 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 115 | "key": "runtime_ready", | Configuration field | Sets key to "runtime_ready",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 116 | "name": "Runtime running", | Configuration field | Sets name to "Runtime running",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 117 | "ok": true, | Configuration field | Sets ok to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 118 | "detail": "" | Configuration field | Sets detail to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 119 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 120 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 121 | "key": "link_connected", | Configuration field | Sets key to "link_connected",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 122 | "name": "Command path connected", | Configuration field | Sets name to "Command path connected",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 123 | "ok": true, | Configuration field | Sets ok to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 124 | "detail": "" | Configuration field | Sets detail to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 125 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 126 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 127 | "key": "telemetry_fresh", | Configuration field | Sets key to "telemetry_fresh",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 128 | "name": "Telemetry fresh", | Configuration field | Sets name to "Telemetry fresh",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 129 | "ok": true, | Configuration field | Sets ok to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 130 | "detail": "" | Configuration field | Sets detail to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 131 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 132 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 133 | "key": "capability_available", | Configuration field | Sets key to "capability_available",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 134 | "name": "Motions capability available", | Configuration field | Sets name to "Motions capability available",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 135 | "ok": true, | Configuration field | Sets ok to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 136 | "detail": "" | Configuration field | Sets detail to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 137 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 138 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 139 | "key": "robot_prerequisites_met", | Configuration field | Sets key to "robot_prerequisites_met",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 140 | "name": "Robot-specific prerequisites met", | Configuration field | Sets name to "Robot-specific prerequisites met",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 141 | "ok": false, | Configuration field | Sets ok to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 142 | "detail": "" | Configuration field | Sets detail to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 143 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 144 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 145 | "key": "hardware_accepted", | Configuration field | Sets key to "hardware_accepted",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 146 | "name": "Hardware acceptance complete", | Configuration field | Sets name to "Hardware acceptance complete",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 147 | "ok": false, | Configuration field | Sets ok to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 148 | "detail": "hardware acceptance NOT_ACCEPTED" | Configuration field | Sets detail to "hardware acceptance NOT_ACCEPTED". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 149 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 150 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 151 | "key": "action_interface", | Configuration field | Sets key to "action_interface",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 152 | "name": "Booster action interface loaded", | Configuration field | Sets name to "Booster action interface loaded",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 153 | "ok": true, | Configuration field | Sets ok to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 154 | "detail": "" | Configuration field | Sets detail to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 155 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 156 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 157 | "key": "port_physical_gate", | Configuration field | Sets key to "port_physical_gate",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 158 | "name": "Booster action port physical switch", | Configuration field | Sets name to "Booster action port physical switch",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 159 | "ok": false, | Configuration field | Sets ok to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 160 | "detail": "The port is built with physical execution off" | Configuration field | Sets detail to "The port is built with physical execution off". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 161 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 162 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 163 | "reasons": [ | Configuration field | Sets reasons to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 164 | "backend_configured", | Statement / continuation | Contributes "backend_configured", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 165 | "policy_enabled", | Statement / continuation | Contributes "policy_enabled", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 166 | "robot_prerequisites_met", | Statement / continuation | Contributes "robot_prerequisites_met", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 167 | "hardware_accepted" | Statement / continuation | Contributes "hardware_accepted" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 168 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 169 | "detail": "Physical execution disabled: hardware backend configured, physical execution policy enabled, robot-specific prerequisites met, hardware acceptance complete" | Configuration field | Sets detail to "Physical execution disabled: hardware backend configured, physical execution policy enabled, robot-specific prerequisites met, hardware ac…. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 170 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 171 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-f44e70b893808b"></a>

#### 10.663 Booster_T2/dashboard/frontend/src/test/fixtures/motion_status_completed.json

- Package and format — · json · test/development. 176 lines.
- Role motion status completed — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```json
    1  {
    2    "robot_id": "booster_t2",
    3    "server_time": 1791059514418.5593,
    4    "execution": {
    5      "dry_run": true,
    6      "software_execution": true,
    7      "simulation": true,
    8      "real_adapter": true,
    9      "physical_execution": false,
   10      "cancel": false,
   11      "detail": "Requests go to the Booster action interface. Simulation runs the action lifecycle without the robot. Hardware adapter: no Booster RPC service is configured for this process; physical execution is disabled by policy. Physical execution is disabled by policy. No cancel: the Booster SDK has none."
   12    },
   13    "active": null,
   14    "last": {
   15      "robot_id": "booster_t2",
   16      "command": "motion_request",
   17      "accepted": true,
   18      "execution_mode": "MOCK",
   19      "request_id": "sim-wave-1",
   20      "message": "simulated Wave Hand completed",
   21      "seq": 3,
   22      "requested_at": 1790000000000.0,
   23      "started_at": 1790000000000.0,
   24      "updated_at": 1790000004000.0,
   25      "finished_at": 1790000004000.0,
   26      "action_id": "wave_hand",
   27      "label": "Wave Hand",
   28      "category": "builtin",
   29      "mode": "simulate",
   30      "state": "COMPLETED",
   31      "checks": [
   32        {
   33          "name": "T2 support",
   34          "ok": true,
   35          "detail": "T2-supported: dry-run validation only (Section 20, WaveHand())",
   36          "blocking": true
   37        },
   38        {
   39          "name": "Robot link",
   40          "ok": true,
   41          "detail": "MOCK: No robot, simulated status only",
   42          "blocking": false
   43        },
   44        {
   45          "name": "Robot mode",
   46          "ok": null,
   47          "detail": "PREPARE (body control PREPARE); mode acceptability is decided by the core action validator",
   48          "blocking": false
   49        },
   50        {
   51          "name": "Execution path",
   52          "ok": null,
   53          "detail": "Simulation through the Booster action interface: nothing reaches the robot",
   54          "blocking": false
   55        }
   56      ],
   57      "source": "MOCK",
   58      "closure": null,
   59      "backend": "simulation",
   60      "physical": false,
   61      "events": [
   62        {
   63          "state": "RUNNING",
   64          "at": 1790000000000.0,
   65          "reason": "simulated Wave Hand running"
   66        },
   67        {
   68          "state": "COMPLETED",
   69          "at": 1790000004000.0,
   70          "reason": "simulated Wave Hand completed"
   71        }
   72      ]
   73    },
   74    "robot_reported": {
   75      "actions": [],
   76      "received": true,
   77      "stale": false,
   78      "detail": "/robot_states: actions the robot reports running (not requested by the dashboard)"
   79    },
   80    "prerequisites": [],
   81    "physical": {
   82      "robot_id": "booster_t2",
   83      "software_execution_ready": true,
   84      "physical_backend_configured": false,
   85      "hardware_acceptance": "NOT_ACCEPTED",
   86      "physical_policy_enabled": false,
   87      "physical_execution_allowed": false,
   88      "prerequisites": [
   89        {
   90          "key": "supports_physical",
   91          "name": "Robot has a hardware adapter",
   92          "ok": true,
   93          "detail": ""
   94        },
   95        {
   96          "key": "backend_configured",
   97          "name": "Hardware backend configured",
   98          "ok": false,
   99          "detail": "no Booster RPC service is configured for this process; physical execution is disabled by policy"
  100        },
  101        {
  102          "key": "policy_enabled",
  103          "name": "Physical execution policy enabled",
  104          "ok": false,
  105          "detail": ""
  106        },
  107        {
  108          "key": "target_active",
  109          "name": "Robot is the active robot",
  110          "ok": true,
  111          "detail": ""
  112        },
  113        {
  114          "key": "not_switching",
  115          "name": "No robot switch in progress",
  116          "ok": true,
  117          "detail": ""
  118        },
  119        {
  120          "key": "runtime_ready",
  121          "name": "Runtime running",
  122          "ok": true,
  123          "detail": ""
  124        },
  125        {
  126          "key": "link_connected",
  127          "name": "Command path connected",
  128          "ok": true,
  129          "detail": ""
  130        },
  131        {
  132          "key": "telemetry_fresh",
  133          "name": "Telemetry fresh",
  134          "ok": true,
  135          "detail": ""
  136        },
  137        {
  138          "key": "capability_available",
  139          "name": "Motions capability available",
  140          "ok": true,
  141          "detail": ""
  142        },
  143        {
  144          "key": "robot_prerequisites_met",
  145          "name": "Robot-specific prerequisites met",
  146          "ok": false,
  147          "detail": ""
  148        },
  149        {
  150          "key": "hardware_accepted",
  151          "name": "Hardware acceptance complete",
  152          "ok": false,
  153          "detail": "hardware acceptance NOT_ACCEPTED"
  154        },
  155        {
  156          "key": "action_interface",
  157          "name": "Booster action interface loaded",
  158          "ok": true,
  159          "detail": ""
  160        },
  161        {
  162          "key": "port_physical_gate",
  163          "name": "Booster action port physical switch",
  164          "ok": false,
  165          "detail": "The port is built with physical execution off"
  166        }
  167      ],
  168      "reasons": [
  169        "backend_configured",
  170        "policy_enabled",
  171        "robot_prerequisites_met",
  172        "hardware_accepted"
  173      ],
  174      "detail": "Physical execution disabled: hardware backend configured, physical execution policy enabled, robot-specific prerequisites met, hardware acceptance complete"
  175    }
  176  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 2 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3 | "server_time": 1791059514418.5593, | Configuration field | Sets server_time to 1791059514418.5593,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 4 | "execution": { | Configuration field | Sets execution to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 5 | "dry_run": true, | Configuration field | Sets dry_run to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 6 | "software_execution": true, | Configuration field | Sets software_execution to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 7 | "simulation": true, | Configuration field | Sets simulation to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 8 | "real_adapter": true, | Configuration field | Sets real_adapter to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 9 | "physical_execution": false, | Configuration field | Sets physical_execution to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 10 | "cancel": false, | Configuration field | Sets cancel to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 11 | "detail": "Requests go to the Booster action interface. Simulation runs the action lifecycle without the robot. Hardware adapter: no Booster RPC service is configured for this process; physical execution is disabled by policy. Physical execution is disabled by policy. No cancel: the Booster SDK has none." | Configuration field | Sets detail to "Requests go to the Booster action interface. Simulation runs the action lifecycle without the robot. Hardware adapter: no Booster RPC serv…. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 12 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 | "active": null, | Configuration field | Sets active to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 14 | "last": { | Configuration field | Sets last to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 15 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 16 | "command": "motion_request", | Configuration field | Sets command to "motion_request",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 17 | "accepted": true, | Configuration field | Sets accepted to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 18 | "execution_mode": "MOCK", | Configuration field | Sets execution_mode to "MOCK",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 19 | "request_id": "sim-wave-1", | Configuration field | Sets request_id to "sim-wave-1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 20 | "message": "simulated Wave Hand completed", | Configuration field | Sets message to "simulated Wave Hand completed",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 21 | "seq": 3, | Configuration field | Sets seq to 3,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 22 | "requested_at": 1790000000000.0, | Configuration field | Sets requested_at to 1790000000000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 23 | "started_at": 1790000000000.0, | Configuration field | Sets started_at to 1790000000000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 24 | "updated_at": 1790000004000.0, | Configuration field | Sets updated_at to 1790000004000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 25 | "finished_at": 1790000004000.0, | Configuration field | Sets finished_at to 1790000004000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 26 | "action_id": "wave_hand", | Configuration field | Sets action_id to "wave_hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 27 | "label": "Wave Hand", | Configuration field | Sets label to "Wave Hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 28 | "category": "builtin", | Configuration field | Sets category to "builtin",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 29 | "mode": "simulate", | Configuration field | Sets mode to "simulate",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 30 | "state": "COMPLETED", | Configuration field | Sets state to "COMPLETED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 31 | "checks": [ | Configuration field | Sets checks to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 32 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 33 | "name": "T2 support", | Configuration field | Sets name to "T2 support",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 34 | "ok": true, | Configuration field | Sets ok to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 35 | "detail": "T2-supported: dry-run validation only (Section 20, WaveHand())", | Configuration field | Sets detail to "T2-supported: dry-run validation only (Section 20, WaveHand())",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 36 | "blocking": true | Configuration field | Sets blocking to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 37 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 38 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 39 | "name": "Robot link", | Configuration field | Sets name to "Robot link",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 40 | "ok": true, | Configuration field | Sets ok to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 41 | "detail": "MOCK: No robot, simulated status only", | Configuration field | Sets detail to "MOCK: No robot, simulated status only",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 42 | "blocking": false | Configuration field | Sets blocking to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 43 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 44 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 45 | "name": "Robot mode", | Configuration field | Sets name to "Robot mode",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 46 | "ok": null, | Configuration field | Sets ok to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 47 | "detail": "PREPARE (body control PREPARE); mode acceptability is decided by the core action validator", | Configuration field | Sets detail to "PREPARE (body control PREPARE); mode acceptability is decided by the core action validator",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 48 | "blocking": false | Configuration field | Sets blocking to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 49 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 50 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 51 | "name": "Execution path", | Configuration field | Sets name to "Execution path",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 52 | "ok": null, | Configuration field | Sets ok to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 53 | "detail": "Simulation through the Booster action interface: nothing reaches the robot", | Configuration field | Sets detail to "Simulation through the Booster action interface: nothing reaches the robot",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 54 | "blocking": false | Configuration field | Sets blocking to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 55 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 56 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 57 | "source": "MOCK", | Configuration field | Sets source to "MOCK",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 58 | "closure": null, | Configuration field | Sets closure to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 59 | "backend": "simulation", | Configuration field | Sets backend to "simulation",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 60 | "physical": false, | Configuration field | Sets physical to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 61 | "events": [ | Configuration field | Sets events to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 62 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 63 | "state": "RUNNING", | Configuration field | Sets state to "RUNNING",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 64 | "at": 1790000000000.0, | Configuration field | Sets at to 1790000000000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 65 | "reason": "simulated Wave Hand running" | Configuration field | Sets reason to "simulated Wave Hand running". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 66 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 67 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 68 | "state": "COMPLETED", | Configuration field | Sets state to "COMPLETED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 69 | "at": 1790000004000.0, | Configuration field | Sets at to 1790000004000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 70 | "reason": "simulated Wave Hand completed" | Configuration field | Sets reason to "simulated Wave Hand completed". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 71 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 72 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 73 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 74 | "robot_reported": { | Configuration field | Sets robot_reported to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 75 | "actions": [], | Configuration field | Sets actions to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 76 | "received": true, | Configuration field | Sets received to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 77 | "stale": false, | Configuration field | Sets stale to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 78 | "detail": "/robot_states: actions the robot reports running (not requested by the dashboard)" | Configuration field | Sets detail to "/robot_states: actions the robot reports running (not requested by the dashboard)". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 79 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 80 | "prerequisites": [], | Configuration field | Sets prerequisites to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 81 | "physical": { | Configuration field | Sets physical to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 82 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 83 | "software_execution_ready": true, | Configuration field | Sets software_execution_ready to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 84 | "physical_backend_configured": false, | Configuration field | Sets physical_backend_configured to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 85 | "hardware_acceptance": "NOT_ACCEPTED", | Configuration field | Sets hardware_acceptance to "NOT_ACCEPTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 86 | "physical_policy_enabled": false, | Configuration field | Sets physical_policy_enabled to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 87 | "physical_execution_allowed": false, | Configuration field | Sets physical_execution_allowed to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 88 | "prerequisites": [ | Configuration field | Sets prerequisites to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 89 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 90 | "key": "supports_physical", | Configuration field | Sets key to "supports_physical",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 91 | "name": "Robot has a hardware adapter", | Configuration field | Sets name to "Robot has a hardware adapter",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 92 | "ok": true, | Configuration field | Sets ok to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 93 | "detail": "" | Configuration field | Sets detail to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 94 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 95 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 96 | "key": "backend_configured", | Configuration field | Sets key to "backend_configured",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 97 | "name": "Hardware backend configured", | Configuration field | Sets name to "Hardware backend configured",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 98 | "ok": false, | Configuration field | Sets ok to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 99 | "detail": "no Booster RPC service is configured for this process; physical execution is disabled by policy" | Configuration field | Sets detail to "no Booster RPC service is configured for this process; physical execution is disabled by policy". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 100 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 101 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 102 | "key": "policy_enabled", | Configuration field | Sets key to "policy_enabled",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 103 | "name": "Physical execution policy enabled", | Configuration field | Sets name to "Physical execution policy enabled",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 104 | "ok": false, | Configuration field | Sets ok to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 105 | "detail": "" | Configuration field | Sets detail to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 106 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 107 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 108 | "key": "target_active", | Configuration field | Sets key to "target_active",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 109 | "name": "Robot is the active robot", | Configuration field | Sets name to "Robot is the active robot",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 110 | "ok": true, | Configuration field | Sets ok to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 111 | "detail": "" | Configuration field | Sets detail to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 112 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 113 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 114 | "key": "not_switching", | Configuration field | Sets key to "not_switching",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 115 | "name": "No robot switch in progress", | Configuration field | Sets name to "No robot switch in progress",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 116 | "ok": true, | Configuration field | Sets ok to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 117 | "detail": "" | Configuration field | Sets detail to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 118 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 119 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 120 | "key": "runtime_ready", | Configuration field | Sets key to "runtime_ready",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 121 | "name": "Runtime running", | Configuration field | Sets name to "Runtime running",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 122 | "ok": true, | Configuration field | Sets ok to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 123 | "detail": "" | Configuration field | Sets detail to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 124 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 125 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 126 | "key": "link_connected", | Configuration field | Sets key to "link_connected",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 127 | "name": "Command path connected", | Configuration field | Sets name to "Command path connected",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 128 | "ok": true, | Configuration field | Sets ok to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 129 | "detail": "" | Configuration field | Sets detail to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 130 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 131 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 132 | "key": "telemetry_fresh", | Configuration field | Sets key to "telemetry_fresh",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 133 | "name": "Telemetry fresh", | Configuration field | Sets name to "Telemetry fresh",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 134 | "ok": true, | Configuration field | Sets ok to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 135 | "detail": "" | Configuration field | Sets detail to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 136 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 137 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 138 | "key": "capability_available", | Configuration field | Sets key to "capability_available",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 139 | "name": "Motions capability available", | Configuration field | Sets name to "Motions capability available",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 140 | "ok": true, | Configuration field | Sets ok to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 141 | "detail": "" | Configuration field | Sets detail to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 142 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 143 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 144 | "key": "robot_prerequisites_met", | Configuration field | Sets key to "robot_prerequisites_met",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 145 | "name": "Robot-specific prerequisites met", | Configuration field | Sets name to "Robot-specific prerequisites met",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 146 | "ok": false, | Configuration field | Sets ok to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 147 | "detail": "" | Configuration field | Sets detail to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 148 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 149 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 150 | "key": "hardware_accepted", | Configuration field | Sets key to "hardware_accepted",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 151 | "name": "Hardware acceptance complete", | Configuration field | Sets name to "Hardware acceptance complete",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 152 | "ok": false, | Configuration field | Sets ok to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 153 | "detail": "hardware acceptance NOT_ACCEPTED" | Configuration field | Sets detail to "hardware acceptance NOT_ACCEPTED". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 154 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 155 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 156 | "key": "action_interface", | Configuration field | Sets key to "action_interface",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 157 | "name": "Booster action interface loaded", | Configuration field | Sets name to "Booster action interface loaded",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 158 | "ok": true, | Configuration field | Sets ok to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 159 | "detail": "" | Configuration field | Sets detail to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 160 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 161 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 162 | "key": "port_physical_gate", | Configuration field | Sets key to "port_physical_gate",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 163 | "name": "Booster action port physical switch", | Configuration field | Sets name to "Booster action port physical switch",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 164 | "ok": false, | Configuration field | Sets ok to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 165 | "detail": "The port is built with physical execution off" | Configuration field | Sets detail to "The port is built with physical execution off". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 166 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 167 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 168 | "reasons": [ | Configuration field | Sets reasons to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 169 | "backend_configured", | Statement / continuation | Contributes "backend_configured", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 170 | "policy_enabled", | Statement / continuation | Contributes "policy_enabled", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 171 | "robot_prerequisites_met", | Statement / continuation | Contributes "robot_prerequisites_met", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 172 | "hardware_accepted" | Statement / continuation | Contributes "hardware_accepted" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 173 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 174 | "detail": "Physical execution disabled: hardware backend configured, physical execution policy enabled, robot-specific prerequisites met, hardware acceptance complete" | Configuration field | Sets detail to "Physical execution disabled: hardware backend configured, physical execution policy enabled, robot-specific prerequisites met, hardware ac…. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 175 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 176 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-66ec14d634faa6"></a>

#### 10.664 Booster_T2/dashboard/frontend/src/test/fixtures/motion_status_running.json

- Package and format — · json · test/development. 225 lines.
- Role motion status running — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```json
    1  {
    2    "robot_id": "booster_t2",
    3    "server_time": 1791059514411.12,
    4    "execution": {
    5      "dry_run": true,
    6      "software_execution": true,
    7      "simulation": true,
    8      "real_adapter": true,
    9      "physical_execution": false,
   10      "cancel": false,
   11      "detail": "Requests go to the Booster action interface. Simulation runs the action lifecycle without the robot. Hardware adapter: no Booster RPC service is configured for this process; physical execution is disabled by policy. Physical execution is disabled by policy. No cancel: the Booster SDK has none."
   12    },
   13    "active": {
   14      "robot_id": "booster_t2",
   15      "command": "motion_request",
   16      "accepted": true,
   17      "execution_mode": "MOCK",
   18      "request_id": "sim-wave-1",
   19      "message": "simulated Wave Hand running",
   20      "seq": 3,
   21      "requested_at": 1790000000000.0,
   22      "started_at": 1790000000000.0,
   23      "updated_at": 1790000000000.0,
   24      "finished_at": null,
   25      "action_id": "wave_hand",
   26      "label": "Wave Hand",
   27      "category": "builtin",
   28      "mode": "simulate",
   29      "state": "RUNNING",
   30      "checks": [
   31        {
   32          "name": "T2 support",
   33          "ok": true,
   34          "detail": "T2-supported: dry-run validation only (Section 20, WaveHand())",
   35          "blocking": true
   36        },
   37        {
   38          "name": "Robot link",
   39          "ok": true,
   40          "detail": "MOCK: No robot, simulated status only",
   41          "blocking": false
   42        },
   43        {
   44          "name": "Robot mode",
   45          "ok": null,
   46          "detail": "PREPARE (body control PREPARE); mode acceptability is decided by the core action validator",
   47          "blocking": false
   48        },
   49        {
   50          "name": "Execution path",
   51          "ok": null,
   52          "detail": "Simulation through the Booster action interface: nothing reaches the robot",
   53          "blocking": false
   54        }
   55      ],
   56      "source": "MOCK",
   57      "closure": null,
   58      "backend": "simulation",
   59      "physical": false,
   60      "events": [
   61        {
   62          "state": "RUNNING",
   63          "at": 1790000000000.0,
   64          "reason": "simulated Wave Hand running"
   65        }
   66      ]
   67    },
   68    "last": {
   69      "robot_id": "booster_t2",
   70      "command": "motion_request",
   71      "accepted": true,
   72      "execution_mode": "MOCK",
   73      "request_id": "sim-wave-1",
   74      "message": "simulated Wave Hand running",
   75      "seq": 3,
   76      "requested_at": 1790000000000.0,
   77      "started_at": 1790000000000.0,
   78      "updated_at": 1790000000000.0,
   79      "finished_at": null,
   80      "action_id": "wave_hand",
   81      "label": "Wave Hand",
   82      "category": "builtin",
   83      "mode": "simulate",
   84      "state": "RUNNING",
   85      "checks": [
   86        {
   87          "name": "T2 support",
   88          "ok": true,
   89          "detail": "T2-supported: dry-run validation only (Section 20, WaveHand())",
   90          "blocking": true
   91        },
   92        {
   93          "name": "Robot link",
   94          "ok": true,
   95          "detail": "MOCK: No robot, simulated status only",
   96          "blocking": false
   97        },
   98        {
   99          "name": "Robot mode",
  100          "ok": null,
  101          "detail": "PREPARE (body control PREPARE); mode acceptability is decided by the core action validator",
  102          "blocking": false
  103        },
  104        {
  105          "name": "Execution path",
  106          "ok": null,
  107          "detail": "Simulation through the Booster action interface: nothing reaches the robot",
  108          "blocking": false
  109        }
  110      ],
  111      "source": "MOCK",
  112      "closure": null,
  113      "backend": "simulation",
  114      "physical": false,
  115      "events": [
  116        {
  117          "state": "RUNNING",
  118          "at": 1790000000000.0,
  119          "reason": "simulated Wave Hand running"
  120        }
  121      ]
  122    },
  123    "robot_reported": {
  124      "actions": [],
  125      "received": true,
  126      "stale": false,
  127      "detail": "/robot_states: actions the robot reports running (not requested by the dashboard)"
  128    },
  129    "prerequisites": [],
  130    "physical": {
  131      "robot_id": "booster_t2",
  132      "software_execution_ready": true,
  133      "physical_backend_configured": false,
  134      "hardware_acceptance": "NOT_ACCEPTED",
  135      "physical_policy_enabled": false,
  136      "physical_execution_allowed": false,
  137      "prerequisites": [
  138        {
  139          "key": "supports_physical",
  140          "name": "Robot has a hardware adapter",
  141          "ok": true,
  142          "detail": ""
  143        },
  144        {
  145          "key": "backend_configured",
  146          "name": "Hardware backend configured",
  147          "ok": false,
  148          "detail": "no Booster RPC service is configured for this process; physical execution is disabled by policy"
  149        },
  150        {
  151          "key": "policy_enabled",
  152          "name": "Physical execution policy enabled",
  153          "ok": false,
  154          "detail": ""
  155        },
  156        {
  157          "key": "target_active",
  158          "name": "Robot is the active robot",
  159          "ok": true,
  160          "detail": ""
  161        },
  162        {
  163          "key": "not_switching",
  164          "name": "No robot switch in progress",
  165          "ok": true,
  166          "detail": ""
  167        },
  168        {
  169          "key": "runtime_ready",
  170          "name": "Runtime running",
  171          "ok": true,
  172          "detail": ""
  173        },
  174        {
  175          "key": "link_connected",
  176          "name": "Command path connected",
  177          "ok": true,
  178          "detail": ""
  179        },
  180        {
  181          "key": "telemetry_fresh",
  182          "name": "Telemetry fresh",
  183          "ok": true,
  184          "detail": ""
  185        },
  186        {
  187          "key": "capability_available",
  188          "name": "Motions capability available",
  189          "ok": true,
  190          "detail": ""
  191        },
  192        {
  193          "key": "robot_prerequisites_met",
  194          "name": "Robot-specific prerequisites met",
  195          "ok": false,
  196          "detail": ""
  197        },
  198        {
  199          "key": "hardware_accepted",
  200          "name": "Hardware acceptance complete",
  201          "ok": false,
  202          "detail": "hardware acceptance NOT_ACCEPTED"
  203        },
  204        {
  205          "key": "action_interface",
  206          "name": "Booster action interface loaded",
  207          "ok": true,
  208          "detail": ""
  209        },
  210        {
  211          "key": "port_physical_gate",
  212          "name": "Booster action port physical switch",
  213          "ok": false,
  214          "detail": "The port is built with physical execution off"
  215        }
  216      ],
  217      "reasons": [
  218        "backend_configured",
  219        "policy_enabled",
  220        "robot_prerequisites_met",
  221        "hardware_accepted"
  222      ],
  223      "detail": "Physical execution disabled: hardware backend configured, physical execution policy enabled, robot-specific prerequisites met, hardware acceptance complete"
  224    }
  225  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 2 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3 | "server_time": 1791059514411.12, | Configuration field | Sets server_time to 1791059514411.12,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 4 | "execution": { | Configuration field | Sets execution to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 5 | "dry_run": true, | Configuration field | Sets dry_run to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 6 | "software_execution": true, | Configuration field | Sets software_execution to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 7 | "simulation": true, | Configuration field | Sets simulation to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 8 | "real_adapter": true, | Configuration field | Sets real_adapter to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 9 | "physical_execution": false, | Configuration field | Sets physical_execution to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 10 | "cancel": false, | Configuration field | Sets cancel to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 11 | "detail": "Requests go to the Booster action interface. Simulation runs the action lifecycle without the robot. Hardware adapter: no Booster RPC service is configured for this process; physical execution is disabled by policy. Physical execution is disabled by policy. No cancel: the Booster SDK has none." | Configuration field | Sets detail to "Requests go to the Booster action interface. Simulation runs the action lifecycle without the robot. Hardware adapter: no Booster RPC serv…. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 12 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 | "active": { | Configuration field | Sets active to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 14 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 15 | "command": "motion_request", | Configuration field | Sets command to "motion_request",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 16 | "accepted": true, | Configuration field | Sets accepted to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 17 | "execution_mode": "MOCK", | Configuration field | Sets execution_mode to "MOCK",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 18 | "request_id": "sim-wave-1", | Configuration field | Sets request_id to "sim-wave-1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 19 | "message": "simulated Wave Hand running", | Configuration field | Sets message to "simulated Wave Hand running",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 20 | "seq": 3, | Configuration field | Sets seq to 3,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 21 | "requested_at": 1790000000000.0, | Configuration field | Sets requested_at to 1790000000000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 22 | "started_at": 1790000000000.0, | Configuration field | Sets started_at to 1790000000000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 23 | "updated_at": 1790000000000.0, | Configuration field | Sets updated_at to 1790000000000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 24 | "finished_at": null, | Configuration field | Sets finished_at to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 25 | "action_id": "wave_hand", | Configuration field | Sets action_id to "wave_hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 26 | "label": "Wave Hand", | Configuration field | Sets label to "Wave Hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 27 | "category": "builtin", | Configuration field | Sets category to "builtin",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 28 | "mode": "simulate", | Configuration field | Sets mode to "simulate",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 29 | "state": "RUNNING", | Configuration field | Sets state to "RUNNING",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 30 | "checks": [ | Configuration field | Sets checks to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 31 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 32 | "name": "T2 support", | Configuration field | Sets name to "T2 support",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 33 | "ok": true, | Configuration field | Sets ok to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 34 | "detail": "T2-supported: dry-run validation only (Section 20, WaveHand())", | Configuration field | Sets detail to "T2-supported: dry-run validation only (Section 20, WaveHand())",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 35 | "blocking": true | Configuration field | Sets blocking to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 36 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 37 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 38 | "name": "Robot link", | Configuration field | Sets name to "Robot link",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 39 | "ok": true, | Configuration field | Sets ok to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 40 | "detail": "MOCK: No robot, simulated status only", | Configuration field | Sets detail to "MOCK: No robot, simulated status only",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 41 | "blocking": false | Configuration field | Sets blocking to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 42 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 43 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 44 | "name": "Robot mode", | Configuration field | Sets name to "Robot mode",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 45 | "ok": null, | Configuration field | Sets ok to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 46 | "detail": "PREPARE (body control PREPARE); mode acceptability is decided by the core action validator", | Configuration field | Sets detail to "PREPARE (body control PREPARE); mode acceptability is decided by the core action validator",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 47 | "blocking": false | Configuration field | Sets blocking to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 48 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 49 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 50 | "name": "Execution path", | Configuration field | Sets name to "Execution path",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 51 | "ok": null, | Configuration field | Sets ok to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 52 | "detail": "Simulation through the Booster action interface: nothing reaches the robot", | Configuration field | Sets detail to "Simulation through the Booster action interface: nothing reaches the robot",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 53 | "blocking": false | Configuration field | Sets blocking to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 54 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 55 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 56 | "source": "MOCK", | Configuration field | Sets source to "MOCK",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 57 | "closure": null, | Configuration field | Sets closure to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 58 | "backend": "simulation", | Configuration field | Sets backend to "simulation",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 59 | "physical": false, | Configuration field | Sets physical to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 60 | "events": [ | Configuration field | Sets events to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 61 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 62 | "state": "RUNNING", | Configuration field | Sets state to "RUNNING",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 63 | "at": 1790000000000.0, | Configuration field | Sets at to 1790000000000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 64 | "reason": "simulated Wave Hand running" | Configuration field | Sets reason to "simulated Wave Hand running". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 65 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 66 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 67 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 68 | "last": { | Configuration field | Sets last to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 69 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 70 | "command": "motion_request", | Configuration field | Sets command to "motion_request",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 71 | "accepted": true, | Configuration field | Sets accepted to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 72 | "execution_mode": "MOCK", | Configuration field | Sets execution_mode to "MOCK",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 73 | "request_id": "sim-wave-1", | Configuration field | Sets request_id to "sim-wave-1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 74 | "message": "simulated Wave Hand running", | Configuration field | Sets message to "simulated Wave Hand running",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 75 | "seq": 3, | Configuration field | Sets seq to 3,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 76 | "requested_at": 1790000000000.0, | Configuration field | Sets requested_at to 1790000000000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 77 | "started_at": 1790000000000.0, | Configuration field | Sets started_at to 1790000000000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 78 | "updated_at": 1790000000000.0, | Configuration field | Sets updated_at to 1790000000000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 79 | "finished_at": null, | Configuration field | Sets finished_at to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 80 | "action_id": "wave_hand", | Configuration field | Sets action_id to "wave_hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 81 | "label": "Wave Hand", | Configuration field | Sets label to "Wave Hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 82 | "category": "builtin", | Configuration field | Sets category to "builtin",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 83 | "mode": "simulate", | Configuration field | Sets mode to "simulate",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 84 | "state": "RUNNING", | Configuration field | Sets state to "RUNNING",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 85 | "checks": [ | Configuration field | Sets checks to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 86 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 87 | "name": "T2 support", | Configuration field | Sets name to "T2 support",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 88 | "ok": true, | Configuration field | Sets ok to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 89 | "detail": "T2-supported: dry-run validation only (Section 20, WaveHand())", | Configuration field | Sets detail to "T2-supported: dry-run validation only (Section 20, WaveHand())",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 90 | "blocking": true | Configuration field | Sets blocking to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 91 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 92 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 93 | "name": "Robot link", | Configuration field | Sets name to "Robot link",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 94 | "ok": true, | Configuration field | Sets ok to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 95 | "detail": "MOCK: No robot, simulated status only", | Configuration field | Sets detail to "MOCK: No robot, simulated status only",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 96 | "blocking": false | Configuration field | Sets blocking to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 97 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 98 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 99 | "name": "Robot mode", | Configuration field | Sets name to "Robot mode",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 100 | "ok": null, | Configuration field | Sets ok to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 101 | "detail": "PREPARE (body control PREPARE); mode acceptability is decided by the core action validator", | Configuration field | Sets detail to "PREPARE (body control PREPARE); mode acceptability is decided by the core action validator",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 102 | "blocking": false | Configuration field | Sets blocking to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 103 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 104 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 105 | "name": "Execution path", | Configuration field | Sets name to "Execution path",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 106 | "ok": null, | Configuration field | Sets ok to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 107 | "detail": "Simulation through the Booster action interface: nothing reaches the robot", | Configuration field | Sets detail to "Simulation through the Booster action interface: nothing reaches the robot",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 108 | "blocking": false | Configuration field | Sets blocking to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 109 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 110 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 111 | "source": "MOCK", | Configuration field | Sets source to "MOCK",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 112 | "closure": null, | Configuration field | Sets closure to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 113 | "backend": "simulation", | Configuration field | Sets backend to "simulation",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 114 | "physical": false, | Configuration field | Sets physical to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 115 | "events": [ | Configuration field | Sets events to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 116 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 117 | "state": "RUNNING", | Configuration field | Sets state to "RUNNING",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 118 | "at": 1790000000000.0, | Configuration field | Sets at to 1790000000000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 119 | "reason": "simulated Wave Hand running" | Configuration field | Sets reason to "simulated Wave Hand running". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 120 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 121 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 122 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 123 | "robot_reported": { | Configuration field | Sets robot_reported to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 124 | "actions": [], | Configuration field | Sets actions to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 125 | "received": true, | Configuration field | Sets received to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 126 | "stale": false, | Configuration field | Sets stale to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 127 | "detail": "/robot_states: actions the robot reports running (not requested by the dashboard)" | Configuration field | Sets detail to "/robot_states: actions the robot reports running (not requested by the dashboard)". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 128 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 129 | "prerequisites": [], | Configuration field | Sets prerequisites to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 130 | "physical": { | Configuration field | Sets physical to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 131 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 132 | "software_execution_ready": true, | Configuration field | Sets software_execution_ready to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 133 | "physical_backend_configured": false, | Configuration field | Sets physical_backend_configured to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 134 | "hardware_acceptance": "NOT_ACCEPTED", | Configuration field | Sets hardware_acceptance to "NOT_ACCEPTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 135 | "physical_policy_enabled": false, | Configuration field | Sets physical_policy_enabled to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 136 | "physical_execution_allowed": false, | Configuration field | Sets physical_execution_allowed to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 137 | "prerequisites": [ | Configuration field | Sets prerequisites to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 138 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 139 | "key": "supports_physical", | Configuration field | Sets key to "supports_physical",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 140 | "name": "Robot has a hardware adapter", | Configuration field | Sets name to "Robot has a hardware adapter",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 141 | "ok": true, | Configuration field | Sets ok to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 142 | "detail": "" | Configuration field | Sets detail to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 143 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 144 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 145 | "key": "backend_configured", | Configuration field | Sets key to "backend_configured",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 146 | "name": "Hardware backend configured", | Configuration field | Sets name to "Hardware backend configured",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 147 | "ok": false, | Configuration field | Sets ok to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 148 | "detail": "no Booster RPC service is configured for this process; physical execution is disabled by policy" | Configuration field | Sets detail to "no Booster RPC service is configured for this process; physical execution is disabled by policy". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 149 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 150 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 151 | "key": "policy_enabled", | Configuration field | Sets key to "policy_enabled",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 152 | "name": "Physical execution policy enabled", | Configuration field | Sets name to "Physical execution policy enabled",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 153 | "ok": false, | Configuration field | Sets ok to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 154 | "detail": "" | Configuration field | Sets detail to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 155 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 156 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 157 | "key": "target_active", | Configuration field | Sets key to "target_active",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 158 | "name": "Robot is the active robot", | Configuration field | Sets name to "Robot is the active robot",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 159 | "ok": true, | Configuration field | Sets ok to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 160 | "detail": "" | Configuration field | Sets detail to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 161 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 162 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 163 | "key": "not_switching", | Configuration field | Sets key to "not_switching",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 164 | "name": "No robot switch in progress", | Configuration field | Sets name to "No robot switch in progress",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 165 | "ok": true, | Configuration field | Sets ok to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 166 | "detail": "" | Configuration field | Sets detail to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 167 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 168 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 169 | "key": "runtime_ready", | Configuration field | Sets key to "runtime_ready",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 170 | "name": "Runtime running", | Configuration field | Sets name to "Runtime running",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 171 | "ok": true, | Configuration field | Sets ok to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 172 | "detail": "" | Configuration field | Sets detail to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 173 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 174 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 175 | "key": "link_connected", | Configuration field | Sets key to "link_connected",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 176 | "name": "Command path connected", | Configuration field | Sets name to "Command path connected",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 177 | "ok": true, | Configuration field | Sets ok to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 178 | "detail": "" | Configuration field | Sets detail to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 179 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 180 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 181 | "key": "telemetry_fresh", | Configuration field | Sets key to "telemetry_fresh",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 182 | "name": "Telemetry fresh", | Configuration field | Sets name to "Telemetry fresh",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 183 | "ok": true, | Configuration field | Sets ok to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 184 | "detail": "" | Configuration field | Sets detail to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 185 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 186 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 187 | "key": "capability_available", | Configuration field | Sets key to "capability_available",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 188 | "name": "Motions capability available", | Configuration field | Sets name to "Motions capability available",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 189 | "ok": true, | Configuration field | Sets ok to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 190 | "detail": "" | Configuration field | Sets detail to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 191 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 192 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 193 | "key": "robot_prerequisites_met", | Configuration field | Sets key to "robot_prerequisites_met",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 194 | "name": "Robot-specific prerequisites met", | Configuration field | Sets name to "Robot-specific prerequisites met",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 195 | "ok": false, | Configuration field | Sets ok to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 196 | "detail": "" | Configuration field | Sets detail to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 197 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 198 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 199 | "key": "hardware_accepted", | Configuration field | Sets key to "hardware_accepted",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 200 | "name": "Hardware acceptance complete", | Configuration field | Sets name to "Hardware acceptance complete",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 201 | "ok": false, | Configuration field | Sets ok to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 202 | "detail": "hardware acceptance NOT_ACCEPTED" | Configuration field | Sets detail to "hardware acceptance NOT_ACCEPTED". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 203 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 204 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 205 | "key": "action_interface", | Configuration field | Sets key to "action_interface",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 206 | "name": "Booster action interface loaded", | Configuration field | Sets name to "Booster action interface loaded",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 207 | "ok": true, | Configuration field | Sets ok to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 208 | "detail": "" | Configuration field | Sets detail to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 209 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 210 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 211 | "key": "port_physical_gate", | Configuration field | Sets key to "port_physical_gate",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 212 | "name": "Booster action port physical switch", | Configuration field | Sets name to "Booster action port physical switch",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 213 | "ok": false, | Configuration field | Sets ok to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 214 | "detail": "The port is built with physical execution off" | Configuration field | Sets detail to "The port is built with physical execution off". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 215 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 216 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 217 | "reasons": [ | Configuration field | Sets reasons to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 218 | "backend_configured", | Statement / continuation | Contributes "backend_configured", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 219 | "policy_enabled", | Statement / continuation | Contributes "policy_enabled", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 220 | "robot_prerequisites_met", | Statement / continuation | Contributes "robot_prerequisites_met", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 221 | "hardware_accepted" | Statement / continuation | Contributes "hardware_accepted" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 222 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 223 | "detail": "Physical execution disabled: hardware backend configured, physical execution policy enabled, robot-specific prerequisites met, hardware acceptance complete" | Configuration field | Sets detail to "Physical execution disabled: hardware backend configured, physical execution policy enabled, robot-specific prerequisites met, hardware ac…. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 224 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 225 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-f952569d4e3308"></a>

#### 10.665 Booster_T2/dashboard/frontend/src/test/fixtures/motion_status_unitree.json

- Package and format — · json · test/development. 153 lines.
- Role motion status unitree — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```json
    1  {
    2    "robot_id": "unitree_r1",
    3    "server_time": 1791059514428.4998,
    4    "execution": {
    5      "dry_run": true,
    6      "software_execution": true,
    7      "simulation": true,
    8      "real_adapter": true,
    9      "physical_execution": false,
   10      "cancel": false,
   11      "detail": "Requests go to the Unitree R1CommandManager. Simulation runs the real R1 command chain (execution gate, posture and task policies) with a simulated RPC; the R1 controller acknowledges commands and reports no completion. Hardware: R1Robot.command, physical execution disabled by policy. No cancel: the R1 runtime has none."
   12    },
   13    "active": null,
   14    "last": null,
   15    "robot_reported": null,
   16    "prerequisites": [
   17      {
   18        "name": "Commands enabled",
   19        "ok": false,
   20        "detail": "enable_commands, simulated session (configured, not built yet)"
   21      },
   22      {
   23        "name": "Initialized",
   24        "ok": false,
   25        "detail": "command client initialized, simulated session (configured, not built yet)"
   26      },
   27      {
   28        "name": "Armed",
   29        "ok": false,
   30        "detail": "command session armed, simulated session (configured, not built yet)"
   31      },
   32      {
   33        "name": "Accepted posture",
   34        "ok": null,
   35        "detail": "UNKNOWN (requested, not physically confirmed)"
   36      }
   37    ],
   38    "physical": {
   39      "robot_id": "unitree_r1",
   40      "software_execution_ready": true,
   41      "physical_backend_configured": false,
   42      "hardware_acceptance": "NOT_ACCEPTED",
   43      "physical_policy_enabled": false,
   44      "physical_execution_allowed": false,
   45      "prerequisites": [
   46        {
   47          "key": "supports_physical",
   48          "name": "Robot has a hardware adapter",
   49          "ok": true,
   50          "detail": ""
   51        },
   52        {
   53          "key": "backend_configured",
   54          "name": "Hardware backend configured",
   55          "ok": false,
   56          "detail": "no network interface configured (DASHBOARD_UNITREE_R1_INTERFACE)"
   57        },
   58        {
   59          "key": "policy_enabled",
   60          "name": "Physical execution policy enabled",
   61          "ok": false,
   62          "detail": ""
   63        },
   64        {
   65          "key": "target_active",
   66          "name": "Robot is the active robot",
   67          "ok": false,
   68          "detail": ""
   69        },
   70        {
   71          "key": "not_switching",
   72          "name": "No robot switch in progress",
   73          "ok": true,
   74          "detail": "physical motion refused: the unitree_r1 runtime is UNLOADED"
   75        },
   76        {
   77          "key": "runtime_ready",
   78          "name": "Runtime running",
   79          "ok": false,
   80          "detail": "physical motion refused: the unitree_r1 runtime is UNLOADED"
   81        },
   82        {
   83          "key": "link_connected",
   84          "name": "Command path connected",
   85          "ok": true,
   86          "detail": "physical motion refused: the unitree_r1 runtime is UNLOADED"
   87        },
   88        {
   89          "key": "telemetry_fresh",
   90          "name": "Telemetry fresh",
   91          "ok": true,
   92          "detail": "physical motion refused: the unitree_r1 runtime is UNLOADED"
   93        },
   94        {
   95          "key": "capability_available",
   96          "name": "Motions capability available",
   97          "ok": true,
   98          "detail": ""
   99        },
  100        {
  101          "key": "robot_prerequisites_met",
  102          "name": "Robot-specific prerequisites met",
  103          "ok": false,
  104          "detail": ""
  105        },
  106        {
  107          "key": "hardware_accepted",
  108          "name": "Hardware acceptance complete",
  109          "ok": false,
  110          "detail": "hardware acceptance NOT_ACCEPTED"
  111        },
  112        {
  113          "key": "commands_enabled",
  114          "name": "R1 commands enabled",
  115          "ok": false,
  116          "detail": "adapter command_execution_enabled (off in the registry)"
  117        },
  118        {
  119          "key": "runtime_loaded",
  120          "name": "R1Robot runtime loaded",
  121          "ok": false,
  122          "detail": ""
  123        },
  124        {
  125          "key": "initialized",
  126          "name": "R1 command client initialized",
  127          "ok": null,
  128          "detail": "unknown: runtime not loaded"
  129        },
  130        {
  131          "key": "armed",
  132          "name": "R1 command session armed",
  133          "ok": null,
  134          "detail": "unknown: runtime not loaded"
  135        },
  136        {
  137          "key": "dds_owned",
  138          "name": "DDS owned by this process",
  139          "ok": false,
  140          "detail": ""
  141        }
  142      ],
  143      "reasons": [
  144        "backend_configured",
  145        "policy_enabled",
  146        "target_active",
  147        "runtime_ready",
  148        "robot_prerequisites_met",
  149        "hardware_accepted"
  150      ],
  151      "detail": "Physical execution disabled: hardware backend configured, physical execution policy enabled, robot is the active robot, runtime running, robot-specific prerequisites met, hardware acceptance complete"
  152    }
  153  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 2 | "robot_id": "unitree_r1", | Configuration field | Sets robot_id to "unitree_r1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3 | "server_time": 1791059514428.4998, | Configuration field | Sets server_time to 1791059514428.4998,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 4 | "execution": { | Configuration field | Sets execution to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 5 | "dry_run": true, | Configuration field | Sets dry_run to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 6 | "software_execution": true, | Configuration field | Sets software_execution to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 7 | "simulation": true, | Configuration field | Sets simulation to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 8 | "real_adapter": true, | Configuration field | Sets real_adapter to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 9 | "physical_execution": false, | Configuration field | Sets physical_execution to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 10 | "cancel": false, | Configuration field | Sets cancel to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 11 | "detail": "Requests go to the Unitree R1CommandManager. Simulation runs the real R1 command chain (execution gate, posture and task policies) with a simulated RPC; the R1 controller acknowledges commands and reports no completion. Hardware: R1Robot.command, physical execution disabled by policy. No cancel: the R1 runtime has none." | Configuration field | Sets detail to "Requests go to the Unitree R1CommandManager. Simulation runs the real R1 command chain (execution gate, posture and task policies) with a …. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 12 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 13 | "active": null, | Configuration field | Sets active to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 14 | "last": null, | Configuration field | Sets last to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 15 | "robot_reported": null, | Configuration field | Sets robot_reported to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 16 | "prerequisites": [ | Configuration field | Sets prerequisites to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 17 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 | "name": "Commands enabled", | Configuration field | Sets name to "Commands enabled",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 19 | "ok": false, | Configuration field | Sets ok to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 20 | "detail": "enable_commands, simulated session (configured, not built yet)" | Configuration field | Sets detail to "enable_commands, simulated session (configured, not built yet)". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 21 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 22 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 23 | "name": "Initialized", | Configuration field | Sets name to "Initialized",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 24 | "ok": false, | Configuration field | Sets ok to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 25 | "detail": "command client initialized, simulated session (configured, not built yet)" | Configuration field | Sets detail to "command client initialized, simulated session (configured, not built yet)". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 26 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 27 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 28 | "name": "Armed", | Configuration field | Sets name to "Armed",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 29 | "ok": false, | Configuration field | Sets ok to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 30 | "detail": "command session armed, simulated session (configured, not built yet)" | Configuration field | Sets detail to "command session armed, simulated session (configured, not built yet)". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 31 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 32 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 33 | "name": "Accepted posture", | Configuration field | Sets name to "Accepted posture",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 34 | "ok": null, | Configuration field | Sets ok to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 35 | "detail": "UNKNOWN (requested, not physically confirmed)" | Configuration field | Sets detail to "UNKNOWN (requested, not physically confirmed)". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 36 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 37 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 38 | "physical": { | Configuration field | Sets physical to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 39 | "robot_id": "unitree_r1", | Configuration field | Sets robot_id to "unitree_r1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 40 | "software_execution_ready": true, | Configuration field | Sets software_execution_ready to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 41 | "physical_backend_configured": false, | Configuration field | Sets physical_backend_configured to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 42 | "hardware_acceptance": "NOT_ACCEPTED", | Configuration field | Sets hardware_acceptance to "NOT_ACCEPTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 43 | "physical_policy_enabled": false, | Configuration field | Sets physical_policy_enabled to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 44 | "physical_execution_allowed": false, | Configuration field | Sets physical_execution_allowed to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 45 | "prerequisites": [ | Configuration field | Sets prerequisites to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 46 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 47 | "key": "supports_physical", | Configuration field | Sets key to "supports_physical",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 48 | "name": "Robot has a hardware adapter", | Configuration field | Sets name to "Robot has a hardware adapter",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 49 | "ok": true, | Configuration field | Sets ok to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 50 | "detail": "" | Configuration field | Sets detail to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 51 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 52 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 53 | "key": "backend_configured", | Configuration field | Sets key to "backend_configured",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 54 | "name": "Hardware backend configured", | Configuration field | Sets name to "Hardware backend configured",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 55 | "ok": false, | Configuration field | Sets ok to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 56 | "detail": "no network interface configured (DASHBOARD_UNITREE_R1_INTERFACE)" | Configuration field | Sets detail to "no network interface configured (DASHBOARD_UNITREE_R1_INTERFACE)". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 57 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 58 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 59 | "key": "policy_enabled", | Configuration field | Sets key to "policy_enabled",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 60 | "name": "Physical execution policy enabled", | Configuration field | Sets name to "Physical execution policy enabled",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 61 | "ok": false, | Configuration field | Sets ok to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 62 | "detail": "" | Configuration field | Sets detail to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 63 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 64 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 65 | "key": "target_active", | Configuration field | Sets key to "target_active",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 66 | "name": "Robot is the active robot", | Configuration field | Sets name to "Robot is the active robot",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 67 | "ok": false, | Configuration field | Sets ok to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 68 | "detail": "" | Configuration field | Sets detail to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 69 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 70 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 71 | "key": "not_switching", | Configuration field | Sets key to "not_switching",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 72 | "name": "No robot switch in progress", | Configuration field | Sets name to "No robot switch in progress",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 73 | "ok": true, | Configuration field | Sets ok to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 74 | "detail": "physical motion refused: the unitree_r1 runtime is UNLOADED" | Configuration field | Sets detail to "physical motion refused: the unitree_r1 runtime is UNLOADED". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 75 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 76 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 77 | "key": "runtime_ready", | Configuration field | Sets key to "runtime_ready",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 78 | "name": "Runtime running", | Configuration field | Sets name to "Runtime running",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 79 | "ok": false, | Configuration field | Sets ok to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 80 | "detail": "physical motion refused: the unitree_r1 runtime is UNLOADED" | Configuration field | Sets detail to "physical motion refused: the unitree_r1 runtime is UNLOADED". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 81 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 82 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 83 | "key": "link_connected", | Configuration field | Sets key to "link_connected",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 84 | "name": "Command path connected", | Configuration field | Sets name to "Command path connected",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 85 | "ok": true, | Configuration field | Sets ok to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 86 | "detail": "physical motion refused: the unitree_r1 runtime is UNLOADED" | Configuration field | Sets detail to "physical motion refused: the unitree_r1 runtime is UNLOADED". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 87 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 88 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 89 | "key": "telemetry_fresh", | Configuration field | Sets key to "telemetry_fresh",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 90 | "name": "Telemetry fresh", | Configuration field | Sets name to "Telemetry fresh",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 91 | "ok": true, | Configuration field | Sets ok to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 92 | "detail": "physical motion refused: the unitree_r1 runtime is UNLOADED" | Configuration field | Sets detail to "physical motion refused: the unitree_r1 runtime is UNLOADED". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 93 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 94 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 95 | "key": "capability_available", | Configuration field | Sets key to "capability_available",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 96 | "name": "Motions capability available", | Configuration field | Sets name to "Motions capability available",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 97 | "ok": true, | Configuration field | Sets ok to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 98 | "detail": "" | Configuration field | Sets detail to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 99 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 100 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 101 | "key": "robot_prerequisites_met", | Configuration field | Sets key to "robot_prerequisites_met",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 102 | "name": "Robot-specific prerequisites met", | Configuration field | Sets name to "Robot-specific prerequisites met",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 103 | "ok": false, | Configuration field | Sets ok to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 104 | "detail": "" | Configuration field | Sets detail to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 105 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 106 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 107 | "key": "hardware_accepted", | Configuration field | Sets key to "hardware_accepted",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 108 | "name": "Hardware acceptance complete", | Configuration field | Sets name to "Hardware acceptance complete",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 109 | "ok": false, | Configuration field | Sets ok to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 110 | "detail": "hardware acceptance NOT_ACCEPTED" | Configuration field | Sets detail to "hardware acceptance NOT_ACCEPTED". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 111 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 112 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 113 | "key": "commands_enabled", | Configuration field | Sets key to "commands_enabled",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 114 | "name": "R1 commands enabled", | Configuration field | Sets name to "R1 commands enabled",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 115 | "ok": false, | Configuration field | Sets ok to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 116 | "detail": "adapter command_execution_enabled (off in the registry)" | Configuration field | Sets detail to "adapter command_execution_enabled (off in the registry)". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 117 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 118 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 119 | "key": "runtime_loaded", | Configuration field | Sets key to "runtime_loaded",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 120 | "name": "R1Robot runtime loaded", | Configuration field | Sets name to "R1Robot runtime loaded",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 121 | "ok": false, | Configuration field | Sets ok to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 122 | "detail": "" | Configuration field | Sets detail to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 123 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 124 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 125 | "key": "initialized", | Configuration field | Sets key to "initialized",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 126 | "name": "R1 command client initialized", | Configuration field | Sets name to "R1 command client initialized",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 127 | "ok": null, | Configuration field | Sets ok to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 128 | "detail": "unknown: runtime not loaded" | Configuration field | Sets detail to "unknown: runtime not loaded". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 129 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 130 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 131 | "key": "armed", | Configuration field | Sets key to "armed",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 132 | "name": "R1 command session armed", | Configuration field | Sets name to "R1 command session armed",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 133 | "ok": null, | Configuration field | Sets ok to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 134 | "detail": "unknown: runtime not loaded" | Configuration field | Sets detail to "unknown: runtime not loaded". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 135 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 136 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 137 | "key": "dds_owned", | Configuration field | Sets key to "dds_owned",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 138 | "name": "DDS owned by this process", | Configuration field | Sets name to "DDS owned by this process",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 139 | "ok": false, | Configuration field | Sets ok to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 140 | "detail": "" | Configuration field | Sets detail to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 141 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 142 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 143 | "reasons": [ | Configuration field | Sets reasons to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 144 | "backend_configured", | Statement / continuation | Contributes "backend_configured", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 145 | "policy_enabled", | Statement / continuation | Contributes "policy_enabled", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 146 | "target_active", | Statement / continuation | Contributes "target_active", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 147 | "runtime_ready", | Statement / continuation | Contributes "runtime_ready", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 148 | "robot_prerequisites_met", | Statement / continuation | Contributes "robot_prerequisites_met", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 149 | "hardware_accepted" | Statement / continuation | Contributes "hardware_accepted" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 150 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 151 | "detail": "Physical execution disabled: hardware backend configured, physical execution policy enabled, robot is the active robot, runtime running, robot-specific prerequisites met, hardware acceptance complete" | Configuration field | Sets detail to "Physical execution disabled: hardware backend configured, physical execution policy enabled, robot is the active robot, runtime running, r…. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 152 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 153 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-1a28e22aba1f4d"></a>

#### 10.666 Booster_T2/dashboard/frontend/src/test/fixtures/replay_sessions.json

- Package and format — · json · test/development. 373 lines.
- Role replay sessions — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```json
    1  {
    2    "source": "REPLAY",
    3    "sessions": [
    4      {
    5        "session_id": "booster_t2-telemetry",
    6        "robot_id": "booster_t2",
    7        "robot_display_name": "Booster T2",
    8        "robot_model": "T2",
    9        "schema_version": 1,
   10        "source_type": "booster_section30",
   11        "source": "REPLAY",
   12        "file_name": "telemetry.jsonl",
   13        "status": "valid",
   14        "started_at_ns": 1790000000000000000,
   15        "ended_at_ns": 1790000001000000000,
   16        "duration_ns": 1000000000,
   17        "frame_count": 7,
   18        "available_streams": [
   19          {
   20            "name": "action_validation",
   21            "kind": "command_event",
   22            "frames": 1
   23          },
   24          {
   25            "name": "imu",
   26            "kind": "telemetry",
   27            "frames": 1
   28          },
   29          {
   30            "name": "keyboard_teleop",
   31            "kind": "command_event",
   32            "frames": 1
   33          },
   34          {
   35            "name": "mode_status",
   36            "kind": "telemetry",
   37            "frames": 1
   38          },
   39          {
   40            "name": "odometry",
   41            "kind": "telemetry",
   42            "frames": 3
   43          }
   44        ],
   45        "created_at": 1790000000000.0,
   46        "notes": null,
   47        "issues": []
   48      },
   49      {
   50        "session_id": "booster-commands",
   51        "robot_id": "booster_t2",
   52        "robot_display_name": "Booster T2",
   53        "robot_model": "T2",
   54        "schema_version": 1,
   55        "source_type": "dashboard",
   56        "source": "REPLAY",
   57        "file_name": "command_events.replay.jsonl",
   58        "status": "valid",
   59        "started_at_ns": 1790000000000000000,
   60        "ended_at_ns": 1790000000500000000,
   61        "duration_ns": 500000000,
   62        "frame_count": 6,
   63        "available_streams": [
   64          {
   65            "name": "ai_task",
   66            "kind": "command_event",
   67            "frames": 1
   68          },
   69          {
   70            "name": "manipulation",
   71            "kind": "command_event",
   72            "frames": 1
   73          },
   74          {
   75            "name": "motion",
   76            "kind": "command_event",
   77            "frames": 1
   78          },
   79          {
   80            "name": "navigation",
   81            "kind": "command_event",
   82            "frames": 1
   83          },
   84          {
   85            "name": "odometry",
   86            "kind": "telemetry",
   87            "frames": 1
   88          },
   89          {
   90            "name": "teleop",
   91            "kind": "command_event",
   92            "frames": 1
   93          }
   94        ],
   95        "created_at": 1790000000000.0,
   96        "notes": null,
   97        "issues": []
   98      },
   99      {
  100        "session_id": "dup-seq",
  101        "robot_id": "booster_t2",
  102        "robot_display_name": "Booster T2",
  103        "robot_model": "T2",
  104        "schema_version": 1,
  105        "source_type": "dashboard",
  106        "source": "REPLAY",
  107        "file_name": "duplicate_sequence.replay.jsonl",
  108        "status": "invalid",
  109        "started_at_ns": null,
  110        "ended_at_ns": null,
  111        "duration_ns": null,
  112        "frame_count": 0,
  113        "available_streams": [],
  114        "created_at": 1790000000000.0,
  115        "notes": null,
  116        "issues": [
  117          {
  118            "severity": "error",
  119            "code": "duplicate_sequence",
  120            "message": "sequence 1 repeats",
  121            "line": 3
  122          }
  123        ]
  124      },
  125      {
  126        "session_id": "empty-session",
  127        "robot_id": "booster_t2",
  128        "robot_display_name": "Booster T2",
  129        "robot_model": "T2",
  130        "schema_version": 1,
  131        "source_type": "dashboard",
  132        "source": "REPLAY",
  133        "file_name": "empty.replay.jsonl",
  134        "status": "empty",
  135        "started_at_ns": null,
  136        "ended_at_ns": null,
  137        "duration_ns": null,
  138        "frame_count": 0,
  139        "available_streams": [],
  140        "created_at": 1790000000000.0,
  141        "notes": null,
  142        "issues": [
  143          {
  144            "severity": "info",
  145            "code": "empty_session",
  146            "message": "the session contains no frames",
  147            "line": null
  148          }
  149        ]
  150      },
  151      {
  152        "session_id": "future_schema",
  153        "robot_id": null,
  154        "robot_display_name": null,
  155        "robot_model": null,
  156        "schema_version": 2,
  157        "source_type": "dashboard",
  158        "source": "REPLAY",
  159        "file_name": "future_schema.replay.jsonl",
  160        "status": "unsupported_schema",
  161        "started_at_ns": null,
  162        "ended_at_ns": null,
  163        "duration_ns": null,
  164        "frame_count": 0,
  165        "available_streams": [],
  166        "created_at": 1790000000000.0,
  167        "notes": null,
  168        "issues": [
  169          {
  170            "severity": "error",
  171            "code": "unsupported_schema",
  172            "message": "schema_version 2 is not supported (supported: [1])",
  173            "line": 1
  174          }
  175        ]
  176      },
  177      {
  178        "session_id": "malformed",
  179        "robot_id": "booster_t2",
  180        "robot_display_name": "Booster T2",
  181        "robot_model": "T2",
  182        "schema_version": 1,
  183        "source_type": "dashboard",
  184        "source": "REPLAY",
  185        "file_name": "malformed.replay.jsonl",
  186        "status": "invalid",
  187        "started_at_ns": null,
  188        "ended_at_ns": null,
  189        "duration_ns": null,
  190        "frame_count": 0,
  191        "available_streams": [],
  192        "created_at": 1790000000000.0,
  193        "notes": null,
  194        "issues": [
  195          {
  196            "severity": "error",
  197            "code": "malformed_frame",
  198            "message": "not valid JSON: NaN is not valid JSON data",
  199            "line": 3
  200          }
  201        ]
  202      },
  203      {
  204        "session_id": "out-of-order",
  205        "robot_id": "booster_t2",
  206        "robot_display_name": "Booster T2",
  207        "robot_model": "T2",
  208        "schema_version": 1,
  209        "source_type": "dashboard",
  210        "source": "REPLAY",
  211        "file_name": "out_of_order.replay.jsonl",
  212        "status": "invalid",
  213        "started_at_ns": null,
  214        "ended_at_ns": null,
  215        "duration_ns": null,
  216        "frame_count": 0,
  217        "available_streams": [],
  218        "created_at": 1790000000000.0,
  219        "notes": null,
  220        "issues": [
  221          {
  222            "severity": "error",
  223            "code": "timestamp_regression",
  224            "message": "timestamp 1790000000050000000 is before 1790000000100000000",
  225            "line": 3
  226          }
  227        ]
  228      },
  229      {
  230        "session_id": "partial-imu",
  231        "robot_id": "booster_t2",
  232        "robot_display_name": "Booster T2",
  233        "robot_model": "T2",
  234        "schema_version": 1,
  235        "source_type": "dashboard",
  236        "source": "REPLAY",
  237        "file_name": "partial_streams.replay.jsonl",
  238        "status": "valid",
  239        "started_at_ns": 1790000000000000000,
  240        "ended_at_ns": 1790000000010000000,
  241        "duration_ns": 10000000,
  242        "frame_count": 2,
  243        "available_streams": [
  244          {
  245            "name": "imu",
  246            "kind": "telemetry",
  247            "frames": 2
  248          }
  249        ],
  250        "created_at": 1790000000000.0,
  251        "notes": null,
  252        "issues": []
  253      },
  254      {
  255        "session_id": "stale-sensor",
  256        "robot_id": "booster_t2",
  257        "robot_display_name": "Booster T2",
  258        "robot_model": "T2",
  259        "schema_version": 1,
  260        "source_type": "dashboard",
  261        "source": "REPLAY",
  262        "file_name": "stale_sensor.replay.jsonl",
  263        "status": "valid",
  264        "started_at_ns": 1790000000000000000,
  265        "ended_at_ns": 1790000000900000000,
  266        "duration_ns": 900000000,
  267        "frame_count": 2,
  268        "available_streams": [
  269          {
  270            "name": "sensors",
  271            "kind": "telemetry",
  272            "frames": 2
  273          }
  274        ],
  275        "created_at": 1790000000000.0,
  276        "notes": null,
  277        "issues": []
  278      },
  279      {
  280        "session_id": "unitree-walk-1",
  281        "robot_id": "unitree_r1",
  282        "robot_display_name": "Unitree R1",
  283        "robot_model": "R1",
  284        "schema_version": 1,
  285        "source_type": "dashboard",
  286        "source": "REPLAY",
  287        "file_name": "unitree_generic.replay.jsonl",
  288        "status": "valid",
  289        "started_at_ns": 1790000000000000000,
  290        "ended_at_ns": 1790000002000000000,
  291        "duration_ns": 2000000000,
  292        "frame_count": 7,
  293        "available_streams": [
  294          {
  295            "name": "health",
  296            "kind": "telemetry",
  297            "frames": 2
  298          },
  299          {
  300            "name": "imu",
  301            "kind": "telemetry",
  302            "frames": 2
  303          },
  304          {
  305            "name": "joint_state",
  306            "kind": "telemetry",
  307            "frames": 1
  308          },
  309          {
  310            "name": "log",
  311            "kind": "log",
  312            "frames": 1
  313          },
  314          {
  315            "name": "motion",
  316            "kind": "command_event",
  317            "frames": 1
  318          }
  319        ],
  320        "created_at": 1790000000000.0,
  321        "notes": "generic dashboard-format session",
  322        "issues": []
  323      },
  324      {
  325        "session_id": "unknown-stream",
  326        "robot_id": "unitree_r1",
  327        "robot_display_name": "Unitree R1",
  328        "robot_model": "R1",
  329        "schema_version": 1,
  330        "source_type": "dashboard",
  331        "source": "REPLAY",
  332        "file_name": "unknown_stream.replay.jsonl",
  333        "status": "valid",
  334        "started_at_ns": 1790000000000000000,
  335        "ended_at_ns": 1790000000010000000,
  336        "duration_ns": 10000000,
  337        "frame_count": 2,
  338        "available_streams": [
  339          {
  340            "name": "imu",
  341            "kind": "telemetry",
  342            "frames": 1
  343          },
  344          {
  345            "name": "thermal_camera_x",
  346            "kind": "unknown",
  347            "frames": 1
  348          }
  349        ],
  350        "created_at": 1790000000000.0,
  351        "notes": null,
  352        "issues": [
  353          {
  354            "severity": "warning",
  355            "code": "sequence_gap",
  356            "message": "1 sequence gap(s): frames missing from the recording",
  357            "line": null
  358          },
  359          {
  360            "severity": "warning",
  361            "code": "unknown_stream",
  362            "message": "stream 'thermal_camera_x' is not a known stream; shown as recorded",
  363            "line": null
  364          }
  365        ]
  366      }
  367    ],
  368    "roots": [
  369      "Booster T2 telemetry (Section 30 JSONL)",
  370      "Dashboard replay sessions"
  371    ],
  372    "issues": []
  373  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 2 | "source": "REPLAY", | Configuration field | Sets source to "REPLAY",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3 | "sessions": [ | Configuration field | Sets sessions to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 4 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 5 | "session_id": "booster_t2-telemetry", | Configuration field | Sets session_id to "booster_t2-telemetry",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 6 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 7 | "robot_display_name": "Booster T2", | Configuration field | Sets robot_display_name to "Booster T2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 8 | "robot_model": "T2", | Configuration field | Sets robot_model to "T2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 9 | "schema_version": 1, | Configuration field | Sets schema_version to 1,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 10 | "source_type": "booster_section30", | Configuration field | Sets source_type to "booster_section30",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 11 | "source": "REPLAY", | Configuration field | Sets source to "REPLAY",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 12 | "file_name": "telemetry.jsonl", | Configuration field | Sets file_name to "telemetry.jsonl",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 13 | "status": "valid", | Configuration field | Sets status to "valid",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 14 | "started_at_ns": 1790000000000000000, | Configuration field | Sets started_at_ns to 1790000000000000000,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 15 | "ended_at_ns": 1790000001000000000, | Configuration field | Sets ended_at_ns to 1790000001000000000,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 16 | "duration_ns": 1000000000, | Configuration field | Sets duration_ns to 1000000000,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 17 | "frame_count": 7, | Configuration field | Sets frame_count to 7,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 18 | "available_streams": [ | Configuration field | Sets available_streams to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 19 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 | "name": "action_validation", | Configuration field | Sets name to "action_validation",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 21 | "kind": "command_event", | Configuration field | Sets kind to "command_event",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 22 | "frames": 1 | Configuration field | Sets frames to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 23 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 24 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 25 | "name": "imu", | Configuration field | Sets name to "imu",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 26 | "kind": "telemetry", | Configuration field | Sets kind to "telemetry",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 27 | "frames": 1 | Configuration field | Sets frames to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 28 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 29 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 30 | "name": "keyboard_teleop", | Configuration field | Sets name to "keyboard_teleop",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 31 | "kind": "command_event", | Configuration field | Sets kind to "command_event",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 32 | "frames": 1 | Configuration field | Sets frames to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 33 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 34 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 35 | "name": "mode_status", | Configuration field | Sets name to "mode_status",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 36 | "kind": "telemetry", | Configuration field | Sets kind to "telemetry",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 37 | "frames": 1 | Configuration field | Sets frames to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 38 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 39 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 40 | "name": "odometry", | Configuration field | Sets name to "odometry",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 41 | "kind": "telemetry", | Configuration field | Sets kind to "telemetry",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 42 | "frames": 3 | Configuration field | Sets frames to 3. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 43 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 44 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 45 | "created_at": 1790000000000.0, | Configuration field | Sets created_at to 1790000000000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 46 | "notes": null, | Configuration field | Sets notes to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 47 | "issues": [] | Configuration field | Sets issues to []. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 48 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 49 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 50 | "session_id": "booster-commands", | Configuration field | Sets session_id to "booster-commands",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 51 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 52 | "robot_display_name": "Booster T2", | Configuration field | Sets robot_display_name to "Booster T2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 53 | "robot_model": "T2", | Configuration field | Sets robot_model to "T2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 54 | "schema_version": 1, | Configuration field | Sets schema_version to 1,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 55 | "source_type": "dashboard", | Configuration field | Sets source_type to "dashboard",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 56 | "source": "REPLAY", | Configuration field | Sets source to "REPLAY",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 57 | "file_name": "command_events.replay.jsonl", | Configuration field | Sets file_name to "command_events.replay.jsonl",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 58 | "status": "valid", | Configuration field | Sets status to "valid",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 59 | "started_at_ns": 1790000000000000000, | Configuration field | Sets started_at_ns to 1790000000000000000,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 60 | "ended_at_ns": 1790000000500000000, | Configuration field | Sets ended_at_ns to 1790000000500000000,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 61 | "duration_ns": 500000000, | Configuration field | Sets duration_ns to 500000000,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 62 | "frame_count": 6, | Configuration field | Sets frame_count to 6,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 63 | "available_streams": [ | Configuration field | Sets available_streams to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 64 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 65 | "name": "ai_task", | Configuration field | Sets name to "ai_task",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 66 | "kind": "command_event", | Configuration field | Sets kind to "command_event",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 67 | "frames": 1 | Configuration field | Sets frames to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 68 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 69 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 70 | "name": "manipulation", | Configuration field | Sets name to "manipulation",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 71 | "kind": "command_event", | Configuration field | Sets kind to "command_event",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 72 | "frames": 1 | Configuration field | Sets frames to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 73 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 74 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 75 | "name": "motion", | Configuration field | Sets name to "motion",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 76 | "kind": "command_event", | Configuration field | Sets kind to "command_event",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 77 | "frames": 1 | Configuration field | Sets frames to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 78 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 79 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 80 | "name": "navigation", | Configuration field | Sets name to "navigation",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 81 | "kind": "command_event", | Configuration field | Sets kind to "command_event",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 82 | "frames": 1 | Configuration field | Sets frames to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 83 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 84 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 85 | "name": "odometry", | Configuration field | Sets name to "odometry",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 86 | "kind": "telemetry", | Configuration field | Sets kind to "telemetry",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 87 | "frames": 1 | Configuration field | Sets frames to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 88 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 89 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 90 | "name": "teleop", | Configuration field | Sets name to "teleop",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 91 | "kind": "command_event", | Configuration field | Sets kind to "command_event",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 92 | "frames": 1 | Configuration field | Sets frames to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 93 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 94 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 95 | "created_at": 1790000000000.0, | Configuration field | Sets created_at to 1790000000000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 96 | "notes": null, | Configuration field | Sets notes to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 97 | "issues": [] | Configuration field | Sets issues to []. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 98 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 99 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 100 | "session_id": "dup-seq", | Configuration field | Sets session_id to "dup-seq",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 101 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 102 | "robot_display_name": "Booster T2", | Configuration field | Sets robot_display_name to "Booster T2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 103 | "robot_model": "T2", | Configuration field | Sets robot_model to "T2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 104 | "schema_version": 1, | Configuration field | Sets schema_version to 1,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 105 | "source_type": "dashboard", | Configuration field | Sets source_type to "dashboard",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 106 | "source": "REPLAY", | Configuration field | Sets source to "REPLAY",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 107 | "file_name": "duplicate_sequence.replay.jsonl", | Configuration field | Sets file_name to "duplicate_sequence.replay.jsonl",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 108 | "status": "invalid", | Configuration field | Sets status to "invalid",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 109 | "started_at_ns": null, | Configuration field | Sets started_at_ns to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 110 | "ended_at_ns": null, | Configuration field | Sets ended_at_ns to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 111 | "duration_ns": null, | Configuration field | Sets duration_ns to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 112 | "frame_count": 0, | Configuration field | Sets frame_count to 0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 113 | "available_streams": [], | Configuration field | Sets available_streams to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 114 | "created_at": 1790000000000.0, | Configuration field | Sets created_at to 1790000000000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 115 | "notes": null, | Configuration field | Sets notes to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 116 | "issues": [ | Configuration field | Sets issues to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 117 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 118 | "severity": "error", | Configuration field | Sets severity to "error",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 119 | "code": "duplicate_sequence", | Configuration field | Sets code to "duplicate_sequence",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 120 | "message": "sequence 1 repeats", | Configuration field | Sets message to "sequence 1 repeats",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 121 | "line": 3 | Configuration field | Sets line to 3. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 122 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 123 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 124 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 125 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 126 | "session_id": "empty-session", | Configuration field | Sets session_id to "empty-session",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 127 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 128 | "robot_display_name": "Booster T2", | Configuration field | Sets robot_display_name to "Booster T2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 129 | "robot_model": "T2", | Configuration field | Sets robot_model to "T2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 130 | "schema_version": 1, | Configuration field | Sets schema_version to 1,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 131 | "source_type": "dashboard", | Configuration field | Sets source_type to "dashboard",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 132 | "source": "REPLAY", | Configuration field | Sets source to "REPLAY",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 133 | "file_name": "empty.replay.jsonl", | Configuration field | Sets file_name to "empty.replay.jsonl",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 134 | "status": "empty", | Configuration field | Sets status to "empty",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 135 | "started_at_ns": null, | Configuration field | Sets started_at_ns to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 136 | "ended_at_ns": null, | Configuration field | Sets ended_at_ns to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 137 | "duration_ns": null, | Configuration field | Sets duration_ns to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 138 | "frame_count": 0, | Configuration field | Sets frame_count to 0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 139 | "available_streams": [], | Configuration field | Sets available_streams to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 140 | "created_at": 1790000000000.0, | Configuration field | Sets created_at to 1790000000000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 141 | "notes": null, | Configuration field | Sets notes to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 142 | "issues": [ | Configuration field | Sets issues to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 143 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 144 | "severity": "info", | Configuration field | Sets severity to "info",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 145 | "code": "empty_session", | Configuration field | Sets code to "empty_session",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 146 | "message": "the session contains no frames", | Configuration field | Sets message to "the session contains no frames",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 147 | "line": null | Configuration field | Sets line to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 148 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 149 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 150 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 151 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 152 | "session_id": "future_schema", | Configuration field | Sets session_id to "future_schema",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 153 | "robot_id": null, | Configuration field | Sets robot_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 154 | "robot_display_name": null, | Configuration field | Sets robot_display_name to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 155 | "robot_model": null, | Configuration field | Sets robot_model to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 156 | "schema_version": 2, | Configuration field | Sets schema_version to 2,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 157 | "source_type": "dashboard", | Configuration field | Sets source_type to "dashboard",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 158 | "source": "REPLAY", | Configuration field | Sets source to "REPLAY",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 159 | "file_name": "future_schema.replay.jsonl", | Configuration field | Sets file_name to "future_schema.replay.jsonl",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 160 | "status": "unsupported_schema", | Configuration field | Sets status to "unsupported_schema",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 161 | "started_at_ns": null, | Configuration field | Sets started_at_ns to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 162 | "ended_at_ns": null, | Configuration field | Sets ended_at_ns to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 163 | "duration_ns": null, | Configuration field | Sets duration_ns to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 164 | "frame_count": 0, | Configuration field | Sets frame_count to 0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 165 | "available_streams": [], | Configuration field | Sets available_streams to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 166 | "created_at": 1790000000000.0, | Configuration field | Sets created_at to 1790000000000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 167 | "notes": null, | Configuration field | Sets notes to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 168 | "issues": [ | Configuration field | Sets issues to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 169 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 170 | "severity": "error", | Configuration field | Sets severity to "error",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 171 | "code": "unsupported_schema", | Configuration field | Sets code to "unsupported_schema",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 172 | "message": "schema_version 2 is not supported (supported: [1])", | Configuration field | Sets message to "schema_version 2 is not supported (supported: [1])",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 173 | "line": 1 | Configuration field | Sets line to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 174 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 175 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 176 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 177 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 178 | "session_id": "malformed", | Configuration field | Sets session_id to "malformed",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 179 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 180 | "robot_display_name": "Booster T2", | Configuration field | Sets robot_display_name to "Booster T2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 181 | "robot_model": "T2", | Configuration field | Sets robot_model to "T2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 182 | "schema_version": 1, | Configuration field | Sets schema_version to 1,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 183 | "source_type": "dashboard", | Configuration field | Sets source_type to "dashboard",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 184 | "source": "REPLAY", | Configuration field | Sets source to "REPLAY",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 185 | "file_name": "malformed.replay.jsonl", | Configuration field | Sets file_name to "malformed.replay.jsonl",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 186 | "status": "invalid", | Configuration field | Sets status to "invalid",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 187 | "started_at_ns": null, | Configuration field | Sets started_at_ns to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 188 | "ended_at_ns": null, | Configuration field | Sets ended_at_ns to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 189 | "duration_ns": null, | Configuration field | Sets duration_ns to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 190 | "frame_count": 0, | Configuration field | Sets frame_count to 0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 191 | "available_streams": [], | Configuration field | Sets available_streams to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 192 | "created_at": 1790000000000.0, | Configuration field | Sets created_at to 1790000000000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 193 | "notes": null, | Configuration field | Sets notes to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 194 | "issues": [ | Configuration field | Sets issues to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 195 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 196 | "severity": "error", | Configuration field | Sets severity to "error",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 197 | "code": "malformed_frame", | Configuration field | Sets code to "malformed_frame",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 198 | "message": "not valid JSON: NaN is not valid JSON data", | Configuration field | Sets message to "not valid JSON: NaN is not valid JSON data",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 199 | "line": 3 | Configuration field | Sets line to 3. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 200 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 201 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 202 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 203 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 204 | "session_id": "out-of-order", | Configuration field | Sets session_id to "out-of-order",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 205 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 206 | "robot_display_name": "Booster T2", | Configuration field | Sets robot_display_name to "Booster T2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 207 | "robot_model": "T2", | Configuration field | Sets robot_model to "T2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 208 | "schema_version": 1, | Configuration field | Sets schema_version to 1,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 209 | "source_type": "dashboard", | Configuration field | Sets source_type to "dashboard",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 210 | "source": "REPLAY", | Configuration field | Sets source to "REPLAY",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 211 | "file_name": "out_of_order.replay.jsonl", | Configuration field | Sets file_name to "out_of_order.replay.jsonl",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 212 | "status": "invalid", | Configuration field | Sets status to "invalid",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 213 | "started_at_ns": null, | Configuration field | Sets started_at_ns to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 214 | "ended_at_ns": null, | Configuration field | Sets ended_at_ns to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 215 | "duration_ns": null, | Configuration field | Sets duration_ns to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 216 | "frame_count": 0, | Configuration field | Sets frame_count to 0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 217 | "available_streams": [], | Configuration field | Sets available_streams to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 218 | "created_at": 1790000000000.0, | Configuration field | Sets created_at to 1790000000000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 219 | "notes": null, | Configuration field | Sets notes to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 220 | "issues": [ | Configuration field | Sets issues to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 221 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 222 | "severity": "error", | Configuration field | Sets severity to "error",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 223 | "code": "timestamp_regression", | Configuration field | Sets code to "timestamp_regression",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 224 | "message": "timestamp 1790000000050000000 is before 1790000000100000000", | Configuration field | Sets message to "timestamp 1790000000050000000 is before 1790000000100000000",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 225 | "line": 3 | Configuration field | Sets line to 3. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 226 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 227 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 228 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 229 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 230 | "session_id": "partial-imu", | Configuration field | Sets session_id to "partial-imu",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 231 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 232 | "robot_display_name": "Booster T2", | Configuration field | Sets robot_display_name to "Booster T2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 233 | "robot_model": "T2", | Configuration field | Sets robot_model to "T2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 234 | "schema_version": 1, | Configuration field | Sets schema_version to 1,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 235 | "source_type": "dashboard", | Configuration field | Sets source_type to "dashboard",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 236 | "source": "REPLAY", | Configuration field | Sets source to "REPLAY",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 237 | "file_name": "partial_streams.replay.jsonl", | Configuration field | Sets file_name to "partial_streams.replay.jsonl",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 238 | "status": "valid", | Configuration field | Sets status to "valid",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 239 | "started_at_ns": 1790000000000000000, | Configuration field | Sets started_at_ns to 1790000000000000000,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 240 | "ended_at_ns": 1790000000010000000, | Configuration field | Sets ended_at_ns to 1790000000010000000,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 241 | "duration_ns": 10000000, | Configuration field | Sets duration_ns to 10000000,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 242 | "frame_count": 2, | Configuration field | Sets frame_count to 2,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 243 | "available_streams": [ | Configuration field | Sets available_streams to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 244 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 245 | "name": "imu", | Configuration field | Sets name to "imu",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 246 | "kind": "telemetry", | Configuration field | Sets kind to "telemetry",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 247 | "frames": 2 | Configuration field | Sets frames to 2. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 248 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 249 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 250 | "created_at": 1790000000000.0, | Configuration field | Sets created_at to 1790000000000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 251 | "notes": null, | Configuration field | Sets notes to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 252 | "issues": [] | Configuration field | Sets issues to []. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 253 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 254 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 255 | "session_id": "stale-sensor", | Configuration field | Sets session_id to "stale-sensor",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 256 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 257 | "robot_display_name": "Booster T2", | Configuration field | Sets robot_display_name to "Booster T2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 258 | "robot_model": "T2", | Configuration field | Sets robot_model to "T2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 259 | "schema_version": 1, | Configuration field | Sets schema_version to 1,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 260 | "source_type": "dashboard", | Configuration field | Sets source_type to "dashboard",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 261 | "source": "REPLAY", | Configuration field | Sets source to "REPLAY",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 262 | "file_name": "stale_sensor.replay.jsonl", | Configuration field | Sets file_name to "stale_sensor.replay.jsonl",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 263 | "status": "valid", | Configuration field | Sets status to "valid",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 264 | "started_at_ns": 1790000000000000000, | Configuration field | Sets started_at_ns to 1790000000000000000,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 265 | "ended_at_ns": 1790000000900000000, | Configuration field | Sets ended_at_ns to 1790000000900000000,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 266 | "duration_ns": 900000000, | Configuration field | Sets duration_ns to 900000000,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 267 | "frame_count": 2, | Configuration field | Sets frame_count to 2,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 268 | "available_streams": [ | Configuration field | Sets available_streams to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 269 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 270 | "name": "sensors", | Configuration field | Sets name to "sensors",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 271 | "kind": "telemetry", | Configuration field | Sets kind to "telemetry",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 272 | "frames": 2 | Configuration field | Sets frames to 2. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 273 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 274 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 275 | "created_at": 1790000000000.0, | Configuration field | Sets created_at to 1790000000000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 276 | "notes": null, | Configuration field | Sets notes to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 277 | "issues": [] | Configuration field | Sets issues to []. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 278 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 279 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 280 | "session_id": "unitree-walk-1", | Configuration field | Sets session_id to "unitree-walk-1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 281 | "robot_id": "unitree_r1", | Configuration field | Sets robot_id to "unitree_r1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 282 | "robot_display_name": "Unitree R1", | Configuration field | Sets robot_display_name to "Unitree R1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 283 | "robot_model": "R1", | Configuration field | Sets robot_model to "R1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 284 | "schema_version": 1, | Configuration field | Sets schema_version to 1,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 285 | "source_type": "dashboard", | Configuration field | Sets source_type to "dashboard",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 286 | "source": "REPLAY", | Configuration field | Sets source to "REPLAY",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 287 | "file_name": "unitree_generic.replay.jsonl", | Configuration field | Sets file_name to "unitree_generic.replay.jsonl",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 288 | "status": "valid", | Configuration field | Sets status to "valid",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 289 | "started_at_ns": 1790000000000000000, | Configuration field | Sets started_at_ns to 1790000000000000000,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 290 | "ended_at_ns": 1790000002000000000, | Configuration field | Sets ended_at_ns to 1790000002000000000,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 291 | "duration_ns": 2000000000, | Configuration field | Sets duration_ns to 2000000000,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 292 | "frame_count": 7, | Configuration field | Sets frame_count to 7,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 293 | "available_streams": [ | Configuration field | Sets available_streams to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 294 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 295 | "name": "health", | Configuration field | Sets name to "health",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 296 | "kind": "telemetry", | Configuration field | Sets kind to "telemetry",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 297 | "frames": 2 | Configuration field | Sets frames to 2. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 298 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 299 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 300 | "name": "imu", | Configuration field | Sets name to "imu",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 301 | "kind": "telemetry", | Configuration field | Sets kind to "telemetry",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 302 | "frames": 2 | Configuration field | Sets frames to 2. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 303 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 304 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 305 | "name": "joint_state", | Configuration field | Sets name to "joint_state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 306 | "kind": "telemetry", | Configuration field | Sets kind to "telemetry",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 307 | "frames": 1 | Configuration field | Sets frames to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 308 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 309 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 310 | "name": "log", | Configuration field | Sets name to "log",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 311 | "kind": "log", | Configuration field | Sets kind to "log",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 312 | "frames": 1 | Configuration field | Sets frames to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 313 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 314 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 315 | "name": "motion", | Configuration field | Sets name to "motion",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 316 | "kind": "command_event", | Configuration field | Sets kind to "command_event",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 317 | "frames": 1 | Configuration field | Sets frames to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 318 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 319 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 320 | "created_at": 1790000000000.0, | Configuration field | Sets created_at to 1790000000000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 321 | "notes": "generic dashboard-format session", | Configuration field | Sets notes to "generic dashboard-format session",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 322 | "issues": [] | Configuration field | Sets issues to []. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 323 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 324 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 325 | "session_id": "unknown-stream", | Configuration field | Sets session_id to "unknown-stream",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 326 | "robot_id": "unitree_r1", | Configuration field | Sets robot_id to "unitree_r1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 327 | "robot_display_name": "Unitree R1", | Configuration field | Sets robot_display_name to "Unitree R1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 328 | "robot_model": "R1", | Configuration field | Sets robot_model to "R1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 329 | "schema_version": 1, | Configuration field | Sets schema_version to 1,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 330 | "source_type": "dashboard", | Configuration field | Sets source_type to "dashboard",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 331 | "source": "REPLAY", | Configuration field | Sets source to "REPLAY",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 332 | "file_name": "unknown_stream.replay.jsonl", | Configuration field | Sets file_name to "unknown_stream.replay.jsonl",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 333 | "status": "valid", | Configuration field | Sets status to "valid",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 334 | "started_at_ns": 1790000000000000000, | Configuration field | Sets started_at_ns to 1790000000000000000,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 335 | "ended_at_ns": 1790000000010000000, | Configuration field | Sets ended_at_ns to 1790000000010000000,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 336 | "duration_ns": 10000000, | Configuration field | Sets duration_ns to 10000000,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 337 | "frame_count": 2, | Configuration field | Sets frame_count to 2,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 338 | "available_streams": [ | Configuration field | Sets available_streams to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 339 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 340 | "name": "imu", | Configuration field | Sets name to "imu",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 341 | "kind": "telemetry", | Configuration field | Sets kind to "telemetry",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 342 | "frames": 1 | Configuration field | Sets frames to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 343 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 344 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 345 | "name": "thermal_camera_x", | Configuration field | Sets name to "thermal_camera_x",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 346 | "kind": "unknown", | Configuration field | Sets kind to "unknown",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 347 | "frames": 1 | Configuration field | Sets frames to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 348 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 349 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 350 | "created_at": 1790000000000.0, | Configuration field | Sets created_at to 1790000000000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 351 | "notes": null, | Configuration field | Sets notes to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 352 | "issues": [ | Configuration field | Sets issues to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 353 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 354 | "severity": "warning", | Configuration field | Sets severity to "warning",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 355 | "code": "sequence_gap", | Configuration field | Sets code to "sequence_gap",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 356 | "message": "1 sequence gap(s): frames missing from the recording", | Configuration field | Sets message to "1 sequence gap(s): frames missing from the recording",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 357 | "line": null | Configuration field | Sets line to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 358 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 359 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 360 | "severity": "warning", | Configuration field | Sets severity to "warning",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 361 | "code": "unknown_stream", | Configuration field | Sets code to "unknown_stream",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 362 | "message": "stream 'thermal_camera_x' is not a known stream; shown as recorded", | Configuration field | Sets message to "stream 'thermal_camera_x' is not a known stream; shown as recorded",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 363 | "line": null | Configuration field | Sets line to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 364 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 365 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 366 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 367 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 368 | "roots": [ | Configuration field | Sets roots to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 369 | "Booster T2 telemetry (Section 30 JSONL)", | Statement / continuation | Contributes "Booster T2 telemetry (Section 30 JSONL)", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 370 | "Dashboard replay sessions" | Statement / continuation | Contributes "Dashboard replay sessions" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 371 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 372 | "issues": [] | Configuration field | Sets issues to []. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 373 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-25c033a3112067"></a>

#### 10.667 Booster_T2/dashboard/frontend/src/test/fixtures/replay_sessions_empty.json

- Package and format — · json · test/development. 22 lines.
- Role replay sessions empty — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```json
    1  {
    2    "source": "REPLAY",
    3    "sessions": [],
    4    "roots": [
    5      "Booster T2 telemetry (Section 30 JSONL)",
    6      "Dashboard replay sessions"
    7    ],
    8    "issues": [
    9      {
   10        "severity": "info",
   11        "code": "root_missing",
   12        "message": "Booster T2 telemetry (Section 30 JSONL): no recordings directory",
   13        "line": null
   14      },
   15      {
   16        "severity": "info",
   17        "code": "root_missing",
   18        "message": "Dashboard replay sessions: no recordings directory",
   19        "line": null
   20      }
   21    ]
   22  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 2 | "source": "REPLAY", | Configuration field | Sets source to "REPLAY",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3 | "sessions": [], | Configuration field | Sets sessions to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 4 | "roots": [ | Configuration field | Sets roots to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 5 | "Booster T2 telemetry (Section 30 JSONL)", | Statement / continuation | Contributes "Booster T2 telemetry (Section 30 JSONL)", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | "Dashboard replay sessions" | Statement / continuation | Contributes "Dashboard replay sessions" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 8 | "issues": [ | Configuration field | Sets issues to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 9 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 10 | "severity": "info", | Configuration field | Sets severity to "info",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 11 | "code": "root_missing", | Configuration field | Sets code to "root_missing",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 12 | "message": "Booster T2 telemetry (Section 30 JSONL): no recordings directory", | Configuration field | Sets message to "Booster T2 telemetry (Section 30 JSONL): no recordings directory",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 13 | "line": null | Configuration field | Sets line to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 14 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 15 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 16 | "severity": "info", | Configuration field | Sets severity to "info",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 17 | "code": "root_missing", | Configuration field | Sets code to "root_missing",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 18 | "message": "Dashboard replay sessions: no recordings directory", | Configuration field | Sets message to "Dashboard replay sessions: no recordings directory",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 19 | "line": null | Configuration field | Sets line to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 20 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 22 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-6a6ebfeea12c5a"></a>

#### 10.668 Booster_T2/dashboard/frontend/src/test/fixtures/replay_state_booster_mid.json

- Package and format — · json · test/development. 71 lines.
- Role replay state booster mid — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```json
    1  {
    2    "session_id": "booster_t2-telemetry",
    3    "robot_id": "booster_t2",
    4    "source": "REPLAY",
    5    "at_ns": 1790000000450000000,
    6    "offset_ns": 450000000,
    7    "started_at_ns": 1790000000000000000,
    8    "ended_at_ns": 1790000001000000000,
    9    "duration_ns": 1000000000,
   10    "frame_index": 4,
   11    "frames_seen": 5,
   12    "streams": [
   13      {
   14        "sequence": 1,
   15        "timestamp_ns": 1790000000000000000,
   16        "offset_ns": 0,
   17        "robot_id": "booster_t2",
   18        "stream": "imu",
   19        "kind": "telemetry",
   20        "payload": {
   21          "roll": 0.01,
   22          "pitch": 0.02,
   23          "yaw": 0.0
   24        },
   25        "source": "REPLAY"
   26      },
   27      {
   28        "sequence": 3,
   29        "timestamp_ns": 1790000000200000000,
   30        "offset_ns": 200000000,
   31        "robot_id": "booster_t2",
   32        "stream": "mode_status",
   33        "kind": "telemetry",
   34        "payload": {
   35          "mode": "PREPARE"
   36        },
   37        "source": "REPLAY"
   38      },
   39      {
   40        "sequence": 5,
   41        "timestamp_ns": 1790000000400000000,
   42        "offset_ns": 400000000,
   43        "robot_id": "booster_t2",
   44        "stream": "odometry",
   45        "kind": "telemetry",
   46        "payload": {
   47          "x": 0.05,
   48          "y": 0.0,
   49          "theta": 0.0
   50        },
   51        "source": "REPLAY"
   52      }
   53    ],
   54    "events": [
   55      {
   56        "sequence": 4,
   57        "timestamp_ns": 1790000000300000000,
   58        "offset_ns": 300000000,
   59        "robot_id": "booster_t2",
   60        "stream": "keyboard_teleop",
   61        "kind": "command_event",
   62        "payload": {
   63          "vx": 0.2,
   64          "vy": 0.0,
   65          "vyaw": 0.0,
   66          "deadman": true
   67        },
   68        "source": "REPLAY"
   69      }
   70    ]
   71  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 2 | "session_id": "booster_t2-telemetry", | Configuration field | Sets session_id to "booster_t2-telemetry",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 4 | "source": "REPLAY", | Configuration field | Sets source to "REPLAY",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 5 | "at_ns": 1790000000450000000, | Configuration field | Sets at_ns to 1790000000450000000,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 6 | "offset_ns": 450000000, | Configuration field | Sets offset_ns to 450000000,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 7 | "started_at_ns": 1790000000000000000, | Configuration field | Sets started_at_ns to 1790000000000000000,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 8 | "ended_at_ns": 1790000001000000000, | Configuration field | Sets ended_at_ns to 1790000001000000000,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 9 | "duration_ns": 1000000000, | Configuration field | Sets duration_ns to 1000000000,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 10 | "frame_index": 4, | Configuration field | Sets frame_index to 4,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 11 | "frames_seen": 5, | Configuration field | Sets frames_seen to 5,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 12 | "streams": [ | Configuration field | Sets streams to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 13 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 14 | "sequence": 1, | Configuration field | Sets sequence to 1,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 15 | "timestamp_ns": 1790000000000000000, | Configuration field | Sets timestamp_ns to 1790000000000000000,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 16 | "offset_ns": 0, | Configuration field | Sets offset_ns to 0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 17 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 18 | "stream": "imu", | Configuration field | Sets stream to "imu",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 19 | "kind": "telemetry", | Configuration field | Sets kind to "telemetry",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 20 | "payload": { | Configuration field | Sets payload to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 21 | "roll": 0.01, | Configuration field | Sets roll to 0.01,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 22 | "pitch": 0.02, | Configuration field | Sets pitch to 0.02,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 23 | "yaw": 0.0 | Configuration field | Sets yaw to 0.0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 24 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 25 | "source": "REPLAY" | Configuration field | Sets source to "REPLAY". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 26 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 27 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 28 | "sequence": 3, | Configuration field | Sets sequence to 3,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 29 | "timestamp_ns": 1790000000200000000, | Configuration field | Sets timestamp_ns to 1790000000200000000,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 30 | "offset_ns": 200000000, | Configuration field | Sets offset_ns to 200000000,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 31 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 32 | "stream": "mode_status", | Configuration field | Sets stream to "mode_status",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 33 | "kind": "telemetry", | Configuration field | Sets kind to "telemetry",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 34 | "payload": { | Configuration field | Sets payload to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 35 | "mode": "PREPARE" | Configuration field | Sets mode to "PREPARE". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 36 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 37 | "source": "REPLAY" | Configuration field | Sets source to "REPLAY". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 38 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 39 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 40 | "sequence": 5, | Configuration field | Sets sequence to 5,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 41 | "timestamp_ns": 1790000000400000000, | Configuration field | Sets timestamp_ns to 1790000000400000000,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 42 | "offset_ns": 400000000, | Configuration field | Sets offset_ns to 400000000,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 43 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 44 | "stream": "odometry", | Configuration field | Sets stream to "odometry",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 45 | "kind": "telemetry", | Configuration field | Sets kind to "telemetry",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 46 | "payload": { | Configuration field | Sets payload to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 47 | "x": 0.05, | Configuration field | Sets x to 0.05,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 48 | "y": 0.0, | Configuration field | Sets y to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 49 | "theta": 0.0 | Configuration field | Sets theta to 0.0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 50 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 51 | "source": "REPLAY" | Configuration field | Sets source to "REPLAY". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 52 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 53 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 54 | "events": [ | Configuration field | Sets events to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 55 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 56 | "sequence": 4, | Configuration field | Sets sequence to 4,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 57 | "timestamp_ns": 1790000000300000000, | Configuration field | Sets timestamp_ns to 1790000000300000000,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 58 | "offset_ns": 300000000, | Configuration field | Sets offset_ns to 300000000,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 59 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 60 | "stream": "keyboard_teleop", | Configuration field | Sets stream to "keyboard_teleop",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 61 | "kind": "command_event", | Configuration field | Sets kind to "command_event",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 62 | "payload": { | Configuration field | Sets payload to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 63 | "vx": 0.2, | Configuration field | Sets vx to 0.2,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 64 | "vy": 0.0, | Configuration field | Sets vy to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 65 | "vyaw": 0.0, | Configuration field | Sets vyaw to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 66 | "deadman": true | Configuration field | Sets deadman to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 67 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 68 | "source": "REPLAY" | Configuration field | Sets source to "REPLAY". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 69 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 70 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 71 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-46c881b7bf3892"></a>

#### 10.669 Booster_T2/dashboard/frontend/src/test/fixtures/replay_state_commands_end.json

- Package and format — · json · test/development. 103 lines.
- Role replay state commands end — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```json
    1  {
    2    "session_id": "booster-commands",
    3    "robot_id": "booster_t2",
    4    "source": "REPLAY",
    5    "at_ns": 1790000000500000000,
    6    "offset_ns": 500000000,
    7    "started_at_ns": 1790000000000000000,
    8    "ended_at_ns": 1790000000500000000,
    9    "duration_ns": 500000000,
   10    "frame_index": 5,
   11    "frames_seen": 6,
   12    "streams": [
   13      {
   14        "sequence": 6,
   15        "timestamp_ns": 1790000000500000000,
   16        "offset_ns": 500000000,
   17        "robot_id": "booster_t2",
   18        "stream": "odometry",
   19        "kind": "telemetry",
   20        "payload": {
   21          "x": 1.0,
   22          "y": 2.0,
   23          "theta": 0.0
   24        },
   25        "source": "REPLAY"
   26      }
   27    ],
   28    "events": [
   29      {
   30        "sequence": 1,
   31        "timestamp_ns": 1790000000000000000,
   32        "offset_ns": 0,
   33        "robot_id": "booster_t2",
   34        "stream": "teleop",
   35        "kind": "command_event",
   36        "payload": {
   37          "vx": 0.3,
   38          "vy": 0.0,
   39          "vyaw": 0.0,
   40          "command": "cmd_vel"
   41        },
   42        "source": "REPLAY"
   43      },
   44      {
   45        "sequence": 2,
   46        "timestamp_ns": 1790000000100000000,
   47        "offset_ns": 100000000,
   48        "robot_id": "booster_t2",
   49        "stream": "motion",
   50        "kind": "command_event",
   51        "payload": {
   52          "action_id": "mode_damping",
   53          "mode": "physical",
   54          "request_id": "r-1"
   55        },
   56        "source": "REPLAY"
   57      },
   58      {
   59        "sequence": 3,
   60        "timestamp_ns": 1790000000200000000,
   61        "offset_ns": 200000000,
   62        "robot_id": "booster_t2",
   63        "stream": "manipulation",
   64        "kind": "command_event",
   65        "payload": {
   66          "action_id": "hand_open_left",
   67          "mode": "dry_run"
   68        },
   69        "source": "REPLAY"
   70      },
   71      {
   72        "sequence": 4,
   73        "timestamp_ns": 1790000000300000000,
   74        "offset_ns": 300000000,
   75        "robot_id": "booster_t2",
   76        "stream": "navigation",
   77        "kind": "command_event",
   78        "payload": {
   79          "goal": {
   80            "frame": "map",
   81            "x": 1.0,
   82            "y": 2.0
   83          },
   84          "mode": "simulate"
   85        },
   86        "source": "REPLAY"
   87      },
   88      {
   89        "sequence": 5,
   90        "timestamp_ns": 1790000000400000000,
   91        "offset_ns": 400000000,
   92        "robot_id": "booster_t2",
   93        "stream": "ai_task",
   94        "kind": "command_event",
   95        "payload": {
   96          "task_id": "booster_t2-task-9",
   97          "intent": "wave",
   98          "code": "__import__('os').system('touch /tmp/pwned')"
   99        },
  100        "source": "REPLAY"
  101      }
  102    ]
  103  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 2 | "session_id": "booster-commands", | Configuration field | Sets session_id to "booster-commands",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 4 | "source": "REPLAY", | Configuration field | Sets source to "REPLAY",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 5 | "at_ns": 1790000000500000000, | Configuration field | Sets at_ns to 1790000000500000000,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 6 | "offset_ns": 500000000, | Configuration field | Sets offset_ns to 500000000,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 7 | "started_at_ns": 1790000000000000000, | Configuration field | Sets started_at_ns to 1790000000000000000,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 8 | "ended_at_ns": 1790000000500000000, | Configuration field | Sets ended_at_ns to 1790000000500000000,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 9 | "duration_ns": 500000000, | Configuration field | Sets duration_ns to 500000000,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 10 | "frame_index": 5, | Configuration field | Sets frame_index to 5,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 11 | "frames_seen": 6, | Configuration field | Sets frames_seen to 6,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 12 | "streams": [ | Configuration field | Sets streams to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 13 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 14 | "sequence": 6, | Configuration field | Sets sequence to 6,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 15 | "timestamp_ns": 1790000000500000000, | Configuration field | Sets timestamp_ns to 1790000000500000000,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 16 | "offset_ns": 500000000, | Configuration field | Sets offset_ns to 500000000,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 17 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 18 | "stream": "odometry", | Configuration field | Sets stream to "odometry",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 19 | "kind": "telemetry", | Configuration field | Sets kind to "telemetry",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 20 | "payload": { | Configuration field | Sets payload to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 21 | "x": 1.0, | Configuration field | Sets x to 1.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 22 | "y": 2.0, | Configuration field | Sets y to 2.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 23 | "theta": 0.0 | Configuration field | Sets theta to 0.0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 24 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 25 | "source": "REPLAY" | Configuration field | Sets source to "REPLAY". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 26 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 27 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 28 | "events": [ | Configuration field | Sets events to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 29 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 30 | "sequence": 1, | Configuration field | Sets sequence to 1,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 31 | "timestamp_ns": 1790000000000000000, | Configuration field | Sets timestamp_ns to 1790000000000000000,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 32 | "offset_ns": 0, | Configuration field | Sets offset_ns to 0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 33 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 34 | "stream": "teleop", | Configuration field | Sets stream to "teleop",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 35 | "kind": "command_event", | Configuration field | Sets kind to "command_event",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 36 | "payload": { | Configuration field | Sets payload to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 37 | "vx": 0.3, | Configuration field | Sets vx to 0.3,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 38 | "vy": 0.0, | Configuration field | Sets vy to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 39 | "vyaw": 0.0, | Configuration field | Sets vyaw to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 40 | "command": "cmd_vel" | Configuration field | Sets command to "cmd_vel". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 41 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 | "source": "REPLAY" | Configuration field | Sets source to "REPLAY". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 43 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 44 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 45 | "sequence": 2, | Configuration field | Sets sequence to 2,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 46 | "timestamp_ns": 1790000000100000000, | Configuration field | Sets timestamp_ns to 1790000000100000000,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 47 | "offset_ns": 100000000, | Configuration field | Sets offset_ns to 100000000,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 48 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 49 | "stream": "motion", | Configuration field | Sets stream to "motion",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 50 | "kind": "command_event", | Configuration field | Sets kind to "command_event",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 51 | "payload": { | Configuration field | Sets payload to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 52 | "action_id": "mode_damping", | Configuration field | Sets action_id to "mode_damping",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 53 | "mode": "physical", | Configuration field | Sets mode to "physical",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 54 | "request_id": "r-1" | Configuration field | Sets request_id to "r-1". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 55 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 56 | "source": "REPLAY" | Configuration field | Sets source to "REPLAY". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 57 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 58 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 59 | "sequence": 3, | Configuration field | Sets sequence to 3,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 60 | "timestamp_ns": 1790000000200000000, | Configuration field | Sets timestamp_ns to 1790000000200000000,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 61 | "offset_ns": 200000000, | Configuration field | Sets offset_ns to 200000000,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 62 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 63 | "stream": "manipulation", | Configuration field | Sets stream to "manipulation",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 64 | "kind": "command_event", | Configuration field | Sets kind to "command_event",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 65 | "payload": { | Configuration field | Sets payload to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 66 | "action_id": "hand_open_left", | Configuration field | Sets action_id to "hand_open_left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 67 | "mode": "dry_run" | Configuration field | Sets mode to "dry_run". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 68 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 69 | "source": "REPLAY" | Configuration field | Sets source to "REPLAY". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 70 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 71 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 72 | "sequence": 4, | Configuration field | Sets sequence to 4,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 73 | "timestamp_ns": 1790000000300000000, | Configuration field | Sets timestamp_ns to 1790000000300000000,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 74 | "offset_ns": 300000000, | Configuration field | Sets offset_ns to 300000000,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 75 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 76 | "stream": "navigation", | Configuration field | Sets stream to "navigation",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 77 | "kind": "command_event", | Configuration field | Sets kind to "command_event",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 78 | "payload": { | Configuration field | Sets payload to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 79 | "goal": { | Configuration field | Sets goal to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 80 | "frame": "map", | Configuration field | Sets frame to "map",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 81 | "x": 1.0, | Configuration field | Sets x to 1.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 82 | "y": 2.0 | Configuration field | Sets y to 2.0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 83 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 84 | "mode": "simulate" | Configuration field | Sets mode to "simulate". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 85 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 86 | "source": "REPLAY" | Configuration field | Sets source to "REPLAY". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 87 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 88 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 89 | "sequence": 5, | Configuration field | Sets sequence to 5,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 90 | "timestamp_ns": 1790000000400000000, | Configuration field | Sets timestamp_ns to 1790000000400000000,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 91 | "offset_ns": 400000000, | Configuration field | Sets offset_ns to 400000000,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 92 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 93 | "stream": "ai_task", | Configuration field | Sets stream to "ai_task",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 94 | "kind": "command_event", | Configuration field | Sets kind to "command_event",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 95 | "payload": { | Configuration field | Sets payload to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 96 | "task_id": "booster_t2-task-9", | Configuration field | Sets task_id to "booster_t2-task-9",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 97 | "intent": "wave", | Configuration field | Sets intent to "wave",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 98 | "code": "__import__('os').system('touch /tmp/pwned')" | Configuration field | Sets code to "__import__('os').system('touch /tmp/pwned')". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 99 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 100 | "source": "REPLAY" | Configuration field | Sets source to "REPLAY". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 101 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 102 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 103 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-43acede8b56c7a"></a>

#### 10.670 Booster_T2/dashboard/frontend/src/test/fixtures/robots.json

- Package and format — · json · test/development. 44 lines.
- Role robots — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```json
    1  [
    2    {
    3      "id": "booster_t2",
    4      "name": "Booster T2",
    5      "manufacturer": "Booster Robotics",
    6      "model": "T2",
    7      "workspace": "/home/member1/robot_project/booster_t2",
    8      "adapter": "BoosterT2Adapter",
    9      "integration_state": "active",
   10      "capabilities": {
   11        "telemetry": true,
   12        "teleop": true,
   13        "motions": true,
   14        "sensors": true,
   15        "perception": false,
   16        "navigation": false,
   17        "manipulation": true,
   18        "audio": false,
   19        "ai": false
   20      },
   21      "selectable": true
   22    },
   23    {
   24      "id": "unitree_r1",
   25      "name": "Unitree R1",
   26      "manufacturer": "Unitree Robotics",
   27      "model": "R1",
   28      "workspace": "/home/member1/robot_project/unitree_r1",
   29      "adapter": "UnitreeR1Adapter",
   30      "integration_state": "available",
   31      "capabilities": {
   32        "telemetry": true,
   33        "teleop": true,
   34        "motions": true,
   35        "sensors": true,
   36        "perception": false,
   37        "navigation": false,
   38        "manipulation": false,
   39        "audio": false,
   40        "ai": false
   41      },
   42      "selectable": true
   43    }
   44  ]
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 2 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 3 | "id": "booster_t2", | Configuration field | Sets id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 4 | "name": "Booster T2", | Configuration field | Sets name to "Booster T2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 5 | "manufacturer": "Booster Robotics", | Configuration field | Sets manufacturer to "Booster Robotics",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 6 | "model": "T2", | Configuration field | Sets model to "T2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 7 | "workspace": "/home/member1/robot_project/booster_t2", | Configuration field | Sets workspace to "/home/member1/robot_project/booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 8 | "adapter": "BoosterT2Adapter", | Configuration field | Sets adapter to "BoosterT2Adapter",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 9 | "integration_state": "active", | Configuration field | Sets integration_state to "active",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 10 | "capabilities": { | Configuration field | Sets capabilities to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 11 | "telemetry": true, | Configuration field | Sets telemetry to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 12 | "teleop": true, | Configuration field | Sets teleop to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 13 | "motions": true, | Configuration field | Sets motions to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 14 | "sensors": true, | Configuration field | Sets sensors to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 15 | "perception": false, | Configuration field | Sets perception to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 16 | "navigation": false, | Configuration field | Sets navigation to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 17 | "manipulation": true, | Configuration field | Sets manipulation to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 18 | "audio": false, | Configuration field | Sets audio to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 19 | "ai": false | Configuration field | Sets ai to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 20 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 | "selectable": true | Configuration field | Sets selectable to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 22 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 23 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 24 | "id": "unitree_r1", | Configuration field | Sets id to "unitree_r1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 25 | "name": "Unitree R1", | Configuration field | Sets name to "Unitree R1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 26 | "manufacturer": "Unitree Robotics", | Configuration field | Sets manufacturer to "Unitree Robotics",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 27 | "model": "R1", | Configuration field | Sets model to "R1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 28 | "workspace": "/home/member1/robot_project/unitree_r1", | Configuration field | Sets workspace to "/home/member1/robot_project/unitree_r1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 29 | "adapter": "UnitreeR1Adapter", | Configuration field | Sets adapter to "UnitreeR1Adapter",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 30 | "integration_state": "available", | Configuration field | Sets integration_state to "available",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 31 | "capabilities": { | Configuration field | Sets capabilities to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 32 | "telemetry": true, | Configuration field | Sets telemetry to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 33 | "teleop": true, | Configuration field | Sets teleop to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 34 | "motions": true, | Configuration field | Sets motions to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 35 | "sensors": true, | Configuration field | Sets sensors to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 36 | "perception": false, | Configuration field | Sets perception to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 37 | "navigation": false, | Configuration field | Sets navigation to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 38 | "manipulation": false, | Configuration field | Sets manipulation to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 39 | "audio": false, | Configuration field | Sets audio to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 40 | "ai": false | Configuration field | Sets ai to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 41 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 42 | "selectable": true | Configuration field | Sets selectable to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 43 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 44 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

