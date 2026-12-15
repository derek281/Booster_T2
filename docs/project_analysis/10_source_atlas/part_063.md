# Source atlas · Part 63

[Complete project analysis](../../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md) · [Section 10 index](../10_source_atlas.md) · [Previous part](part_062.md) · [Next part](part_064.md)

<a id="f-3c6b61fbc664e2"></a>

#### 10.650 Booster_T2/dashboard/frontend/src/test/fixtures/manipulation_booster_dry_run.json

- Package and format — · json · test/development. 692 lines.
- Role manipulation booster dry run — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```json
    1  {
    2    "robot_id": "booster_t2",
    3    "server_time": 1790000000000.0,
    4    "capability": "available",
    5    "supported": true,
    6    "available": true,
    7    "origin": "ROBOT",
    8    "reason": "Booster SDK end-effector actions through the Booster motion path: dry_run",
    9    "execution": {
   10      "dry_run": true,
   11      "software_execution": true,
   12      "simulation": true,
   13      "real_adapter": true,
   14      "physical_execution": false,
   15      "cancel": false,
   16      "detail": "Requests go to the Booster action interface. Simulation runs the action lifecycle without the robot. Hardware adapter: no Booster RPC service is configured for this process; physical execution is disabled by policy. Physical execution is disabled by policy. No cancel: the Booster SDK has none."
   17    },
   18    "arms": [
   19      {
   20        "key": "arm:left",
   21        "label": "Left Arm",
   22        "supported": true,
   23        "available": true,
   24        "state": "LIVE",
   25        "freshness": {
   26          "received": true,
   27          "last_update": 1789999999807.0,
   28          "age_ms": 193,
   29          "stale": false,
   30          "stale_after_ms": 1000
   31        },
   32        "timestamp": 1789999999807.0,
   33        "source": "/low_state",
   34        "origin": "ROBOT",
   35        "reason": "",
   36        "devices": [],
   37        "extensions": {},
   38        "side": "left",
   39        "values": {
   40          "side": "left",
   41          "joints": [
   42            {
   43              "name": "left_shoulder_pitch",
   44              "index": 2,
   45              "group": "Left Arm",
   46              "reported": true,
   47              "position": 0.0,
   48              "velocity": 0.0,
   49              "effort": 0.0,
   50              "temperature_c": 40.0,
   51              "extensions": {
   52                "lost": 1
   53              }
   54            },
   55            {
   56              "name": "left_shoulder_roll",
   57              "index": 3,
   58              "group": "Left Arm",
   59              "reported": true,
   60              "position": 0.0,
   61              "velocity": 0.0,
   62              "effort": 0.0,
   63              "temperature_c": 40.0,
   64              "extensions": {
   65                "lost": 1
   66              }
   67            },
   68            {
   69              "name": "left_elbow_pitch",
   70              "index": 4,
   71              "group": "Left Arm",
   72              "reported": true,
   73              "position": 0.0,
   74              "velocity": 0.0,
   75              "effort": 0.0,
   76              "temperature_c": 40.0,
   77              "extensions": {
   78                "lost": 1
   79              }
   80            },
   81            {
   82              "name": "left_elbow_yaw",
   83              "index": 5,
   84              "group": "Left Arm",
   85              "reported": true,
   86              "position": 0.0,
   87              "velocity": 0.0,
   88              "effort": 0.0,
   89              "temperature_c": 40.0,
   90              "extensions": {
   91                "lost": 1
   92              }
   93            },
   94            {
   95              "name": "left_wrist_pitch",
   96              "index": 6,
   97              "group": "Left Arm",
   98              "reported": true,
   99              "position": 0.0,
  100              "velocity": 0.0,
  101              "effort": 0.0,
  102              "temperature_c": 40.0,
  103              "extensions": {
  104                "lost": 1
  105              }
  106            },
  107            {
  108              "name": "left_wrist_yaw",
  109              "index": 7,
  110              "group": "Left Arm",
  111              "reported": true,
  112              "position": 0.0,
  113              "velocity": 0.0,
  114              "effort": 0.0,
  115              "temperature_c": 40.0,
  116              "extensions": {
  117                "lost": 1
  118              }
  119            },
  120            {
  121              "name": "left_hand_roll",
  122              "index": 8,
  123              "group": "Left Arm",
  124              "reported": true,
  125              "position": 0.0,
  126              "velocity": 0.0,
  127              "effort": 0.0,
  128              "temperature_c": 40.0,
  129              "extensions": {
  130                "lost": 1
  131              }
  132            }
  133          ],
  134          "end_effector": null
  135        }
  136      },
  137      {
  138        "key": "arm:right",
  139        "label": "Right Arm",
  140        "supported": true,
  141        "available": true,
  142        "state": "LIVE",
  143        "freshness": {
  144          "received": true,
  145          "last_update": 1789999999807.0,
  146          "age_ms": 193,
  147          "stale": false,
  148          "stale_after_ms": 1000
  149        },
  150        "timestamp": 1789999999807.0,
  151        "source": "/low_state",
  152        "origin": "ROBOT",
  153        "reason": "",
  154        "devices": [],
  155        "extensions": {},
  156        "side": "right",
  157        "values": {
  158          "side": "right",
  159          "joints": [
  160            {
  161              "name": "right_shoulder_pitch",
  162              "index": 9,
  163              "group": "Right Arm",
  164              "reported": true,
  165              "position": 0.0,
  166              "velocity": 0.0,
  167              "effort": 0.0,
  168              "temperature_c": 40.0,
  169              "extensions": {
  170                "lost": 1
  171              }
  172            },
  173            {
  174              "name": "right_shoulder_roll",
  175              "index": 10,
  176              "group": "Right Arm",
  177              "reported": true,
  178              "position": 0.0,
  179              "velocity": 0.0,
  180              "effort": 0.0,
  181              "temperature_c": 40.0,
  182              "extensions": {
  183                "lost": 1
  184              }
  185            },
  186            {
  187              "name": "right_elbow_pitch",
  188              "index": 11,
  189              "group": "Right Arm",
  190              "reported": true,
  191              "position": 0.0,
  192              "velocity": 0.0,
  193              "effort": 0.0,
  194              "temperature_c": 40.0,
  195              "extensions": {
  196                "lost": 1
  197              }
  198            },
  199            {
  200              "name": "right_elbow_yaw",
  201              "index": 12,
  202              "group": "Right Arm",
  203              "reported": true,
  204              "position": 0.0,
  205              "velocity": 0.0,
  206              "effort": 0.0,
  207              "temperature_c": 40.0,
  208              "extensions": {
  209                "lost": 1
  210              }
  211            },
  212            {
  213              "name": "right_wrist_pitch",
  214              "index": 13,
  215              "group": "Right Arm",
  216              "reported": true,
  217              "position": 0.0,
  218              "velocity": 0.0,
  219              "effort": 0.0,
  220              "temperature_c": 40.0,
  221              "extensions": {
  222                "lost": 1
  223              }
  224            },
  225            {
  226              "name": "right_wrist_yaw",
  227              "index": 14,
  228              "group": "Right Arm",
  229              "reported": true,
  230              "position": 0.0,
  231              "velocity": 0.0,
  232              "effort": 0.0,
  233              "temperature_c": 40.0,
  234              "extensions": {
  235                "lost": 1
  236              }
  237            },
  238            {
  239              "name": "right_hand_roll",
  240              "index": 15,
  241              "group": "Right Arm",
  242              "reported": true,
  243              "position": 0.0,
  244              "velocity": 0.0,
  245              "effort": 0.0,
  246              "temperature_c": 40.0,
  247              "extensions": {
  248                "lost": 1
  249              }
  250            }
  251          ],
  252          "end_effector": null
  253        }
  254      }
  255    ],
  256    "arms_reason": "",
  257    "hands": [
  258      {
  259        "key": "hand:left",
  260        "label": "Left hand / gripper",
  261        "supported": false,
  262        "available": false,
  263        "state": "NOT_REPORTED",
  264        "freshness": null,
  265        "timestamp": null,
  266        "source": null,
  267        "origin": "NONE",
  268        "reason": "Hand / gripper state (rt/booster_hand_data) is not bridged to ROS 2: not published to the dashboard",
  269        "devices": [],
  270        "extensions": {},
  271        "side": "left",
  272        "values": null
  273      },
  274      {
  275        "key": "hand:right",
  276        "label": "Right hand / gripper",
  277        "supported": false,
  278        "available": false,
  279        "state": "NOT_REPORTED",
  280        "freshness": null,
  281        "timestamp": null,
  282        "source": null,
  283        "origin": "NONE",
  284        "reason": "Hand / gripper state (rt/booster_hand_data) is not bridged to ROS 2: not published to the dashboard",
  285        "devices": [],
  286        "extensions": {},
  287        "side": "right",
  288        "values": null
  289      }
  290    ],
  291    "hands_reason": "",
  292    "activity": {
  293      "key": "activity",
  294      "label": "Manipulation activity",
  295      "supported": false,
  296      "available": false,
  297      "state": "NOT_REPORTED",
  298      "freshness": null,
  299      "timestamp": null,
  300      "source": null,
  301      "origin": "NONE",
  302      "reason": "The Booster ROS 2 interface reports no manipulation task state",
  303      "devices": [],
  304      "extensions": {},
  305      "side": null,
  306      "values": null
  307    },
  308    "targets": {
  309      "key": "targets",
  310      "label": "Object targets",
  311      "supported": false,
  312      "available": false,
  313      "state": "NOT_REPORTED",
  314      "freshness": null,
  315      "timestamp": null,
  316      "source": null,
  317      "origin": "NONE",
  318      "reason": "No object source: No perception pipeline publishes results: the Booster SDK VisionClient (object / face detection) supports K1 and T1 only, not T2; a project pipeline is not built yet",
  319      "devices": [],
  320      "extensions": {},
  321      "side": null,
  322      "values": null
  323    },
  324    "perception": {
  325      "state": "NOT_REPORTED",
  326      "available": false,
  327      "source": null,
  328      "reason": "No perception pipeline publishes results: the Booster SDK VisionClient (object / face detection) supports K1 and T1 only, not T2; a project pipeline is not built yet"
  329    },
  330    "actions": [
  331      {
  332        "id": "hand_ee_move",
  333        "label": "Hand End-Effector Move",
  334        "kind": "cartesian",
  335        "effector": "arm",
  336        "side": null,
  337        "group": "Cartesian Control",
  338        "description": "Cartesian single-hand motion",
  339        "availability": "UNAVAILABLE",
  340        "availability_detail": "Not supported on T2 (SDK 1.7.3)",
  341        "modes": [],
  342        "mode_detail": null,
  343        "param": null,
  344        "requirement": null,
  345        "hazard": null,
  346        "protected": false,
  347        "extensions": {
  348          "t2_support": "NOT_T2_SUPPORTED",
  349          "sdk_call": "MoveHandEndEffector / V2",
  350          "section": "Section 21"
  351        }
  352      },
  353      {
  354        "id": "dual_hand_ee_move",
  355        "label": "Dual-Hand End-Effector Move",
  356        "kind": "cartesian",
  357        "effector": "arm",
  358        "side": null,
  359        "group": "Cartesian Control",
  360        "description": "Cartesian dual-hand motion",
  361        "availability": "UNAVAILABLE",
  362        "availability_detail": "Not supported on T2 (SDK 1.7.3)",
  363        "modes": [],
  364        "mode_detail": null,
  365        "param": null,
  366        "requirement": null,
  367        "hazard": null,
  368        "protected": false,
  369        "extensions": {
  370          "t2_support": "NOT_T2_SUPPORTED",
  371          "sdk_call": "MoveDualHandEndEffector",
  372          "section": "Section 21"
  373        }
  374      },
  375      {
  376        "id": "hand_ee_stop",
  377        "label": "Stop Hand End-Effector",
  378        "kind": "stop",
  379        "effector": "arm",
  380        "side": null,
  381        "group": "Cartesian Control",
  382        "description": "Stop the K1/T1 Cartesian planner",
  383        "availability": "UNAVAILABLE",
  384        "availability_detail": "Not supported on T2 (SDK 1.7.3)",
  385        "modes": [],
  386        "mode_detail": null,
  387        "param": null,
  388        "requirement": null,
  389        "hazard": null,
  390        "protected": false,
  391        "extensions": {
  392          "t2_support": "NOT_T2_SUPPORTED",
  393          "sdk_call": "StopHandEndEffector",
  394          "section": "Section 21"
  395        }
  396      },
  397      {
  398        "id": "upper_body_custom",
  399        "label": "Upper-Body Custom Control",
  400        "kind": "custom",
  401        "effector": "arm",
  402        "side": null,
  403        "group": "Custom Control",
  404        "description": "Direct upper-body control",
  405        "availability": "UNAVAILABLE",
  406        "availability_detail": "Excluded by project policy",
  407        "modes": [],
  408        "mode_detail": null,
  409        "param": null,
  410        "requirement": null,
  411        "hazard": null,
  412        "protected": false,
  413        "extensions": {
  414          "t2_support": "EXCLUDED_BY_POLICY",
  415          "sdk_call": "UpperBodyCustomControl",
  416          "section": "Section 24"
  417        }
  418      },
  419      {
  420        "id": "gripper_open_left",
  421        "label": "Open Left",
  422        "kind": "open",
  423        "effector": "gripper",
  424        "side": "left",
  425        "group": "Gripper",
  426        "description": "Open the left gripper (position mode)",
  427        "availability": "DRY_RUN",
  428        "availability_detail": "T2-supported: dry-run validation only",
  429        "modes": [
  430          "dry_run"
  431        ],
  432        "mode_detail": "Not an approved Booster action: dry run only.",
  433        "param": null,
  434        "requirement": "Gripper end effector installed (JZ / YS gripper variant)",
  435        "hazard": null,
  436        "protected": false,
  437        "extensions": {
  438          "t2_support": "SUPPORTED",
  439          "sdk_call": "ControlGripper(LEFT, POSITION)",
  440          "section": "Section 22"
  441        }
  442      },
  443      {
  444        "id": "gripper_close_left",
  445        "label": "Close Left",
  446        "kind": "close",
  447        "effector": "gripper",
  448        "side": "left",
  449        "group": "Gripper",
  450        "description": "Close the left gripper (position mode)",
  451        "availability": "DRY_RUN",
  452        "availability_detail": "T2-supported: dry-run validation only",
  453        "modes": [
  454          "dry_run"
  455        ],
  456        "mode_detail": "Not an approved Booster action: dry run only.",
  457        "param": null,
  458        "requirement": "Gripper end effector installed (JZ / YS gripper variant)",
  459        "hazard": null,
  460        "protected": false,
  461        "extensions": {
  462          "t2_support": "SUPPORTED",
  463          "sdk_call": "ControlGripper(LEFT, POSITION)",
  464          "section": "Section 22"
  465        }
  466      },
  467      {
  468        "id": "gripper_open_right",
  469        "label": "Open Right",
  470        "kind": "open",
  471        "effector": "gripper",
  472        "side": "right",
  473        "group": "Gripper",
  474        "description": "Open the right gripper (position mode)",
  475        "availability": "DRY_RUN",
  476        "availability_detail": "T2-supported: dry-run validation only",
  477        "modes": [
  478          "dry_run"
  479        ],
  480        "mode_detail": "Not an approved Booster action: dry run only.",
  481        "param": null,
  482        "requirement": "Gripper end effector installed (JZ / YS gripper variant)",
  483        "hazard": null,
  484        "protected": false,
  485        "extensions": {
  486          "t2_support": "SUPPORTED",
  487          "sdk_call": "ControlGripper(RIGHT, POSITION)",
  488          "section": "Section 22"
  489        }
  490      },
  491      {
  492        "id": "gripper_close_right",
  493        "label": "Close Right",
  494        "kind": "close",
  495        "effector": "gripper",
  496        "side": "right",
  497        "group": "Gripper",
  498        "description": "Close the right gripper (position mode)",
  499        "availability": "DRY_RUN",
  500        "availability_detail": "T2-supported: dry-run validation only",
  501        "modes": [
  502          "dry_run"
  503        ],
  504        "mode_detail": "Not an approved Booster action: dry run only.",
  505        "param": null,
  506        "requirement": "Gripper end effector installed (JZ / YS gripper variant)",
  507        "hazard": null,
  508        "protected": false,
  509        "extensions": {
  510          "t2_support": "SUPPORTED",
  511          "sdk_call": "ControlGripper(RIGHT, POSITION)",
  512          "section": "Section 22"
  513        }
  514      },
  515      {
  516        "id": "hand_open_left",
  517        "label": "Open Left Hand",
  518        "kind": "open",
  519        "effector": "dexterous_hand",
  520        "side": "left",
  521        "group": "Dexterous Hand",
  522        "description": "Open the left hand (all axes)",
  523        "availability": "DRY_RUN",
  524        "availability_detail": "T2-supported: dry-run validation only",
  525        "modes": [
  526          "dry_run"
  527        ],
  528        "mode_detail": "Not an approved Booster action: dry run only.",
  529        "param": null,
  530        "requirement": "Dexterous hand installed and hand type verified (Section 23)",
  531        "hazard": null,
  532        "protected": false,
  533        "extensions": {
  534          "t2_support": "SUPPORTED",
  535          "sdk_call": "ControlDexterousHand(LEFT, ...)",
  536          "section": "Section 23"
  537        }
  538      },
  539      {
  540        "id": "hand_close_left",
  541        "label": "Close Left Hand",
  542        "kind": "close",
  543        "effector": "dexterous_hand",
  544        "side": "left",
  545        "group": "Dexterous Hand",
  546        "description": "Close the left hand (all axes)",
  547        "availability": "DRY_RUN",
  548        "availability_detail": "T2-supported: dry-run validation only",
  549        "modes": [
  550          "dry_run"
  551        ],
  552        "mode_detail": "Not an approved Booster action: dry run only.",
  553        "param": null,
  554        "requirement": "Dexterous hand installed and hand type verified (Section 23)",
  555        "hazard": null,
  556        "protected": false,
  557        "extensions": {
  558          "t2_support": "SUPPORTED",
  559          "sdk_call": "ControlDexterousHand(LEFT, ...)",
  560          "section": "Section 23"
  561        }
  562      },
  563      {
  564        "id": "hand_open_right",
  565        "label": "Open Right Hand",
  566        "kind": "open",
  567        "effector": "dexterous_hand",
  568        "side": "right",
  569        "group": "Dexterous Hand",
  570        "description": "Open the right hand (all axes)",
  571        "availability": "DRY_RUN",
  572        "availability_detail": "T2-supported: dry-run validation only",
  573        "modes": [
  574          "dry_run"
  575        ],
  576        "mode_detail": "Not an approved Booster action: dry run only.",
  577        "param": null,
  578        "requirement": "Dexterous hand installed and hand type verified (Section 23)",
  579        "hazard": null,
  580        "protected": false,
  581        "extensions": {
  582          "t2_support": "SUPPORTED",
  583          "sdk_call": "ControlDexterousHand(RIGHT, ...)",
  584          "section": "Section 23"
  585        }
  586      },
  587      {
  588        "id": "hand_close_right",
  589        "label": "Close Right Hand",
  590        "kind": "close",
  591        "effector": "dexterous_hand",
  592        "side": "right",
  593        "group": "Dexterous Hand",
  594        "description": "Close the right hand (all axes)",
  595        "availability": "DRY_RUN",
  596        "availability_detail": "T2-supported: dry-run validation only",
  597        "modes": [
  598          "dry_run"
  599        ],
  600        "mode_detail": "Not an approved Booster action: dry run only.",
  601        "param": null,
  602        "requirement": "Dexterous hand installed and hand type verified (Section 23)",
  603        "hazard": null,
  604        "protected": false,
  605        "extensions": {
  606          "t2_support": "SUPPORTED",
  607          "sdk_call": "ControlDexterousHand(RIGHT, ...)",
  608          "section": "Section 23"
  609        }
  610      },
  611      {
  612        "id": "hand_grasp_left",
  613        "label": "Custom Grasp Left Hand",
  614        "kind": "grasp",
  615        "effector": "dexterous_hand",
  616        "side": "left",
  617        "group": "Dexterous Hand",
  618        "description": "Close all axes of the left hand to a set closure (0 open, 1 closed)",
  619        "availability": "DRY_RUN",
  620        "availability_detail": "T2-supported: dry-run validation only",
  621        "modes": [
  622          "dry_run"
  623        ],
  624        "mode_detail": "Not an approved Booster action: dry run only.",
  625        "param": "closure",
  626        "requirement": "Dexterous hand installed and hand type verified (Section 23)",
  627        "hazard": null,
  628        "protected": false,
  629        "extensions": {
  630          "t2_support": "SUPPORTED",
  631          "sdk_call": "ControlDexterousHand(LEFT, finger angles)",
  632          "section": "Section 23"
  633        }
  634      },
  635      {
  636        "id": "hand_grasp_right",
  637        "label": "Custom Grasp Right Hand",
  638        "kind": "grasp",
  639        "effector": "dexterous_hand",
  640        "side": "right",
  641        "group": "Dexterous Hand",
  642        "description": "Close all axes of the right hand to a set closure (0 open, 1 closed)",
  643        "availability": "DRY_RUN",
  644        "availability_detail": "T2-supported: dry-run validation only",
  645        "modes": [
  646          "dry_run"
  647        ],
  648        "mode_detail": "Not an approved Booster action: dry run only.",
  649        "param": "closure",
  650        "requirement": "Dexterous hand installed and hand type verified (Section 23)",
  651        "hazard": null,
  652        "protected": false,
  653        "extensions": {
  654          "t2_support": "SUPPORTED",
  655          "sdk_call": "ControlDexterousHand(RIGHT, finger angles)",
  656          "section": "Section 23"
  657        }
  658      }
  659    ],
  660    "actions_reason": "",
  661    "commands": {
  662      "supported": true,
  663      "modes": [
  664        "dry_run"
  665      ],
  666      "detail": "Booster SDK end-effector actions through the Booster motion path: dry_run"
  667    },
  668    "last_request": null,
  669    "issues": [
  670      {
  671        "code": "end_effector_unverified",
  672        "severity": "info",
  673        "message": "Which end effector is installed (gripper or dexterous hand) is not verified by the dashboard"
  674      },
  675      {
  676        "code": "hand_state_not_reported",
  677        "severity": "info",
  678        "message": "Hand / gripper state (rt/booster_hand_data) is not bridged to ROS 2: not published to the dashboard"
  679      },
  680      {
  681        "code": "no_simulation",
  682        "severity": "info",
  683        "message": "Simulation is not offered: hand and gripper actions are not approved in the Booster action port"
  684      },
  685      {
  686        "code": "no_object_source",
  687        "severity": "info",
  688        "message": "No object targets: No object source: No perception pipeline publishes results: the Booster SDK VisionClient (object / face detection) supports K1 and T1 only, not T2; a project pipeline is not built yet"
  689      }
  690    ],
  691    "extensions": {}
  692  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 2 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3 | "server_time": 1790000000000.0, | Configuration field | Sets server_time to 1790000000000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 4 | "capability": "available", | Configuration field | Sets capability to "available",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 5 | "supported": true, | Configuration field | Sets supported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 6 | "available": true, | Configuration field | Sets available to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 7 | "origin": "ROBOT", | Configuration field | Sets origin to "ROBOT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 8 | "reason": "Booster SDK end-effector actions through the Booster motion path: dry_run", | Configuration field | Sets reason to "Booster SDK end-effector actions through the Booster motion path: dry_run",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 9 | "execution": { | Configuration field | Sets execution to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 10 | "dry_run": true, | Configuration field | Sets dry_run to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 11 | "software_execution": true, | Configuration field | Sets software_execution to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 12 | "simulation": true, | Configuration field | Sets simulation to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 13 | "real_adapter": true, | Configuration field | Sets real_adapter to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 14 | "physical_execution": false, | Configuration field | Sets physical_execution to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 15 | "cancel": false, | Configuration field | Sets cancel to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 16 | "detail": "Requests go to the Booster action interface. Simulation runs the action lifecycle without the robot. Hardware adapter: no Booster RPC service is configured for this process; physical execution is disabled by policy. Physical execution is disabled by policy. No cancel: the Booster SDK has none." | Configuration field | Sets detail to "Requests go to the Booster action interface. Simulation runs the action lifecycle without the robot. Hardware adapter: no Booster RPC serv…. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 17 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 | "arms": [ | Configuration field | Sets arms to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 19 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 | "key": "arm:left", | Configuration field | Sets key to "arm:left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 21 | "label": "Left Arm", | Configuration field | Sets label to "Left Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 22 | "supported": true, | Configuration field | Sets supported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 23 | "available": true, | Configuration field | Sets available to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 24 | "state": "LIVE", | Configuration field | Sets state to "LIVE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 25 | "freshness": { | Configuration field | Sets freshness to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 26 | "received": true, | Configuration field | Sets received to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 27 | "last_update": 1789999999807.0, | Configuration field | Sets last_update to 1789999999807.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 28 | "age_ms": 193, | Configuration field | Sets age_ms to 193,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 29 | "stale": false, | Configuration field | Sets stale to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 30 | "stale_after_ms": 1000 | Configuration field | Sets stale_after_ms to 1000. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 31 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 32 | "timestamp": 1789999999807.0, | Configuration field | Sets timestamp to 1789999999807.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 33 | "source": "/low_state", | Configuration field | Sets source to "/low_state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 34 | "origin": "ROBOT", | Configuration field | Sets origin to "ROBOT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 35 | "reason": "", | Configuration field | Sets reason to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 36 | "devices": [], | Configuration field | Sets devices to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 37 | "extensions": {}, | Configuration field | Sets extensions to {},. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 38 | "side": "left", | Configuration field | Sets side to "left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 39 | "values": { | Configuration field | Sets values to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 40 | "side": "left", | Configuration field | Sets side to "left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 41 | "joints": [ | Configuration field | Sets joints to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 42 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 43 | "name": "left_shoulder_pitch", | Configuration field | Sets name to "left_shoulder_pitch",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 44 | "index": 2, | Configuration field | Sets index to 2,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 45 | "group": "Left Arm", | Configuration field | Sets group to "Left Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 46 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 47 | "position": 0.0, | Configuration field | Sets position to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 48 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 49 | "effort": 0.0, | Configuration field | Sets effort to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 50 | "temperature_c": 40.0, | Configuration field | Sets temperature_c to 40.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 51 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 52 | "lost": 1 | Configuration field | Sets lost to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 53 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 54 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 55 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 56 | "name": "left_shoulder_roll", | Configuration field | Sets name to "left_shoulder_roll",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 57 | "index": 3, | Configuration field | Sets index to 3,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 58 | "group": "Left Arm", | Configuration field | Sets group to "Left Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 59 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 60 | "position": 0.0, | Configuration field | Sets position to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 61 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 62 | "effort": 0.0, | Configuration field | Sets effort to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 63 | "temperature_c": 40.0, | Configuration field | Sets temperature_c to 40.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 64 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 65 | "lost": 1 | Configuration field | Sets lost to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 66 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 67 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 68 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 69 | "name": "left_elbow_pitch", | Configuration field | Sets name to "left_elbow_pitch",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 70 | "index": 4, | Configuration field | Sets index to 4,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 71 | "group": "Left Arm", | Configuration field | Sets group to "Left Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 72 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 73 | "position": 0.0, | Configuration field | Sets position to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 74 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 75 | "effort": 0.0, | Configuration field | Sets effort to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 76 | "temperature_c": 40.0, | Configuration field | Sets temperature_c to 40.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 77 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 78 | "lost": 1 | Configuration field | Sets lost to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 79 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 80 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 81 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 82 | "name": "left_elbow_yaw", | Configuration field | Sets name to "left_elbow_yaw",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 83 | "index": 5, | Configuration field | Sets index to 5,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 84 | "group": "Left Arm", | Configuration field | Sets group to "Left Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 85 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 86 | "position": 0.0, | Configuration field | Sets position to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 87 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 88 | "effort": 0.0, | Configuration field | Sets effort to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 89 | "temperature_c": 40.0, | Configuration field | Sets temperature_c to 40.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 90 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 91 | "lost": 1 | Configuration field | Sets lost to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 92 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 93 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 94 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 95 | "name": "left_wrist_pitch", | Configuration field | Sets name to "left_wrist_pitch",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 96 | "index": 6, | Configuration field | Sets index to 6,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 97 | "group": "Left Arm", | Configuration field | Sets group to "Left Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 98 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 99 | "position": 0.0, | Configuration field | Sets position to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 100 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 101 | "effort": 0.0, | Configuration field | Sets effort to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 102 | "temperature_c": 40.0, | Configuration field | Sets temperature_c to 40.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 103 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 104 | "lost": 1 | Configuration field | Sets lost to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 105 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 106 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 107 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 108 | "name": "left_wrist_yaw", | Configuration field | Sets name to "left_wrist_yaw",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 109 | "index": 7, | Configuration field | Sets index to 7,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 110 | "group": "Left Arm", | Configuration field | Sets group to "Left Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 111 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 112 | "position": 0.0, | Configuration field | Sets position to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 113 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 114 | "effort": 0.0, | Configuration field | Sets effort to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 115 | "temperature_c": 40.0, | Configuration field | Sets temperature_c to 40.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 116 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 117 | "lost": 1 | Configuration field | Sets lost to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 118 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 119 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 120 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 121 | "name": "left_hand_roll", | Configuration field | Sets name to "left_hand_roll",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 122 | "index": 8, | Configuration field | Sets index to 8,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 123 | "group": "Left Arm", | Configuration field | Sets group to "Left Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 124 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 125 | "position": 0.0, | Configuration field | Sets position to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 126 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 127 | "effort": 0.0, | Configuration field | Sets effort to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 128 | "temperature_c": 40.0, | Configuration field | Sets temperature_c to 40.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 129 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 130 | "lost": 1 | Configuration field | Sets lost to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 131 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 132 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 133 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 134 | "end_effector": null | Configuration field | Sets end_effector to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 135 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 136 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 137 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 138 | "key": "arm:right", | Configuration field | Sets key to "arm:right",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 139 | "label": "Right Arm", | Configuration field | Sets label to "Right Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 140 | "supported": true, | Configuration field | Sets supported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 141 | "available": true, | Configuration field | Sets available to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 142 | "state": "LIVE", | Configuration field | Sets state to "LIVE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 143 | "freshness": { | Configuration field | Sets freshness to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 144 | "received": true, | Configuration field | Sets received to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 145 | "last_update": 1789999999807.0, | Configuration field | Sets last_update to 1789999999807.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 146 | "age_ms": 193, | Configuration field | Sets age_ms to 193,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 147 | "stale": false, | Configuration field | Sets stale to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 148 | "stale_after_ms": 1000 | Configuration field | Sets stale_after_ms to 1000. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 149 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 150 | "timestamp": 1789999999807.0, | Configuration field | Sets timestamp to 1789999999807.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 151 | "source": "/low_state", | Configuration field | Sets source to "/low_state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 152 | "origin": "ROBOT", | Configuration field | Sets origin to "ROBOT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 153 | "reason": "", | Configuration field | Sets reason to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 154 | "devices": [], | Configuration field | Sets devices to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 155 | "extensions": {}, | Configuration field | Sets extensions to {},. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 156 | "side": "right", | Configuration field | Sets side to "right",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 157 | "values": { | Configuration field | Sets values to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 158 | "side": "right", | Configuration field | Sets side to "right",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 159 | "joints": [ | Configuration field | Sets joints to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 160 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 161 | "name": "right_shoulder_pitch", | Configuration field | Sets name to "right_shoulder_pitch",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 162 | "index": 9, | Configuration field | Sets index to 9,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 163 | "group": "Right Arm", | Configuration field | Sets group to "Right Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 164 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 165 | "position": 0.0, | Configuration field | Sets position to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 166 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 167 | "effort": 0.0, | Configuration field | Sets effort to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 168 | "temperature_c": 40.0, | Configuration field | Sets temperature_c to 40.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 169 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 170 | "lost": 1 | Configuration field | Sets lost to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 171 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 172 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 173 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 174 | "name": "right_shoulder_roll", | Configuration field | Sets name to "right_shoulder_roll",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 175 | "index": 10, | Configuration field | Sets index to 10,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 176 | "group": "Right Arm", | Configuration field | Sets group to "Right Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 177 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 178 | "position": 0.0, | Configuration field | Sets position to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 179 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 180 | "effort": 0.0, | Configuration field | Sets effort to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 181 | "temperature_c": 40.0, | Configuration field | Sets temperature_c to 40.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 182 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 183 | "lost": 1 | Configuration field | Sets lost to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 184 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 185 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 186 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 187 | "name": "right_elbow_pitch", | Configuration field | Sets name to "right_elbow_pitch",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 188 | "index": 11, | Configuration field | Sets index to 11,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 189 | "group": "Right Arm", | Configuration field | Sets group to "Right Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 190 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 191 | "position": 0.0, | Configuration field | Sets position to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 192 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 193 | "effort": 0.0, | Configuration field | Sets effort to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 194 | "temperature_c": 40.0, | Configuration field | Sets temperature_c to 40.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 195 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 196 | "lost": 1 | Configuration field | Sets lost to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 197 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 198 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 199 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 200 | "name": "right_elbow_yaw", | Configuration field | Sets name to "right_elbow_yaw",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 201 | "index": 12, | Configuration field | Sets index to 12,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 202 | "group": "Right Arm", | Configuration field | Sets group to "Right Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 203 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 204 | "position": 0.0, | Configuration field | Sets position to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 205 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 206 | "effort": 0.0, | Configuration field | Sets effort to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 207 | "temperature_c": 40.0, | Configuration field | Sets temperature_c to 40.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 208 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 209 | "lost": 1 | Configuration field | Sets lost to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 210 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 211 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 212 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 213 | "name": "right_wrist_pitch", | Configuration field | Sets name to "right_wrist_pitch",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 214 | "index": 13, | Configuration field | Sets index to 13,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 215 | "group": "Right Arm", | Configuration field | Sets group to "Right Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 216 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 217 | "position": 0.0, | Configuration field | Sets position to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 218 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 219 | "effort": 0.0, | Configuration field | Sets effort to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 220 | "temperature_c": 40.0, | Configuration field | Sets temperature_c to 40.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 221 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 222 | "lost": 1 | Configuration field | Sets lost to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 223 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 224 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 225 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 226 | "name": "right_wrist_yaw", | Configuration field | Sets name to "right_wrist_yaw",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 227 | "index": 14, | Configuration field | Sets index to 14,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 228 | "group": "Right Arm", | Configuration field | Sets group to "Right Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 229 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 230 | "position": 0.0, | Configuration field | Sets position to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 231 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 232 | "effort": 0.0, | Configuration field | Sets effort to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 233 | "temperature_c": 40.0, | Configuration field | Sets temperature_c to 40.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 234 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 235 | "lost": 1 | Configuration field | Sets lost to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 236 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 237 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 238 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 239 | "name": "right_hand_roll", | Configuration field | Sets name to "right_hand_roll",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 240 | "index": 15, | Configuration field | Sets index to 15,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 241 | "group": "Right Arm", | Configuration field | Sets group to "Right Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 242 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 243 | "position": 0.0, | Configuration field | Sets position to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 244 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 245 | "effort": 0.0, | Configuration field | Sets effort to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 246 | "temperature_c": 40.0, | Configuration field | Sets temperature_c to 40.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 247 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 248 | "lost": 1 | Configuration field | Sets lost to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 249 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 250 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 251 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 252 | "end_effector": null | Configuration field | Sets end_effector to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 253 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 254 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 255 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 256 | "arms_reason": "", | Configuration field | Sets arms_reason to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 257 | "hands": [ | Configuration field | Sets hands to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 258 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 259 | "key": "hand:left", | Configuration field | Sets key to "hand:left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 260 | "label": "Left hand / gripper", | Configuration field | Sets label to "Left hand / gripper",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 261 | "supported": false, | Configuration field | Sets supported to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 262 | "available": false, | Configuration field | Sets available to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 263 | "state": "NOT_REPORTED", | Configuration field | Sets state to "NOT_REPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 264 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 265 | "timestamp": null, | Configuration field | Sets timestamp to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 266 | "source": null, | Configuration field | Sets source to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 267 | "origin": "NONE", | Configuration field | Sets origin to "NONE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 268 | "reason": "Hand / gripper state (rt/booster_hand_data) is not bridged to ROS 2: not published to the dashboard", | Configuration field | Sets reason to "Hand / gripper state (rt/booster_hand_data) is not bridged to ROS 2: not published to the dashboard",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 269 | "devices": [], | Configuration field | Sets devices to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 270 | "extensions": {}, | Configuration field | Sets extensions to {},. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 271 | "side": "left", | Configuration field | Sets side to "left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 272 | "values": null | Configuration field | Sets values to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 273 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 274 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 275 | "key": "hand:right", | Configuration field | Sets key to "hand:right",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 276 | "label": "Right hand / gripper", | Configuration field | Sets label to "Right hand / gripper",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 277 | "supported": false, | Configuration field | Sets supported to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 278 | "available": false, | Configuration field | Sets available to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 279 | "state": "NOT_REPORTED", | Configuration field | Sets state to "NOT_REPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 280 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 281 | "timestamp": null, | Configuration field | Sets timestamp to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 282 | "source": null, | Configuration field | Sets source to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 283 | "origin": "NONE", | Configuration field | Sets origin to "NONE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 284 | "reason": "Hand / gripper state (rt/booster_hand_data) is not bridged to ROS 2: not published to the dashboard", | Configuration field | Sets reason to "Hand / gripper state (rt/booster_hand_data) is not bridged to ROS 2: not published to the dashboard",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 285 | "devices": [], | Configuration field | Sets devices to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 286 | "extensions": {}, | Configuration field | Sets extensions to {},. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 287 | "side": "right", | Configuration field | Sets side to "right",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 288 | "values": null | Configuration field | Sets values to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 289 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 290 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 291 | "hands_reason": "", | Configuration field | Sets hands_reason to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 292 | "activity": { | Configuration field | Sets activity to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 293 | "key": "activity", | Configuration field | Sets key to "activity",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 294 | "label": "Manipulation activity", | Configuration field | Sets label to "Manipulation activity",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 295 | "supported": false, | Configuration field | Sets supported to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 296 | "available": false, | Configuration field | Sets available to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 297 | "state": "NOT_REPORTED", | Configuration field | Sets state to "NOT_REPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 298 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 299 | "timestamp": null, | Configuration field | Sets timestamp to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 300 | "source": null, | Configuration field | Sets source to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 301 | "origin": "NONE", | Configuration field | Sets origin to "NONE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 302 | "reason": "The Booster ROS 2 interface reports no manipulation task state", | Configuration field | Sets reason to "The Booster ROS 2 interface reports no manipulation task state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 303 | "devices": [], | Configuration field | Sets devices to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 304 | "extensions": {}, | Configuration field | Sets extensions to {},. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 305 | "side": null, | Configuration field | Sets side to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 306 | "values": null | Configuration field | Sets values to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 307 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 308 | "targets": { | Configuration field | Sets targets to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 309 | "key": "targets", | Configuration field | Sets key to "targets",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 310 | "label": "Object targets", | Configuration field | Sets label to "Object targets",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 311 | "supported": false, | Configuration field | Sets supported to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 312 | "available": false, | Configuration field | Sets available to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 313 | "state": "NOT_REPORTED", | Configuration field | Sets state to "NOT_REPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 314 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 315 | "timestamp": null, | Configuration field | Sets timestamp to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 316 | "source": null, | Configuration field | Sets source to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 317 | "origin": "NONE", | Configuration field | Sets origin to "NONE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 318 | "reason": "No object source: No perception pipeline publishes results: the Booster SDK VisionClient (object / face detection) supports K1 and T1 only, not T2; a project pipeline is not built yet", | Configuration field | Sets reason to "No object source: No perception pipeline publishes results: the Booster SDK VisionClient (object / face detection) supports K1 and T1 only…. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 319 | "devices": [], | Configuration field | Sets devices to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 320 | "extensions": {}, | Configuration field | Sets extensions to {},. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 321 | "side": null, | Configuration field | Sets side to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 322 | "values": null | Configuration field | Sets values to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 323 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 324 | "perception": { | Configuration field | Sets perception to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 325 | "state": "NOT_REPORTED", | Configuration field | Sets state to "NOT_REPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 326 | "available": false, | Configuration field | Sets available to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 327 | "source": null, | Configuration field | Sets source to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 328 | "reason": "No perception pipeline publishes results: the Booster SDK VisionClient (object / face detection) supports K1 and T1 only, not T2; a project pipeline is not built yet" | Configuration field | Sets reason to "No perception pipeline publishes results: the Booster SDK VisionClient (object / face detection) supports K1 and T1 only, not T2; a projec…. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 329 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 330 | "actions": [ | Configuration field | Sets actions to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 331 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 332 | "id": "hand_ee_move", | Configuration field | Sets id to "hand_ee_move",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 333 | "label": "Hand End-Effector Move", | Configuration field | Sets label to "Hand End-Effector Move",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 334 | "kind": "cartesian", | Configuration field | Sets kind to "cartesian",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 335 | "effector": "arm", | Configuration field | Sets effector to "arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 336 | "side": null, | Configuration field | Sets side to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 337 | "group": "Cartesian Control", | Configuration field | Sets group to "Cartesian Control",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 338 | "description": "Cartesian single-hand motion", | Configuration field | Sets description to "Cartesian single-hand motion",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 339 | "availability": "UNAVAILABLE", | Configuration field | Sets availability to "UNAVAILABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 340 | "availability_detail": "Not supported on T2 (SDK 1.7.3)", | Configuration field | Sets availability_detail to "Not supported on T2 (SDK 1.7.3)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 341 | "modes": [], | Configuration field | Sets modes to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 342 | "mode_detail": null, | Configuration field | Sets mode_detail to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 343 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 344 | "requirement": null, | Configuration field | Sets requirement to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 345 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 346 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 347 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 348 | "t2_support": "NOT_T2_SUPPORTED", | Configuration field | Sets t2_support to "NOT_T2_SUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 349 | "sdk_call": "MoveHandEndEffector / V2", | Configuration field | Sets sdk_call to "MoveHandEndEffector / V2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 350 | "section": "Section 21" | Configuration field | Sets section to "Section 21". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 351 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 352 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 353 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 354 | "id": "dual_hand_ee_move", | Configuration field | Sets id to "dual_hand_ee_move",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 355 | "label": "Dual-Hand End-Effector Move", | Configuration field | Sets label to "Dual-Hand End-Effector Move",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 356 | "kind": "cartesian", | Configuration field | Sets kind to "cartesian",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 357 | "effector": "arm", | Configuration field | Sets effector to "arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 358 | "side": null, | Configuration field | Sets side to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 359 | "group": "Cartesian Control", | Configuration field | Sets group to "Cartesian Control",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 360 | "description": "Cartesian dual-hand motion", | Configuration field | Sets description to "Cartesian dual-hand motion",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 361 | "availability": "UNAVAILABLE", | Configuration field | Sets availability to "UNAVAILABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 362 | "availability_detail": "Not supported on T2 (SDK 1.7.3)", | Configuration field | Sets availability_detail to "Not supported on T2 (SDK 1.7.3)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 363 | "modes": [], | Configuration field | Sets modes to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 364 | "mode_detail": null, | Configuration field | Sets mode_detail to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 365 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 366 | "requirement": null, | Configuration field | Sets requirement to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 367 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 368 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 369 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 370 | "t2_support": "NOT_T2_SUPPORTED", | Configuration field | Sets t2_support to "NOT_T2_SUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 371 | "sdk_call": "MoveDualHandEndEffector", | Configuration field | Sets sdk_call to "MoveDualHandEndEffector",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 372 | "section": "Section 21" | Configuration field | Sets section to "Section 21". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 373 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 374 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 375 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 376 | "id": "hand_ee_stop", | Configuration field | Sets id to "hand_ee_stop",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 377 | "label": "Stop Hand End-Effector", | Configuration field | Sets label to "Stop Hand End-Effector",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 378 | "kind": "stop", | Configuration field | Sets kind to "stop",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 379 | "effector": "arm", | Configuration field | Sets effector to "arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 380 | "side": null, | Configuration field | Sets side to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 381 | "group": "Cartesian Control", | Configuration field | Sets group to "Cartesian Control",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 382 | "description": "Stop the K1/T1 Cartesian planner", | Configuration field | Sets description to "Stop the K1/T1 Cartesian planner",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 383 | "availability": "UNAVAILABLE", | Configuration field | Sets availability to "UNAVAILABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 384 | "availability_detail": "Not supported on T2 (SDK 1.7.3)", | Configuration field | Sets availability_detail to "Not supported on T2 (SDK 1.7.3)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 385 | "modes": [], | Configuration field | Sets modes to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 386 | "mode_detail": null, | Configuration field | Sets mode_detail to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 387 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 388 | "requirement": null, | Configuration field | Sets requirement to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 389 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 390 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 391 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 392 | "t2_support": "NOT_T2_SUPPORTED", | Configuration field | Sets t2_support to "NOT_T2_SUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 393 | "sdk_call": "StopHandEndEffector", | Configuration field | Sets sdk_call to "StopHandEndEffector",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 394 | "section": "Section 21" | Configuration field | Sets section to "Section 21". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 395 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 396 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 397 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 398 | "id": "upper_body_custom", | Configuration field | Sets id to "upper_body_custom",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 399 | "label": "Upper-Body Custom Control", | Configuration field | Sets label to "Upper-Body Custom Control",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 400 | "kind": "custom", | Configuration field | Sets kind to "custom",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 401 | "effector": "arm", | Configuration field | Sets effector to "arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 402 | "side": null, | Configuration field | Sets side to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 403 | "group": "Custom Control", | Configuration field | Sets group to "Custom Control",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 404 | "description": "Direct upper-body control", | Configuration field | Sets description to "Direct upper-body control",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 405 | "availability": "UNAVAILABLE", | Configuration field | Sets availability to "UNAVAILABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 406 | "availability_detail": "Excluded by project policy", | Configuration field | Sets availability_detail to "Excluded by project policy",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 407 | "modes": [], | Configuration field | Sets modes to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 408 | "mode_detail": null, | Configuration field | Sets mode_detail to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 409 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 410 | "requirement": null, | Configuration field | Sets requirement to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 411 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 412 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 413 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 414 | "t2_support": "EXCLUDED_BY_POLICY", | Configuration field | Sets t2_support to "EXCLUDED_BY_POLICY",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 415 | "sdk_call": "UpperBodyCustomControl", | Configuration field | Sets sdk_call to "UpperBodyCustomControl",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 416 | "section": "Section 24" | Configuration field | Sets section to "Section 24". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 417 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 418 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 419 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 420 | "id": "gripper_open_left", | Configuration field | Sets id to "gripper_open_left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 421 | "label": "Open Left", | Configuration field | Sets label to "Open Left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 422 | "kind": "open", | Configuration field | Sets kind to "open",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 423 | "effector": "gripper", | Configuration field | Sets effector to "gripper",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 424 | "side": "left", | Configuration field | Sets side to "left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 425 | "group": "Gripper", | Configuration field | Sets group to "Gripper",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 426 | "description": "Open the left gripper (position mode)", | Configuration field | Sets description to "Open the left gripper (position mode)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 427 | "availability": "DRY_RUN", | Configuration field | Sets availability to "DRY_RUN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 428 | "availability_detail": "T2-supported: dry-run validation only", | Configuration field | Sets availability_detail to "T2-supported: dry-run validation only",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 429 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 430 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 431 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 432 | "mode_detail": "Not an approved Booster action: dry run only.", | Configuration field | Sets mode_detail to "Not an approved Booster action: dry run only.",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 433 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 434 | "requirement": "Gripper end effector installed (JZ / YS gripper variant)", | Configuration field | Sets requirement to "Gripper end effector installed (JZ / YS gripper variant)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 435 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 436 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 437 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 438 | "t2_support": "SUPPORTED", | Configuration field | Sets t2_support to "SUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 439 | "sdk_call": "ControlGripper(LEFT, POSITION)", | Configuration field | Sets sdk_call to "ControlGripper(LEFT, POSITION)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 440 | "section": "Section 22" | Configuration field | Sets section to "Section 22". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 441 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 442 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 443 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 444 | "id": "gripper_close_left", | Configuration field | Sets id to "gripper_close_left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 445 | "label": "Close Left", | Configuration field | Sets label to "Close Left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 446 | "kind": "close", | Configuration field | Sets kind to "close",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 447 | "effector": "gripper", | Configuration field | Sets effector to "gripper",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 448 | "side": "left", | Configuration field | Sets side to "left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 449 | "group": "Gripper", | Configuration field | Sets group to "Gripper",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 450 | "description": "Close the left gripper (position mode)", | Configuration field | Sets description to "Close the left gripper (position mode)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 451 | "availability": "DRY_RUN", | Configuration field | Sets availability to "DRY_RUN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 452 | "availability_detail": "T2-supported: dry-run validation only", | Configuration field | Sets availability_detail to "T2-supported: dry-run validation only",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 453 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 454 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 455 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 456 | "mode_detail": "Not an approved Booster action: dry run only.", | Configuration field | Sets mode_detail to "Not an approved Booster action: dry run only.",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 457 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 458 | "requirement": "Gripper end effector installed (JZ / YS gripper variant)", | Configuration field | Sets requirement to "Gripper end effector installed (JZ / YS gripper variant)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 459 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 460 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 461 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 462 | "t2_support": "SUPPORTED", | Configuration field | Sets t2_support to "SUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 463 | "sdk_call": "ControlGripper(LEFT, POSITION)", | Configuration field | Sets sdk_call to "ControlGripper(LEFT, POSITION)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 464 | "section": "Section 22" | Configuration field | Sets section to "Section 22". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 465 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 466 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 467 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 468 | "id": "gripper_open_right", | Configuration field | Sets id to "gripper_open_right",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 469 | "label": "Open Right", | Configuration field | Sets label to "Open Right",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 470 | "kind": "open", | Configuration field | Sets kind to "open",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 471 | "effector": "gripper", | Configuration field | Sets effector to "gripper",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 472 | "side": "right", | Configuration field | Sets side to "right",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 473 | "group": "Gripper", | Configuration field | Sets group to "Gripper",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 474 | "description": "Open the right gripper (position mode)", | Configuration field | Sets description to "Open the right gripper (position mode)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 475 | "availability": "DRY_RUN", | Configuration field | Sets availability to "DRY_RUN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 476 | "availability_detail": "T2-supported: dry-run validation only", | Configuration field | Sets availability_detail to "T2-supported: dry-run validation only",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 477 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 478 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 479 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 480 | "mode_detail": "Not an approved Booster action: dry run only.", | Configuration field | Sets mode_detail to "Not an approved Booster action: dry run only.",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 481 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 482 | "requirement": "Gripper end effector installed (JZ / YS gripper variant)", | Configuration field | Sets requirement to "Gripper end effector installed (JZ / YS gripper variant)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 483 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 484 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 485 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 486 | "t2_support": "SUPPORTED", | Configuration field | Sets t2_support to "SUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 487 | "sdk_call": "ControlGripper(RIGHT, POSITION)", | Configuration field | Sets sdk_call to "ControlGripper(RIGHT, POSITION)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 488 | "section": "Section 22" | Configuration field | Sets section to "Section 22". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 489 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 490 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 491 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 492 | "id": "gripper_close_right", | Configuration field | Sets id to "gripper_close_right",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 493 | "label": "Close Right", | Configuration field | Sets label to "Close Right",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 494 | "kind": "close", | Configuration field | Sets kind to "close",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 495 | "effector": "gripper", | Configuration field | Sets effector to "gripper",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 496 | "side": "right", | Configuration field | Sets side to "right",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 497 | "group": "Gripper", | Configuration field | Sets group to "Gripper",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 498 | "description": "Close the right gripper (position mode)", | Configuration field | Sets description to "Close the right gripper (position mode)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 499 | "availability": "DRY_RUN", | Configuration field | Sets availability to "DRY_RUN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 500 | "availability_detail": "T2-supported: dry-run validation only", | Configuration field | Sets availability_detail to "T2-supported: dry-run validation only",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 501 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 502 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 503 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 504 | "mode_detail": "Not an approved Booster action: dry run only.", | Configuration field | Sets mode_detail to "Not an approved Booster action: dry run only.",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 505 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 506 | "requirement": "Gripper end effector installed (JZ / YS gripper variant)", | Configuration field | Sets requirement to "Gripper end effector installed (JZ / YS gripper variant)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 507 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 508 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 509 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 510 | "t2_support": "SUPPORTED", | Configuration field | Sets t2_support to "SUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 511 | "sdk_call": "ControlGripper(RIGHT, POSITION)", | Configuration field | Sets sdk_call to "ControlGripper(RIGHT, POSITION)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 512 | "section": "Section 22" | Configuration field | Sets section to "Section 22". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 513 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 514 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 515 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 516 | "id": "hand_open_left", | Configuration field | Sets id to "hand_open_left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 517 | "label": "Open Left Hand", | Configuration field | Sets label to "Open Left Hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 518 | "kind": "open", | Configuration field | Sets kind to "open",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 519 | "effector": "dexterous_hand", | Configuration field | Sets effector to "dexterous_hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 520 | "side": "left", | Configuration field | Sets side to "left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 521 | "group": "Dexterous Hand", | Configuration field | Sets group to "Dexterous Hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 522 | "description": "Open the left hand (all axes)", | Configuration field | Sets description to "Open the left hand (all axes)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 523 | "availability": "DRY_RUN", | Configuration field | Sets availability to "DRY_RUN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 524 | "availability_detail": "T2-supported: dry-run validation only", | Configuration field | Sets availability_detail to "T2-supported: dry-run validation only",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 525 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 526 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 527 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 528 | "mode_detail": "Not an approved Booster action: dry run only.", | Configuration field | Sets mode_detail to "Not an approved Booster action: dry run only.",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 529 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 530 | "requirement": "Dexterous hand installed and hand type verified (Section 23)", | Configuration field | Sets requirement to "Dexterous hand installed and hand type verified (Section 23)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 531 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 532 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 533 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 534 | "t2_support": "SUPPORTED", | Configuration field | Sets t2_support to "SUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 535 | "sdk_call": "ControlDexterousHand(LEFT, ...)", | Configuration field | Sets sdk_call to "ControlDexterousHand(LEFT, ...)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 536 | "section": "Section 23" | Configuration field | Sets section to "Section 23". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 537 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 538 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 539 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 540 | "id": "hand_close_left", | Configuration field | Sets id to "hand_close_left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 541 | "label": "Close Left Hand", | Configuration field | Sets label to "Close Left Hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 542 | "kind": "close", | Configuration field | Sets kind to "close",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 543 | "effector": "dexterous_hand", | Configuration field | Sets effector to "dexterous_hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 544 | "side": "left", | Configuration field | Sets side to "left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 545 | "group": "Dexterous Hand", | Configuration field | Sets group to "Dexterous Hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 546 | "description": "Close the left hand (all axes)", | Configuration field | Sets description to "Close the left hand (all axes)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 547 | "availability": "DRY_RUN", | Configuration field | Sets availability to "DRY_RUN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 548 | "availability_detail": "T2-supported: dry-run validation only", | Configuration field | Sets availability_detail to "T2-supported: dry-run validation only",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 549 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 550 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 551 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 552 | "mode_detail": "Not an approved Booster action: dry run only.", | Configuration field | Sets mode_detail to "Not an approved Booster action: dry run only.",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 553 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 554 | "requirement": "Dexterous hand installed and hand type verified (Section 23)", | Configuration field | Sets requirement to "Dexterous hand installed and hand type verified (Section 23)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 555 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 556 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 557 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 558 | "t2_support": "SUPPORTED", | Configuration field | Sets t2_support to "SUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 559 | "sdk_call": "ControlDexterousHand(LEFT, ...)", | Configuration field | Sets sdk_call to "ControlDexterousHand(LEFT, ...)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 560 | "section": "Section 23" | Configuration field | Sets section to "Section 23". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 561 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 562 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 563 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 564 | "id": "hand_open_right", | Configuration field | Sets id to "hand_open_right",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 565 | "label": "Open Right Hand", | Configuration field | Sets label to "Open Right Hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 566 | "kind": "open", | Configuration field | Sets kind to "open",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 567 | "effector": "dexterous_hand", | Configuration field | Sets effector to "dexterous_hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 568 | "side": "right", | Configuration field | Sets side to "right",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 569 | "group": "Dexterous Hand", | Configuration field | Sets group to "Dexterous Hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 570 | "description": "Open the right hand (all axes)", | Configuration field | Sets description to "Open the right hand (all axes)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 571 | "availability": "DRY_RUN", | Configuration field | Sets availability to "DRY_RUN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 572 | "availability_detail": "T2-supported: dry-run validation only", | Configuration field | Sets availability_detail to "T2-supported: dry-run validation only",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 573 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 574 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 575 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 576 | "mode_detail": "Not an approved Booster action: dry run only.", | Configuration field | Sets mode_detail to "Not an approved Booster action: dry run only.",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 577 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 578 | "requirement": "Dexterous hand installed and hand type verified (Section 23)", | Configuration field | Sets requirement to "Dexterous hand installed and hand type verified (Section 23)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 579 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 580 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 581 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 582 | "t2_support": "SUPPORTED", | Configuration field | Sets t2_support to "SUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 583 | "sdk_call": "ControlDexterousHand(RIGHT, ...)", | Configuration field | Sets sdk_call to "ControlDexterousHand(RIGHT, ...)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 584 | "section": "Section 23" | Configuration field | Sets section to "Section 23". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 585 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 586 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 587 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 588 | "id": "hand_close_right", | Configuration field | Sets id to "hand_close_right",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 589 | "label": "Close Right Hand", | Configuration field | Sets label to "Close Right Hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 590 | "kind": "close", | Configuration field | Sets kind to "close",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 591 | "effector": "dexterous_hand", | Configuration field | Sets effector to "dexterous_hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 592 | "side": "right", | Configuration field | Sets side to "right",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 593 | "group": "Dexterous Hand", | Configuration field | Sets group to "Dexterous Hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 594 | "description": "Close the right hand (all axes)", | Configuration field | Sets description to "Close the right hand (all axes)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 595 | "availability": "DRY_RUN", | Configuration field | Sets availability to "DRY_RUN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 596 | "availability_detail": "T2-supported: dry-run validation only", | Configuration field | Sets availability_detail to "T2-supported: dry-run validation only",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 597 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 598 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 599 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 600 | "mode_detail": "Not an approved Booster action: dry run only.", | Configuration field | Sets mode_detail to "Not an approved Booster action: dry run only.",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 601 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 602 | "requirement": "Dexterous hand installed and hand type verified (Section 23)", | Configuration field | Sets requirement to "Dexterous hand installed and hand type verified (Section 23)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 603 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 604 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 605 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 606 | "t2_support": "SUPPORTED", | Configuration field | Sets t2_support to "SUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 607 | "sdk_call": "ControlDexterousHand(RIGHT, ...)", | Configuration field | Sets sdk_call to "ControlDexterousHand(RIGHT, ...)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 608 | "section": "Section 23" | Configuration field | Sets section to "Section 23". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 609 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 610 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 611 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 612 | "id": "hand_grasp_left", | Configuration field | Sets id to "hand_grasp_left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 613 | "label": "Custom Grasp Left Hand", | Configuration field | Sets label to "Custom Grasp Left Hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 614 | "kind": "grasp", | Configuration field | Sets kind to "grasp",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 615 | "effector": "dexterous_hand", | Configuration field | Sets effector to "dexterous_hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 616 | "side": "left", | Configuration field | Sets side to "left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 617 | "group": "Dexterous Hand", | Configuration field | Sets group to "Dexterous Hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 618 | "description": "Close all axes of the left hand to a set closure (0 open, 1 closed)", | Configuration field | Sets description to "Close all axes of the left hand to a set closure (0 open, 1 closed)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 619 | "availability": "DRY_RUN", | Configuration field | Sets availability to "DRY_RUN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 620 | "availability_detail": "T2-supported: dry-run validation only", | Configuration field | Sets availability_detail to "T2-supported: dry-run validation only",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 621 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 622 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 623 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 624 | "mode_detail": "Not an approved Booster action: dry run only.", | Configuration field | Sets mode_detail to "Not an approved Booster action: dry run only.",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 625 | "param": "closure", | Configuration field | Sets param to "closure",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 626 | "requirement": "Dexterous hand installed and hand type verified (Section 23)", | Configuration field | Sets requirement to "Dexterous hand installed and hand type verified (Section 23)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 627 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 628 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 629 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 630 | "t2_support": "SUPPORTED", | Configuration field | Sets t2_support to "SUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 631 | "sdk_call": "ControlDexterousHand(LEFT, finger angles)", | Configuration field | Sets sdk_call to "ControlDexterousHand(LEFT, finger angles)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 632 | "section": "Section 23" | Configuration field | Sets section to "Section 23". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 633 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 634 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 635 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 636 | "id": "hand_grasp_right", | Configuration field | Sets id to "hand_grasp_right",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 637 | "label": "Custom Grasp Right Hand", | Configuration field | Sets label to "Custom Grasp Right Hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 638 | "kind": "grasp", | Configuration field | Sets kind to "grasp",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 639 | "effector": "dexterous_hand", | Configuration field | Sets effector to "dexterous_hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 640 | "side": "right", | Configuration field | Sets side to "right",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 641 | "group": "Dexterous Hand", | Configuration field | Sets group to "Dexterous Hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 642 | "description": "Close all axes of the right hand to a set closure (0 open, 1 closed)", | Configuration field | Sets description to "Close all axes of the right hand to a set closure (0 open, 1 closed)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 643 | "availability": "DRY_RUN", | Configuration field | Sets availability to "DRY_RUN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 644 | "availability_detail": "T2-supported: dry-run validation only", | Configuration field | Sets availability_detail to "T2-supported: dry-run validation only",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 645 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 646 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 647 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 648 | "mode_detail": "Not an approved Booster action: dry run only.", | Configuration field | Sets mode_detail to "Not an approved Booster action: dry run only.",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 649 | "param": "closure", | Configuration field | Sets param to "closure",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 650 | "requirement": "Dexterous hand installed and hand type verified (Section 23)", | Configuration field | Sets requirement to "Dexterous hand installed and hand type verified (Section 23)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 651 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 652 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 653 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 654 | "t2_support": "SUPPORTED", | Configuration field | Sets t2_support to "SUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 655 | "sdk_call": "ControlDexterousHand(RIGHT, finger angles)", | Configuration field | Sets sdk_call to "ControlDexterousHand(RIGHT, finger angles)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 656 | "section": "Section 23" | Configuration field | Sets section to "Section 23". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 657 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 658 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 659 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 660 | "actions_reason": "", | Configuration field | Sets actions_reason to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 661 | "commands": { | Configuration field | Sets commands to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 662 | "supported": true, | Configuration field | Sets supported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 663 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 664 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 665 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 666 | "detail": "Booster SDK end-effector actions through the Booster motion path: dry_run" | Configuration field | Sets detail to "Booster SDK end-effector actions through the Booster motion path: dry_run". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 667 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 668 | "last_request": null, | Configuration field | Sets last_request to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 669 | "issues": [ | Configuration field | Sets issues to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 670 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 671 | "code": "end_effector_unverified", | Configuration field | Sets code to "end_effector_unverified",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 672 | "severity": "info", | Configuration field | Sets severity to "info",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 673 | "message": "Which end effector is installed (gripper or dexterous hand) is not verified by the dashboard" | Configuration field | Sets message to "Which end effector is installed (gripper or dexterous hand) is not verified by the dashboard". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 674 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 675 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 676 | "code": "hand_state_not_reported", | Configuration field | Sets code to "hand_state_not_reported",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 677 | "severity": "info", | Configuration field | Sets severity to "info",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 678 | "message": "Hand / gripper state (rt/booster_hand_data) is not bridged to ROS 2: not published to the dashboard" | Configuration field | Sets message to "Hand / gripper state (rt/booster_hand_data) is not bridged to ROS 2: not published to the dashboard". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 679 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 680 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 681 | "code": "no_simulation", | Configuration field | Sets code to "no_simulation",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 682 | "severity": "info", | Configuration field | Sets severity to "info",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 683 | "message": "Simulation is not offered: hand and gripper actions are not approved in the Booster action port" | Configuration field | Sets message to "Simulation is not offered: hand and gripper actions are not approved in the Booster action port". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 684 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 685 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 686 | "code": "no_object_source", | Configuration field | Sets code to "no_object_source",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 687 | "severity": "info", | Configuration field | Sets severity to "info",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 688 | "message": "No object targets: No object source: No perception pipeline publishes results: the Booster SDK VisionClient (object / face detection) supports K1 and T1 only, not T2; a project pipeline is not built yet" | Configuration field | Sets message to "No object targets: No object source: No perception pipeline publishes results: the Booster SDK VisionClient (object / face detection) supp…. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 689 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 690 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 691 | "extensions": {} | Configuration field | Sets extensions to {}. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 692 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-825d15d5c39ac5"></a>

#### 10.651 Booster_T2/dashboard/frontend/src/test/fixtures/manipulation_booster_stale.json

- Package and format — · json · test/development. 692 lines.
- Role manipulation booster stale — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```json
    1  {
    2    "robot_id": "booster_t2",
    3    "server_time": 1790000000000.0,
    4    "capability": "available",
    5    "supported": true,
    6    "available": true,
    7    "origin": "ROBOT",
    8    "reason": "Booster SDK end-effector actions through the Booster motion path: dry_run",
    9    "execution": {
   10      "dry_run": true,
   11      "software_execution": true,
   12      "simulation": true,
   13      "real_adapter": true,
   14      "physical_execution": false,
   15      "cancel": false,
   16      "detail": "Requests go to the Booster action interface. Simulation runs the action lifecycle without the robot. Hardware adapter: no Booster RPC service is configured for this process; physical execution is disabled by policy. Physical execution is disabled by policy. No cancel: the Booster SDK has none."
   17    },
   18    "arms": [
   19      {
   20        "key": "arm:left",
   21        "label": "Left Arm",
   22        "supported": true,
   23        "available": true,
   24        "state": "STALE",
   25        "freshness": {
   26          "received": true,
   27          "last_update": 1789999994807.0,
   28          "age_ms": 5193,
   29          "stale": true,
   30          "stale_after_ms": 1000
   31        },
   32        "timestamp": 1789999994807.0,
   33        "source": "/low_state",
   34        "origin": "ROBOT",
   35        "reason": "/low_state: last update 5193 ms ago (stale after 1000 ms)",
   36        "devices": [],
   37        "extensions": {},
   38        "side": "left",
   39        "values": {
   40          "side": "left",
   41          "joints": [
   42            {
   43              "name": "left_shoulder_pitch",
   44              "index": 2,
   45              "group": "Left Arm",
   46              "reported": true,
   47              "position": 0.0,
   48              "velocity": 0.0,
   49              "effort": 0.0,
   50              "temperature_c": 40.0,
   51              "extensions": {
   52                "lost": 1
   53              }
   54            },
   55            {
   56              "name": "left_shoulder_roll",
   57              "index": 3,
   58              "group": "Left Arm",
   59              "reported": true,
   60              "position": 0.0,
   61              "velocity": 0.0,
   62              "effort": 0.0,
   63              "temperature_c": 40.0,
   64              "extensions": {
   65                "lost": 1
   66              }
   67            },
   68            {
   69              "name": "left_elbow_pitch",
   70              "index": 4,
   71              "group": "Left Arm",
   72              "reported": true,
   73              "position": 0.0,
   74              "velocity": 0.0,
   75              "effort": 0.0,
   76              "temperature_c": 40.0,
   77              "extensions": {
   78                "lost": 1
   79              }
   80            },
   81            {
   82              "name": "left_elbow_yaw",
   83              "index": 5,
   84              "group": "Left Arm",
   85              "reported": true,
   86              "position": 0.0,
   87              "velocity": 0.0,
   88              "effort": 0.0,
   89              "temperature_c": 40.0,
   90              "extensions": {
   91                "lost": 1
   92              }
   93            },
   94            {
   95              "name": "left_wrist_pitch",
   96              "index": 6,
   97              "group": "Left Arm",
   98              "reported": true,
   99              "position": 0.0,
  100              "velocity": 0.0,
  101              "effort": 0.0,
  102              "temperature_c": 40.0,
  103              "extensions": {
  104                "lost": 1
  105              }
  106            },
  107            {
  108              "name": "left_wrist_yaw",
  109              "index": 7,
  110              "group": "Left Arm",
  111              "reported": true,
  112              "position": 0.0,
  113              "velocity": 0.0,
  114              "effort": 0.0,
  115              "temperature_c": 40.0,
  116              "extensions": {
  117                "lost": 1
  118              }
  119            },
  120            {
  121              "name": "left_hand_roll",
  122              "index": 8,
  123              "group": "Left Arm",
  124              "reported": true,
  125              "position": 0.0,
  126              "velocity": 0.0,
  127              "effort": 0.0,
  128              "temperature_c": 40.0,
  129              "extensions": {
  130                "lost": 1
  131              }
  132            }
  133          ],
  134          "end_effector": null
  135        }
  136      },
  137      {
  138        "key": "arm:right",
  139        "label": "Right Arm",
  140        "supported": true,
  141        "available": true,
  142        "state": "STALE",
  143        "freshness": {
  144          "received": true,
  145          "last_update": 1789999994807.0,
  146          "age_ms": 5193,
  147          "stale": true,
  148          "stale_after_ms": 1000
  149        },
  150        "timestamp": 1789999994807.0,
  151        "source": "/low_state",
  152        "origin": "ROBOT",
  153        "reason": "/low_state: last update 5193 ms ago (stale after 1000 ms)",
  154        "devices": [],
  155        "extensions": {},
  156        "side": "right",
  157        "values": {
  158          "side": "right",
  159          "joints": [
  160            {
  161              "name": "right_shoulder_pitch",
  162              "index": 9,
  163              "group": "Right Arm",
  164              "reported": true,
  165              "position": 0.0,
  166              "velocity": 0.0,
  167              "effort": 0.0,
  168              "temperature_c": 40.0,
  169              "extensions": {
  170                "lost": 1
  171              }
  172            },
  173            {
  174              "name": "right_shoulder_roll",
  175              "index": 10,
  176              "group": "Right Arm",
  177              "reported": true,
  178              "position": 0.0,
  179              "velocity": 0.0,
  180              "effort": 0.0,
  181              "temperature_c": 40.0,
  182              "extensions": {
  183                "lost": 1
  184              }
  185            },
  186            {
  187              "name": "right_elbow_pitch",
  188              "index": 11,
  189              "group": "Right Arm",
  190              "reported": true,
  191              "position": 0.0,
  192              "velocity": 0.0,
  193              "effort": 0.0,
  194              "temperature_c": 40.0,
  195              "extensions": {
  196                "lost": 1
  197              }
  198            },
  199            {
  200              "name": "right_elbow_yaw",
  201              "index": 12,
  202              "group": "Right Arm",
  203              "reported": true,
  204              "position": 0.0,
  205              "velocity": 0.0,
  206              "effort": 0.0,
  207              "temperature_c": 40.0,
  208              "extensions": {
  209                "lost": 1
  210              }
  211            },
  212            {
  213              "name": "right_wrist_pitch",
  214              "index": 13,
  215              "group": "Right Arm",
  216              "reported": true,
  217              "position": 0.0,
  218              "velocity": 0.0,
  219              "effort": 0.0,
  220              "temperature_c": 40.0,
  221              "extensions": {
  222                "lost": 1
  223              }
  224            },
  225            {
  226              "name": "right_wrist_yaw",
  227              "index": 14,
  228              "group": "Right Arm",
  229              "reported": true,
  230              "position": 0.0,
  231              "velocity": 0.0,
  232              "effort": 0.0,
  233              "temperature_c": 40.0,
  234              "extensions": {
  235                "lost": 1
  236              }
  237            },
  238            {
  239              "name": "right_hand_roll",
  240              "index": 15,
  241              "group": "Right Arm",
  242              "reported": true,
  243              "position": 0.0,
  244              "velocity": 0.0,
  245              "effort": 0.0,
  246              "temperature_c": 40.0,
  247              "extensions": {
  248                "lost": 1
  249              }
  250            }
  251          ],
  252          "end_effector": null
  253        }
  254      }
  255    ],
  256    "arms_reason": "",
  257    "hands": [
  258      {
  259        "key": "hand:left",
  260        "label": "Left hand / gripper",
  261        "supported": false,
  262        "available": false,
  263        "state": "NOT_REPORTED",
  264        "freshness": null,
  265        "timestamp": null,
  266        "source": null,
  267        "origin": "NONE",
  268        "reason": "Hand / gripper state (rt/booster_hand_data) is not bridged to ROS 2: not published to the dashboard",
  269        "devices": [],
  270        "extensions": {},
  271        "side": "left",
  272        "values": null
  273      },
  274      {
  275        "key": "hand:right",
  276        "label": "Right hand / gripper",
  277        "supported": false,
  278        "available": false,
  279        "state": "NOT_REPORTED",
  280        "freshness": null,
  281        "timestamp": null,
  282        "source": null,
  283        "origin": "NONE",
  284        "reason": "Hand / gripper state (rt/booster_hand_data) is not bridged to ROS 2: not published to the dashboard",
  285        "devices": [],
  286        "extensions": {},
  287        "side": "right",
  288        "values": null
  289      }
  290    ],
  291    "hands_reason": "",
  292    "activity": {
  293      "key": "activity",
  294      "label": "Manipulation activity",
  295      "supported": false,
  296      "available": false,
  297      "state": "NOT_REPORTED",
  298      "freshness": null,
  299      "timestamp": null,
  300      "source": null,
  301      "origin": "NONE",
  302      "reason": "The Booster ROS 2 interface reports no manipulation task state",
  303      "devices": [],
  304      "extensions": {},
  305      "side": null,
  306      "values": null
  307    },
  308    "targets": {
  309      "key": "targets",
  310      "label": "Object targets",
  311      "supported": false,
  312      "available": false,
  313      "state": "NOT_REPORTED",
  314      "freshness": null,
  315      "timestamp": null,
  316      "source": null,
  317      "origin": "NONE",
  318      "reason": "No object source: No perception pipeline publishes results: the Booster SDK VisionClient (object / face detection) supports K1 and T1 only, not T2; a project pipeline is not built yet",
  319      "devices": [],
  320      "extensions": {},
  321      "side": null,
  322      "values": null
  323    },
  324    "perception": {
  325      "state": "NOT_REPORTED",
  326      "available": false,
  327      "source": null,
  328      "reason": "No perception pipeline publishes results: the Booster SDK VisionClient (object / face detection) supports K1 and T1 only, not T2; a project pipeline is not built yet"
  329    },
  330    "actions": [
  331      {
  332        "id": "hand_ee_move",
  333        "label": "Hand End-Effector Move",
  334        "kind": "cartesian",
  335        "effector": "arm",
  336        "side": null,
  337        "group": "Cartesian Control",
  338        "description": "Cartesian single-hand motion",
  339        "availability": "UNAVAILABLE",
  340        "availability_detail": "Not supported on T2 (SDK 1.7.3)",
  341        "modes": [],
  342        "mode_detail": null,
  343        "param": null,
  344        "requirement": null,
  345        "hazard": null,
  346        "protected": false,
  347        "extensions": {
  348          "t2_support": "NOT_T2_SUPPORTED",
  349          "sdk_call": "MoveHandEndEffector / V2",
  350          "section": "Section 21"
  351        }
  352      },
  353      {
  354        "id": "dual_hand_ee_move",
  355        "label": "Dual-Hand End-Effector Move",
  356        "kind": "cartesian",
  357        "effector": "arm",
  358        "side": null,
  359        "group": "Cartesian Control",
  360        "description": "Cartesian dual-hand motion",
  361        "availability": "UNAVAILABLE",
  362        "availability_detail": "Not supported on T2 (SDK 1.7.3)",
  363        "modes": [],
  364        "mode_detail": null,
  365        "param": null,
  366        "requirement": null,
  367        "hazard": null,
  368        "protected": false,
  369        "extensions": {
  370          "t2_support": "NOT_T2_SUPPORTED",
  371          "sdk_call": "MoveDualHandEndEffector",
  372          "section": "Section 21"
  373        }
  374      },
  375      {
  376        "id": "hand_ee_stop",
  377        "label": "Stop Hand End-Effector",
  378        "kind": "stop",
  379        "effector": "arm",
  380        "side": null,
  381        "group": "Cartesian Control",
  382        "description": "Stop the K1/T1 Cartesian planner",
  383        "availability": "UNAVAILABLE",
  384        "availability_detail": "Not supported on T2 (SDK 1.7.3)",
  385        "modes": [],
  386        "mode_detail": null,
  387        "param": null,
  388        "requirement": null,
  389        "hazard": null,
  390        "protected": false,
  391        "extensions": {
  392          "t2_support": "NOT_T2_SUPPORTED",
  393          "sdk_call": "StopHandEndEffector",
  394          "section": "Section 21"
  395        }
  396      },
  397      {
  398        "id": "upper_body_custom",
  399        "label": "Upper-Body Custom Control",
  400        "kind": "custom",
  401        "effector": "arm",
  402        "side": null,
  403        "group": "Custom Control",
  404        "description": "Direct upper-body control",
  405        "availability": "UNAVAILABLE",
  406        "availability_detail": "Excluded by project policy",
  407        "modes": [],
  408        "mode_detail": null,
  409        "param": null,
  410        "requirement": null,
  411        "hazard": null,
  412        "protected": false,
  413        "extensions": {
  414          "t2_support": "EXCLUDED_BY_POLICY",
  415          "sdk_call": "UpperBodyCustomControl",
  416          "section": "Section 24"
  417        }
  418      },
  419      {
  420        "id": "gripper_open_left",
  421        "label": "Open Left",
  422        "kind": "open",
  423        "effector": "gripper",
  424        "side": "left",
  425        "group": "Gripper",
  426        "description": "Open the left gripper (position mode)",
  427        "availability": "DRY_RUN",
  428        "availability_detail": "T2-supported: dry-run validation only",
  429        "modes": [
  430          "dry_run"
  431        ],
  432        "mode_detail": "Not an approved Booster action: dry run only.",
  433        "param": null,
  434        "requirement": "Gripper end effector installed (JZ / YS gripper variant)",
  435        "hazard": null,
  436        "protected": false,
  437        "extensions": {
  438          "t2_support": "SUPPORTED",
  439          "sdk_call": "ControlGripper(LEFT, POSITION)",
  440          "section": "Section 22"
  441        }
  442      },
  443      {
  444        "id": "gripper_close_left",
  445        "label": "Close Left",
  446        "kind": "close",
  447        "effector": "gripper",
  448        "side": "left",
  449        "group": "Gripper",
  450        "description": "Close the left gripper (position mode)",
  451        "availability": "DRY_RUN",
  452        "availability_detail": "T2-supported: dry-run validation only",
  453        "modes": [
  454          "dry_run"
  455        ],
  456        "mode_detail": "Not an approved Booster action: dry run only.",
  457        "param": null,
  458        "requirement": "Gripper end effector installed (JZ / YS gripper variant)",
  459        "hazard": null,
  460        "protected": false,
  461        "extensions": {
  462          "t2_support": "SUPPORTED",
  463          "sdk_call": "ControlGripper(LEFT, POSITION)",
  464          "section": "Section 22"
  465        }
  466      },
  467      {
  468        "id": "gripper_open_right",
  469        "label": "Open Right",
  470        "kind": "open",
  471        "effector": "gripper",
  472        "side": "right",
  473        "group": "Gripper",
  474        "description": "Open the right gripper (position mode)",
  475        "availability": "DRY_RUN",
  476        "availability_detail": "T2-supported: dry-run validation only",
  477        "modes": [
  478          "dry_run"
  479        ],
  480        "mode_detail": "Not an approved Booster action: dry run only.",
  481        "param": null,
  482        "requirement": "Gripper end effector installed (JZ / YS gripper variant)",
  483        "hazard": null,
  484        "protected": false,
  485        "extensions": {
  486          "t2_support": "SUPPORTED",
  487          "sdk_call": "ControlGripper(RIGHT, POSITION)",
  488          "section": "Section 22"
  489        }
  490      },
  491      {
  492        "id": "gripper_close_right",
  493        "label": "Close Right",
  494        "kind": "close",
  495        "effector": "gripper",
  496        "side": "right",
  497        "group": "Gripper",
  498        "description": "Close the right gripper (position mode)",
  499        "availability": "DRY_RUN",
  500        "availability_detail": "T2-supported: dry-run validation only",
  501        "modes": [
  502          "dry_run"
  503        ],
  504        "mode_detail": "Not an approved Booster action: dry run only.",
  505        "param": null,
  506        "requirement": "Gripper end effector installed (JZ / YS gripper variant)",
  507        "hazard": null,
  508        "protected": false,
  509        "extensions": {
  510          "t2_support": "SUPPORTED",
  511          "sdk_call": "ControlGripper(RIGHT, POSITION)",
  512          "section": "Section 22"
  513        }
  514      },
  515      {
  516        "id": "hand_open_left",
  517        "label": "Open Left Hand",
  518        "kind": "open",
  519        "effector": "dexterous_hand",
  520        "side": "left",
  521        "group": "Dexterous Hand",
  522        "description": "Open the left hand (all axes)",
  523        "availability": "DRY_RUN",
  524        "availability_detail": "T2-supported: dry-run validation only",
  525        "modes": [
  526          "dry_run"
  527        ],
  528        "mode_detail": "Not an approved Booster action: dry run only.",
  529        "param": null,
  530        "requirement": "Dexterous hand installed and hand type verified (Section 23)",
  531        "hazard": null,
  532        "protected": false,
  533        "extensions": {
  534          "t2_support": "SUPPORTED",
  535          "sdk_call": "ControlDexterousHand(LEFT, ...)",
  536          "section": "Section 23"
  537        }
  538      },
  539      {
  540        "id": "hand_close_left",
  541        "label": "Close Left Hand",
  542        "kind": "close",
  543        "effector": "dexterous_hand",
  544        "side": "left",
  545        "group": "Dexterous Hand",
  546        "description": "Close the left hand (all axes)",
  547        "availability": "DRY_RUN",
  548        "availability_detail": "T2-supported: dry-run validation only",
  549        "modes": [
  550          "dry_run"
  551        ],
  552        "mode_detail": "Not an approved Booster action: dry run only.",
  553        "param": null,
  554        "requirement": "Dexterous hand installed and hand type verified (Section 23)",
  555        "hazard": null,
  556        "protected": false,
  557        "extensions": {
  558          "t2_support": "SUPPORTED",
  559          "sdk_call": "ControlDexterousHand(LEFT, ...)",
  560          "section": "Section 23"
  561        }
  562      },
  563      {
  564        "id": "hand_open_right",
  565        "label": "Open Right Hand",
  566        "kind": "open",
  567        "effector": "dexterous_hand",
  568        "side": "right",
  569        "group": "Dexterous Hand",
  570        "description": "Open the right hand (all axes)",
  571        "availability": "DRY_RUN",
  572        "availability_detail": "T2-supported: dry-run validation only",
  573        "modes": [
  574          "dry_run"
  575        ],
  576        "mode_detail": "Not an approved Booster action: dry run only.",
  577        "param": null,
  578        "requirement": "Dexterous hand installed and hand type verified (Section 23)",
  579        "hazard": null,
  580        "protected": false,
  581        "extensions": {
  582          "t2_support": "SUPPORTED",
  583          "sdk_call": "ControlDexterousHand(RIGHT, ...)",
  584          "section": "Section 23"
  585        }
  586      },
  587      {
  588        "id": "hand_close_right",
  589        "label": "Close Right Hand",
  590        "kind": "close",
  591        "effector": "dexterous_hand",
  592        "side": "right",
  593        "group": "Dexterous Hand",
  594        "description": "Close the right hand (all axes)",
  595        "availability": "DRY_RUN",
  596        "availability_detail": "T2-supported: dry-run validation only",
  597        "modes": [
  598          "dry_run"
  599        ],
  600        "mode_detail": "Not an approved Booster action: dry run only.",
  601        "param": null,
  602        "requirement": "Dexterous hand installed and hand type verified (Section 23)",
  603        "hazard": null,
  604        "protected": false,
  605        "extensions": {
  606          "t2_support": "SUPPORTED",
  607          "sdk_call": "ControlDexterousHand(RIGHT, ...)",
  608          "section": "Section 23"
  609        }
  610      },
  611      {
  612        "id": "hand_grasp_left",
  613        "label": "Custom Grasp Left Hand",
  614        "kind": "grasp",
  615        "effector": "dexterous_hand",
  616        "side": "left",
  617        "group": "Dexterous Hand",
  618        "description": "Close all axes of the left hand to a set closure (0 open, 1 closed)",
  619        "availability": "DRY_RUN",
  620        "availability_detail": "T2-supported: dry-run validation only",
  621        "modes": [
  622          "dry_run"
  623        ],
  624        "mode_detail": "Not an approved Booster action: dry run only.",
  625        "param": "closure",
  626        "requirement": "Dexterous hand installed and hand type verified (Section 23)",
  627        "hazard": null,
  628        "protected": false,
  629        "extensions": {
  630          "t2_support": "SUPPORTED",
  631          "sdk_call": "ControlDexterousHand(LEFT, finger angles)",
  632          "section": "Section 23"
  633        }
  634      },
  635      {
  636        "id": "hand_grasp_right",
  637        "label": "Custom Grasp Right Hand",
  638        "kind": "grasp",
  639        "effector": "dexterous_hand",
  640        "side": "right",
  641        "group": "Dexterous Hand",
  642        "description": "Close all axes of the right hand to a set closure (0 open, 1 closed)",
  643        "availability": "DRY_RUN",
  644        "availability_detail": "T2-supported: dry-run validation only",
  645        "modes": [
  646          "dry_run"
  647        ],
  648        "mode_detail": "Not an approved Booster action: dry run only.",
  649        "param": "closure",
  650        "requirement": "Dexterous hand installed and hand type verified (Section 23)",
  651        "hazard": null,
  652        "protected": false,
  653        "extensions": {
  654          "t2_support": "SUPPORTED",
  655          "sdk_call": "ControlDexterousHand(RIGHT, finger angles)",
  656          "section": "Section 23"
  657        }
  658      }
  659    ],
  660    "actions_reason": "",
  661    "commands": {
  662      "supported": true,
  663      "modes": [
  664        "dry_run"
  665      ],
  666      "detail": "Booster SDK end-effector actions through the Booster motion path: dry_run"
  667    },
  668    "last_request": null,
  669    "issues": [
  670      {
  671        "code": "end_effector_unverified",
  672        "severity": "info",
  673        "message": "Which end effector is installed (gripper or dexterous hand) is not verified by the dashboard"
  674      },
  675      {
  676        "code": "hand_state_not_reported",
  677        "severity": "info",
  678        "message": "Hand / gripper state (rt/booster_hand_data) is not bridged to ROS 2: not published to the dashboard"
  679      },
  680      {
  681        "code": "no_simulation",
  682        "severity": "info",
  683        "message": "Simulation is not offered: hand and gripper actions are not approved in the Booster action port"
  684      },
  685      {
  686        "code": "no_object_source",
  687        "severity": "info",
  688        "message": "No object targets: No object source: No perception pipeline publishes results: the Booster SDK VisionClient (object / face detection) supports K1 and T1 only, not T2; a project pipeline is not built yet"
  689      }
  690    ],
  691    "extensions": {}
  692  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 2 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3 | "server_time": 1790000000000.0, | Configuration field | Sets server_time to 1790000000000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 4 | "capability": "available", | Configuration field | Sets capability to "available",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 5 | "supported": true, | Configuration field | Sets supported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 6 | "available": true, | Configuration field | Sets available to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 7 | "origin": "ROBOT", | Configuration field | Sets origin to "ROBOT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 8 | "reason": "Booster SDK end-effector actions through the Booster motion path: dry_run", | Configuration field | Sets reason to "Booster SDK end-effector actions through the Booster motion path: dry_run",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 9 | "execution": { | Configuration field | Sets execution to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 10 | "dry_run": true, | Configuration field | Sets dry_run to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 11 | "software_execution": true, | Configuration field | Sets software_execution to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 12 | "simulation": true, | Configuration field | Sets simulation to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 13 | "real_adapter": true, | Configuration field | Sets real_adapter to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 14 | "physical_execution": false, | Configuration field | Sets physical_execution to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 15 | "cancel": false, | Configuration field | Sets cancel to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 16 | "detail": "Requests go to the Booster action interface. Simulation runs the action lifecycle without the robot. Hardware adapter: no Booster RPC service is configured for this process; physical execution is disabled by policy. Physical execution is disabled by policy. No cancel: the Booster SDK has none." | Configuration field | Sets detail to "Requests go to the Booster action interface. Simulation runs the action lifecycle without the robot. Hardware adapter: no Booster RPC serv…. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 17 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 | "arms": [ | Configuration field | Sets arms to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 19 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 | "key": "arm:left", | Configuration field | Sets key to "arm:left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 21 | "label": "Left Arm", | Configuration field | Sets label to "Left Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 22 | "supported": true, | Configuration field | Sets supported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 23 | "available": true, | Configuration field | Sets available to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 24 | "state": "STALE", | Configuration field | Sets state to "STALE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 25 | "freshness": { | Configuration field | Sets freshness to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 26 | "received": true, | Configuration field | Sets received to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 27 | "last_update": 1789999994807.0, | Configuration field | Sets last_update to 1789999994807.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 28 | "age_ms": 5193, | Configuration field | Sets age_ms to 5193,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 29 | "stale": true, | Configuration field | Sets stale to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 30 | "stale_after_ms": 1000 | Configuration field | Sets stale_after_ms to 1000. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 31 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 32 | "timestamp": 1789999994807.0, | Configuration field | Sets timestamp to 1789999994807.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 33 | "source": "/low_state", | Configuration field | Sets source to "/low_state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 34 | "origin": "ROBOT", | Configuration field | Sets origin to "ROBOT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 35 | "reason": "/low_state: last update 5193 ms ago (stale after 1000 ms)", | Configuration field | Sets reason to "/low_state: last update 5193 ms ago (stale after 1000 ms)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 36 | "devices": [], | Configuration field | Sets devices to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 37 | "extensions": {}, | Configuration field | Sets extensions to {},. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 38 | "side": "left", | Configuration field | Sets side to "left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 39 | "values": { | Configuration field | Sets values to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 40 | "side": "left", | Configuration field | Sets side to "left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 41 | "joints": [ | Configuration field | Sets joints to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 42 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 43 | "name": "left_shoulder_pitch", | Configuration field | Sets name to "left_shoulder_pitch",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 44 | "index": 2, | Configuration field | Sets index to 2,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 45 | "group": "Left Arm", | Configuration field | Sets group to "Left Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 46 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 47 | "position": 0.0, | Configuration field | Sets position to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 48 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 49 | "effort": 0.0, | Configuration field | Sets effort to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 50 | "temperature_c": 40.0, | Configuration field | Sets temperature_c to 40.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 51 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 52 | "lost": 1 | Configuration field | Sets lost to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 53 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 54 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 55 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 56 | "name": "left_shoulder_roll", | Configuration field | Sets name to "left_shoulder_roll",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 57 | "index": 3, | Configuration field | Sets index to 3,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 58 | "group": "Left Arm", | Configuration field | Sets group to "Left Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 59 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 60 | "position": 0.0, | Configuration field | Sets position to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 61 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 62 | "effort": 0.0, | Configuration field | Sets effort to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 63 | "temperature_c": 40.0, | Configuration field | Sets temperature_c to 40.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 64 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 65 | "lost": 1 | Configuration field | Sets lost to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 66 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 67 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 68 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 69 | "name": "left_elbow_pitch", | Configuration field | Sets name to "left_elbow_pitch",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 70 | "index": 4, | Configuration field | Sets index to 4,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 71 | "group": "Left Arm", | Configuration field | Sets group to "Left Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 72 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 73 | "position": 0.0, | Configuration field | Sets position to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 74 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 75 | "effort": 0.0, | Configuration field | Sets effort to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 76 | "temperature_c": 40.0, | Configuration field | Sets temperature_c to 40.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 77 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 78 | "lost": 1 | Configuration field | Sets lost to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 79 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 80 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 81 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 82 | "name": "left_elbow_yaw", | Configuration field | Sets name to "left_elbow_yaw",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 83 | "index": 5, | Configuration field | Sets index to 5,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 84 | "group": "Left Arm", | Configuration field | Sets group to "Left Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 85 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 86 | "position": 0.0, | Configuration field | Sets position to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 87 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 88 | "effort": 0.0, | Configuration field | Sets effort to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 89 | "temperature_c": 40.0, | Configuration field | Sets temperature_c to 40.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 90 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 91 | "lost": 1 | Configuration field | Sets lost to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 92 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 93 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 94 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 95 | "name": "left_wrist_pitch", | Configuration field | Sets name to "left_wrist_pitch",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 96 | "index": 6, | Configuration field | Sets index to 6,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 97 | "group": "Left Arm", | Configuration field | Sets group to "Left Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 98 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 99 | "position": 0.0, | Configuration field | Sets position to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 100 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 101 | "effort": 0.0, | Configuration field | Sets effort to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 102 | "temperature_c": 40.0, | Configuration field | Sets temperature_c to 40.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 103 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 104 | "lost": 1 | Configuration field | Sets lost to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 105 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 106 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 107 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 108 | "name": "left_wrist_yaw", | Configuration field | Sets name to "left_wrist_yaw",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 109 | "index": 7, | Configuration field | Sets index to 7,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 110 | "group": "Left Arm", | Configuration field | Sets group to "Left Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 111 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 112 | "position": 0.0, | Configuration field | Sets position to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 113 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 114 | "effort": 0.0, | Configuration field | Sets effort to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 115 | "temperature_c": 40.0, | Configuration field | Sets temperature_c to 40.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 116 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 117 | "lost": 1 | Configuration field | Sets lost to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 118 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 119 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 120 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 121 | "name": "left_hand_roll", | Configuration field | Sets name to "left_hand_roll",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 122 | "index": 8, | Configuration field | Sets index to 8,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 123 | "group": "Left Arm", | Configuration field | Sets group to "Left Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 124 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 125 | "position": 0.0, | Configuration field | Sets position to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 126 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 127 | "effort": 0.0, | Configuration field | Sets effort to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 128 | "temperature_c": 40.0, | Configuration field | Sets temperature_c to 40.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 129 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 130 | "lost": 1 | Configuration field | Sets lost to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 131 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 132 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 133 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 134 | "end_effector": null | Configuration field | Sets end_effector to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 135 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 136 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 137 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 138 | "key": "arm:right", | Configuration field | Sets key to "arm:right",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 139 | "label": "Right Arm", | Configuration field | Sets label to "Right Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 140 | "supported": true, | Configuration field | Sets supported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 141 | "available": true, | Configuration field | Sets available to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 142 | "state": "STALE", | Configuration field | Sets state to "STALE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 143 | "freshness": { | Configuration field | Sets freshness to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 144 | "received": true, | Configuration field | Sets received to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 145 | "last_update": 1789999994807.0, | Configuration field | Sets last_update to 1789999994807.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 146 | "age_ms": 5193, | Configuration field | Sets age_ms to 5193,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 147 | "stale": true, | Configuration field | Sets stale to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 148 | "stale_after_ms": 1000 | Configuration field | Sets stale_after_ms to 1000. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 149 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 150 | "timestamp": 1789999994807.0, | Configuration field | Sets timestamp to 1789999994807.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 151 | "source": "/low_state", | Configuration field | Sets source to "/low_state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 152 | "origin": "ROBOT", | Configuration field | Sets origin to "ROBOT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 153 | "reason": "/low_state: last update 5193 ms ago (stale after 1000 ms)", | Configuration field | Sets reason to "/low_state: last update 5193 ms ago (stale after 1000 ms)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 154 | "devices": [], | Configuration field | Sets devices to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 155 | "extensions": {}, | Configuration field | Sets extensions to {},. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 156 | "side": "right", | Configuration field | Sets side to "right",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 157 | "values": { | Configuration field | Sets values to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 158 | "side": "right", | Configuration field | Sets side to "right",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 159 | "joints": [ | Configuration field | Sets joints to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 160 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 161 | "name": "right_shoulder_pitch", | Configuration field | Sets name to "right_shoulder_pitch",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 162 | "index": 9, | Configuration field | Sets index to 9,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 163 | "group": "Right Arm", | Configuration field | Sets group to "Right Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 164 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 165 | "position": 0.0, | Configuration field | Sets position to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 166 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 167 | "effort": 0.0, | Configuration field | Sets effort to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 168 | "temperature_c": 40.0, | Configuration field | Sets temperature_c to 40.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 169 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 170 | "lost": 1 | Configuration field | Sets lost to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 171 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 172 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 173 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 174 | "name": "right_shoulder_roll", | Configuration field | Sets name to "right_shoulder_roll",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 175 | "index": 10, | Configuration field | Sets index to 10,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 176 | "group": "Right Arm", | Configuration field | Sets group to "Right Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 177 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 178 | "position": 0.0, | Configuration field | Sets position to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 179 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 180 | "effort": 0.0, | Configuration field | Sets effort to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 181 | "temperature_c": 40.0, | Configuration field | Sets temperature_c to 40.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 182 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 183 | "lost": 1 | Configuration field | Sets lost to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 184 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 185 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 186 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 187 | "name": "right_elbow_pitch", | Configuration field | Sets name to "right_elbow_pitch",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 188 | "index": 11, | Configuration field | Sets index to 11,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 189 | "group": "Right Arm", | Configuration field | Sets group to "Right Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 190 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 191 | "position": 0.0, | Configuration field | Sets position to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 192 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 193 | "effort": 0.0, | Configuration field | Sets effort to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 194 | "temperature_c": 40.0, | Configuration field | Sets temperature_c to 40.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 195 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 196 | "lost": 1 | Configuration field | Sets lost to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 197 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 198 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 199 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 200 | "name": "right_elbow_yaw", | Configuration field | Sets name to "right_elbow_yaw",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 201 | "index": 12, | Configuration field | Sets index to 12,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 202 | "group": "Right Arm", | Configuration field | Sets group to "Right Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 203 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 204 | "position": 0.0, | Configuration field | Sets position to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 205 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 206 | "effort": 0.0, | Configuration field | Sets effort to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 207 | "temperature_c": 40.0, | Configuration field | Sets temperature_c to 40.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 208 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 209 | "lost": 1 | Configuration field | Sets lost to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 210 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 211 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 212 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 213 | "name": "right_wrist_pitch", | Configuration field | Sets name to "right_wrist_pitch",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 214 | "index": 13, | Configuration field | Sets index to 13,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 215 | "group": "Right Arm", | Configuration field | Sets group to "Right Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 216 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 217 | "position": 0.0, | Configuration field | Sets position to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 218 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 219 | "effort": 0.0, | Configuration field | Sets effort to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 220 | "temperature_c": 40.0, | Configuration field | Sets temperature_c to 40.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 221 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 222 | "lost": 1 | Configuration field | Sets lost to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 223 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 224 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 225 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 226 | "name": "right_wrist_yaw", | Configuration field | Sets name to "right_wrist_yaw",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 227 | "index": 14, | Configuration field | Sets index to 14,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 228 | "group": "Right Arm", | Configuration field | Sets group to "Right Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 229 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 230 | "position": 0.0, | Configuration field | Sets position to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 231 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 232 | "effort": 0.0, | Configuration field | Sets effort to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 233 | "temperature_c": 40.0, | Configuration field | Sets temperature_c to 40.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 234 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 235 | "lost": 1 | Configuration field | Sets lost to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 236 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 237 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 238 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 239 | "name": "right_hand_roll", | Configuration field | Sets name to "right_hand_roll",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 240 | "index": 15, | Configuration field | Sets index to 15,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 241 | "group": "Right Arm", | Configuration field | Sets group to "Right Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 242 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 243 | "position": 0.0, | Configuration field | Sets position to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 244 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 245 | "effort": 0.0, | Configuration field | Sets effort to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 246 | "temperature_c": 40.0, | Configuration field | Sets temperature_c to 40.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 247 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 248 | "lost": 1 | Configuration field | Sets lost to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 249 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 250 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 251 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 252 | "end_effector": null | Configuration field | Sets end_effector to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 253 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 254 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 255 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 256 | "arms_reason": "", | Configuration field | Sets arms_reason to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 257 | "hands": [ | Configuration field | Sets hands to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 258 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 259 | "key": "hand:left", | Configuration field | Sets key to "hand:left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 260 | "label": "Left hand / gripper", | Configuration field | Sets label to "Left hand / gripper",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 261 | "supported": false, | Configuration field | Sets supported to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 262 | "available": false, | Configuration field | Sets available to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 263 | "state": "NOT_REPORTED", | Configuration field | Sets state to "NOT_REPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 264 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 265 | "timestamp": null, | Configuration field | Sets timestamp to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 266 | "source": null, | Configuration field | Sets source to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 267 | "origin": "NONE", | Configuration field | Sets origin to "NONE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 268 | "reason": "Hand / gripper state (rt/booster_hand_data) is not bridged to ROS 2: not published to the dashboard", | Configuration field | Sets reason to "Hand / gripper state (rt/booster_hand_data) is not bridged to ROS 2: not published to the dashboard",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 269 | "devices": [], | Configuration field | Sets devices to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 270 | "extensions": {}, | Configuration field | Sets extensions to {},. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 271 | "side": "left", | Configuration field | Sets side to "left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 272 | "values": null | Configuration field | Sets values to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 273 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 274 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 275 | "key": "hand:right", | Configuration field | Sets key to "hand:right",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 276 | "label": "Right hand / gripper", | Configuration field | Sets label to "Right hand / gripper",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 277 | "supported": false, | Configuration field | Sets supported to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 278 | "available": false, | Configuration field | Sets available to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 279 | "state": "NOT_REPORTED", | Configuration field | Sets state to "NOT_REPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 280 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 281 | "timestamp": null, | Configuration field | Sets timestamp to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 282 | "source": null, | Configuration field | Sets source to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 283 | "origin": "NONE", | Configuration field | Sets origin to "NONE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 284 | "reason": "Hand / gripper state (rt/booster_hand_data) is not bridged to ROS 2: not published to the dashboard", | Configuration field | Sets reason to "Hand / gripper state (rt/booster_hand_data) is not bridged to ROS 2: not published to the dashboard",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 285 | "devices": [], | Configuration field | Sets devices to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 286 | "extensions": {}, | Configuration field | Sets extensions to {},. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 287 | "side": "right", | Configuration field | Sets side to "right",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 288 | "values": null | Configuration field | Sets values to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 289 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 290 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 291 | "hands_reason": "", | Configuration field | Sets hands_reason to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 292 | "activity": { | Configuration field | Sets activity to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 293 | "key": "activity", | Configuration field | Sets key to "activity",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 294 | "label": "Manipulation activity", | Configuration field | Sets label to "Manipulation activity",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 295 | "supported": false, | Configuration field | Sets supported to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 296 | "available": false, | Configuration field | Sets available to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 297 | "state": "NOT_REPORTED", | Configuration field | Sets state to "NOT_REPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 298 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 299 | "timestamp": null, | Configuration field | Sets timestamp to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 300 | "source": null, | Configuration field | Sets source to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 301 | "origin": "NONE", | Configuration field | Sets origin to "NONE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 302 | "reason": "The Booster ROS 2 interface reports no manipulation task state", | Configuration field | Sets reason to "The Booster ROS 2 interface reports no manipulation task state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 303 | "devices": [], | Configuration field | Sets devices to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 304 | "extensions": {}, | Configuration field | Sets extensions to {},. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 305 | "side": null, | Configuration field | Sets side to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 306 | "values": null | Configuration field | Sets values to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 307 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 308 | "targets": { | Configuration field | Sets targets to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 309 | "key": "targets", | Configuration field | Sets key to "targets",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 310 | "label": "Object targets", | Configuration field | Sets label to "Object targets",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 311 | "supported": false, | Configuration field | Sets supported to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 312 | "available": false, | Configuration field | Sets available to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 313 | "state": "NOT_REPORTED", | Configuration field | Sets state to "NOT_REPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 314 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 315 | "timestamp": null, | Configuration field | Sets timestamp to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 316 | "source": null, | Configuration field | Sets source to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 317 | "origin": "NONE", | Configuration field | Sets origin to "NONE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 318 | "reason": "No object source: No perception pipeline publishes results: the Booster SDK VisionClient (object / face detection) supports K1 and T1 only, not T2; a project pipeline is not built yet", | Configuration field | Sets reason to "No object source: No perception pipeline publishes results: the Booster SDK VisionClient (object / face detection) supports K1 and T1 only…. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 319 | "devices": [], | Configuration field | Sets devices to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 320 | "extensions": {}, | Configuration field | Sets extensions to {},. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 321 | "side": null, | Configuration field | Sets side to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 322 | "values": null | Configuration field | Sets values to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 323 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 324 | "perception": { | Configuration field | Sets perception to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 325 | "state": "NOT_REPORTED", | Configuration field | Sets state to "NOT_REPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 326 | "available": false, | Configuration field | Sets available to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 327 | "source": null, | Configuration field | Sets source to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 328 | "reason": "No perception pipeline publishes results: the Booster SDK VisionClient (object / face detection) supports K1 and T1 only, not T2; a project pipeline is not built yet" | Configuration field | Sets reason to "No perception pipeline publishes results: the Booster SDK VisionClient (object / face detection) supports K1 and T1 only, not T2; a projec…. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 329 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 330 | "actions": [ | Configuration field | Sets actions to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 331 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 332 | "id": "hand_ee_move", | Configuration field | Sets id to "hand_ee_move",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 333 | "label": "Hand End-Effector Move", | Configuration field | Sets label to "Hand End-Effector Move",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 334 | "kind": "cartesian", | Configuration field | Sets kind to "cartesian",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 335 | "effector": "arm", | Configuration field | Sets effector to "arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 336 | "side": null, | Configuration field | Sets side to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 337 | "group": "Cartesian Control", | Configuration field | Sets group to "Cartesian Control",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 338 | "description": "Cartesian single-hand motion", | Configuration field | Sets description to "Cartesian single-hand motion",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 339 | "availability": "UNAVAILABLE", | Configuration field | Sets availability to "UNAVAILABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 340 | "availability_detail": "Not supported on T2 (SDK 1.7.3)", | Configuration field | Sets availability_detail to "Not supported on T2 (SDK 1.7.3)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 341 | "modes": [], | Configuration field | Sets modes to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 342 | "mode_detail": null, | Configuration field | Sets mode_detail to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 343 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 344 | "requirement": null, | Configuration field | Sets requirement to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 345 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 346 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 347 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 348 | "t2_support": "NOT_T2_SUPPORTED", | Configuration field | Sets t2_support to "NOT_T2_SUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 349 | "sdk_call": "MoveHandEndEffector / V2", | Configuration field | Sets sdk_call to "MoveHandEndEffector / V2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 350 | "section": "Section 21" | Configuration field | Sets section to "Section 21". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 351 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 352 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 353 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 354 | "id": "dual_hand_ee_move", | Configuration field | Sets id to "dual_hand_ee_move",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 355 | "label": "Dual-Hand End-Effector Move", | Configuration field | Sets label to "Dual-Hand End-Effector Move",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 356 | "kind": "cartesian", | Configuration field | Sets kind to "cartesian",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 357 | "effector": "arm", | Configuration field | Sets effector to "arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 358 | "side": null, | Configuration field | Sets side to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 359 | "group": "Cartesian Control", | Configuration field | Sets group to "Cartesian Control",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 360 | "description": "Cartesian dual-hand motion", | Configuration field | Sets description to "Cartesian dual-hand motion",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 361 | "availability": "UNAVAILABLE", | Configuration field | Sets availability to "UNAVAILABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 362 | "availability_detail": "Not supported on T2 (SDK 1.7.3)", | Configuration field | Sets availability_detail to "Not supported on T2 (SDK 1.7.3)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 363 | "modes": [], | Configuration field | Sets modes to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 364 | "mode_detail": null, | Configuration field | Sets mode_detail to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 365 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 366 | "requirement": null, | Configuration field | Sets requirement to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 367 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 368 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 369 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 370 | "t2_support": "NOT_T2_SUPPORTED", | Configuration field | Sets t2_support to "NOT_T2_SUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 371 | "sdk_call": "MoveDualHandEndEffector", | Configuration field | Sets sdk_call to "MoveDualHandEndEffector",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 372 | "section": "Section 21" | Configuration field | Sets section to "Section 21". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 373 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 374 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 375 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 376 | "id": "hand_ee_stop", | Configuration field | Sets id to "hand_ee_stop",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 377 | "label": "Stop Hand End-Effector", | Configuration field | Sets label to "Stop Hand End-Effector",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 378 | "kind": "stop", | Configuration field | Sets kind to "stop",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 379 | "effector": "arm", | Configuration field | Sets effector to "arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 380 | "side": null, | Configuration field | Sets side to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 381 | "group": "Cartesian Control", | Configuration field | Sets group to "Cartesian Control",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 382 | "description": "Stop the K1/T1 Cartesian planner", | Configuration field | Sets description to "Stop the K1/T1 Cartesian planner",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 383 | "availability": "UNAVAILABLE", | Configuration field | Sets availability to "UNAVAILABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 384 | "availability_detail": "Not supported on T2 (SDK 1.7.3)", | Configuration field | Sets availability_detail to "Not supported on T2 (SDK 1.7.3)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 385 | "modes": [], | Configuration field | Sets modes to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 386 | "mode_detail": null, | Configuration field | Sets mode_detail to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 387 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 388 | "requirement": null, | Configuration field | Sets requirement to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 389 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 390 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 391 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 392 | "t2_support": "NOT_T2_SUPPORTED", | Configuration field | Sets t2_support to "NOT_T2_SUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 393 | "sdk_call": "StopHandEndEffector", | Configuration field | Sets sdk_call to "StopHandEndEffector",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 394 | "section": "Section 21" | Configuration field | Sets section to "Section 21". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 395 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 396 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 397 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 398 | "id": "upper_body_custom", | Configuration field | Sets id to "upper_body_custom",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 399 | "label": "Upper-Body Custom Control", | Configuration field | Sets label to "Upper-Body Custom Control",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 400 | "kind": "custom", | Configuration field | Sets kind to "custom",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 401 | "effector": "arm", | Configuration field | Sets effector to "arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 402 | "side": null, | Configuration field | Sets side to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 403 | "group": "Custom Control", | Configuration field | Sets group to "Custom Control",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 404 | "description": "Direct upper-body control", | Configuration field | Sets description to "Direct upper-body control",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 405 | "availability": "UNAVAILABLE", | Configuration field | Sets availability to "UNAVAILABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 406 | "availability_detail": "Excluded by project policy", | Configuration field | Sets availability_detail to "Excluded by project policy",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 407 | "modes": [], | Configuration field | Sets modes to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 408 | "mode_detail": null, | Configuration field | Sets mode_detail to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 409 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 410 | "requirement": null, | Configuration field | Sets requirement to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 411 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 412 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 413 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 414 | "t2_support": "EXCLUDED_BY_POLICY", | Configuration field | Sets t2_support to "EXCLUDED_BY_POLICY",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 415 | "sdk_call": "UpperBodyCustomControl", | Configuration field | Sets sdk_call to "UpperBodyCustomControl",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 416 | "section": "Section 24" | Configuration field | Sets section to "Section 24". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 417 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 418 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 419 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 420 | "id": "gripper_open_left", | Configuration field | Sets id to "gripper_open_left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 421 | "label": "Open Left", | Configuration field | Sets label to "Open Left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 422 | "kind": "open", | Configuration field | Sets kind to "open",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 423 | "effector": "gripper", | Configuration field | Sets effector to "gripper",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 424 | "side": "left", | Configuration field | Sets side to "left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 425 | "group": "Gripper", | Configuration field | Sets group to "Gripper",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 426 | "description": "Open the left gripper (position mode)", | Configuration field | Sets description to "Open the left gripper (position mode)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 427 | "availability": "DRY_RUN", | Configuration field | Sets availability to "DRY_RUN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 428 | "availability_detail": "T2-supported: dry-run validation only", | Configuration field | Sets availability_detail to "T2-supported: dry-run validation only",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 429 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 430 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 431 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 432 | "mode_detail": "Not an approved Booster action: dry run only.", | Configuration field | Sets mode_detail to "Not an approved Booster action: dry run only.",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 433 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 434 | "requirement": "Gripper end effector installed (JZ / YS gripper variant)", | Configuration field | Sets requirement to "Gripper end effector installed (JZ / YS gripper variant)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 435 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 436 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 437 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 438 | "t2_support": "SUPPORTED", | Configuration field | Sets t2_support to "SUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 439 | "sdk_call": "ControlGripper(LEFT, POSITION)", | Configuration field | Sets sdk_call to "ControlGripper(LEFT, POSITION)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 440 | "section": "Section 22" | Configuration field | Sets section to "Section 22". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 441 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 442 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 443 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 444 | "id": "gripper_close_left", | Configuration field | Sets id to "gripper_close_left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 445 | "label": "Close Left", | Configuration field | Sets label to "Close Left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 446 | "kind": "close", | Configuration field | Sets kind to "close",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 447 | "effector": "gripper", | Configuration field | Sets effector to "gripper",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 448 | "side": "left", | Configuration field | Sets side to "left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 449 | "group": "Gripper", | Configuration field | Sets group to "Gripper",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 450 | "description": "Close the left gripper (position mode)", | Configuration field | Sets description to "Close the left gripper (position mode)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 451 | "availability": "DRY_RUN", | Configuration field | Sets availability to "DRY_RUN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 452 | "availability_detail": "T2-supported: dry-run validation only", | Configuration field | Sets availability_detail to "T2-supported: dry-run validation only",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 453 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 454 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 455 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 456 | "mode_detail": "Not an approved Booster action: dry run only.", | Configuration field | Sets mode_detail to "Not an approved Booster action: dry run only.",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 457 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 458 | "requirement": "Gripper end effector installed (JZ / YS gripper variant)", | Configuration field | Sets requirement to "Gripper end effector installed (JZ / YS gripper variant)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 459 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 460 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 461 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 462 | "t2_support": "SUPPORTED", | Configuration field | Sets t2_support to "SUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 463 | "sdk_call": "ControlGripper(LEFT, POSITION)", | Configuration field | Sets sdk_call to "ControlGripper(LEFT, POSITION)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 464 | "section": "Section 22" | Configuration field | Sets section to "Section 22". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 465 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 466 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 467 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 468 | "id": "gripper_open_right", | Configuration field | Sets id to "gripper_open_right",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 469 | "label": "Open Right", | Configuration field | Sets label to "Open Right",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 470 | "kind": "open", | Configuration field | Sets kind to "open",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 471 | "effector": "gripper", | Configuration field | Sets effector to "gripper",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 472 | "side": "right", | Configuration field | Sets side to "right",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 473 | "group": "Gripper", | Configuration field | Sets group to "Gripper",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 474 | "description": "Open the right gripper (position mode)", | Configuration field | Sets description to "Open the right gripper (position mode)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 475 | "availability": "DRY_RUN", | Configuration field | Sets availability to "DRY_RUN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 476 | "availability_detail": "T2-supported: dry-run validation only", | Configuration field | Sets availability_detail to "T2-supported: dry-run validation only",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 477 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 478 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 479 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 480 | "mode_detail": "Not an approved Booster action: dry run only.", | Configuration field | Sets mode_detail to "Not an approved Booster action: dry run only.",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 481 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 482 | "requirement": "Gripper end effector installed (JZ / YS gripper variant)", | Configuration field | Sets requirement to "Gripper end effector installed (JZ / YS gripper variant)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 483 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 484 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 485 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 486 | "t2_support": "SUPPORTED", | Configuration field | Sets t2_support to "SUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 487 | "sdk_call": "ControlGripper(RIGHT, POSITION)", | Configuration field | Sets sdk_call to "ControlGripper(RIGHT, POSITION)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 488 | "section": "Section 22" | Configuration field | Sets section to "Section 22". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 489 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 490 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 491 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 492 | "id": "gripper_close_right", | Configuration field | Sets id to "gripper_close_right",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 493 | "label": "Close Right", | Configuration field | Sets label to "Close Right",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 494 | "kind": "close", | Configuration field | Sets kind to "close",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 495 | "effector": "gripper", | Configuration field | Sets effector to "gripper",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 496 | "side": "right", | Configuration field | Sets side to "right",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 497 | "group": "Gripper", | Configuration field | Sets group to "Gripper",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 498 | "description": "Close the right gripper (position mode)", | Configuration field | Sets description to "Close the right gripper (position mode)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 499 | "availability": "DRY_RUN", | Configuration field | Sets availability to "DRY_RUN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 500 | "availability_detail": "T2-supported: dry-run validation only", | Configuration field | Sets availability_detail to "T2-supported: dry-run validation only",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 501 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 502 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 503 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 504 | "mode_detail": "Not an approved Booster action: dry run only.", | Configuration field | Sets mode_detail to "Not an approved Booster action: dry run only.",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 505 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 506 | "requirement": "Gripper end effector installed (JZ / YS gripper variant)", | Configuration field | Sets requirement to "Gripper end effector installed (JZ / YS gripper variant)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 507 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 508 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 509 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 510 | "t2_support": "SUPPORTED", | Configuration field | Sets t2_support to "SUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 511 | "sdk_call": "ControlGripper(RIGHT, POSITION)", | Configuration field | Sets sdk_call to "ControlGripper(RIGHT, POSITION)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 512 | "section": "Section 22" | Configuration field | Sets section to "Section 22". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 513 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 514 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 515 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 516 | "id": "hand_open_left", | Configuration field | Sets id to "hand_open_left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 517 | "label": "Open Left Hand", | Configuration field | Sets label to "Open Left Hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 518 | "kind": "open", | Configuration field | Sets kind to "open",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 519 | "effector": "dexterous_hand", | Configuration field | Sets effector to "dexterous_hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 520 | "side": "left", | Configuration field | Sets side to "left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 521 | "group": "Dexterous Hand", | Configuration field | Sets group to "Dexterous Hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 522 | "description": "Open the left hand (all axes)", | Configuration field | Sets description to "Open the left hand (all axes)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 523 | "availability": "DRY_RUN", | Configuration field | Sets availability to "DRY_RUN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 524 | "availability_detail": "T2-supported: dry-run validation only", | Configuration field | Sets availability_detail to "T2-supported: dry-run validation only",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 525 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 526 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 527 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 528 | "mode_detail": "Not an approved Booster action: dry run only.", | Configuration field | Sets mode_detail to "Not an approved Booster action: dry run only.",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 529 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 530 | "requirement": "Dexterous hand installed and hand type verified (Section 23)", | Configuration field | Sets requirement to "Dexterous hand installed and hand type verified (Section 23)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 531 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 532 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 533 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 534 | "t2_support": "SUPPORTED", | Configuration field | Sets t2_support to "SUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 535 | "sdk_call": "ControlDexterousHand(LEFT, ...)", | Configuration field | Sets sdk_call to "ControlDexterousHand(LEFT, ...)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 536 | "section": "Section 23" | Configuration field | Sets section to "Section 23". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 537 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 538 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 539 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 540 | "id": "hand_close_left", | Configuration field | Sets id to "hand_close_left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 541 | "label": "Close Left Hand", | Configuration field | Sets label to "Close Left Hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 542 | "kind": "close", | Configuration field | Sets kind to "close",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 543 | "effector": "dexterous_hand", | Configuration field | Sets effector to "dexterous_hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 544 | "side": "left", | Configuration field | Sets side to "left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 545 | "group": "Dexterous Hand", | Configuration field | Sets group to "Dexterous Hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 546 | "description": "Close the left hand (all axes)", | Configuration field | Sets description to "Close the left hand (all axes)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 547 | "availability": "DRY_RUN", | Configuration field | Sets availability to "DRY_RUN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 548 | "availability_detail": "T2-supported: dry-run validation only", | Configuration field | Sets availability_detail to "T2-supported: dry-run validation only",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 549 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 550 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 551 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 552 | "mode_detail": "Not an approved Booster action: dry run only.", | Configuration field | Sets mode_detail to "Not an approved Booster action: dry run only.",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 553 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 554 | "requirement": "Dexterous hand installed and hand type verified (Section 23)", | Configuration field | Sets requirement to "Dexterous hand installed and hand type verified (Section 23)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 555 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 556 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 557 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 558 | "t2_support": "SUPPORTED", | Configuration field | Sets t2_support to "SUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 559 | "sdk_call": "ControlDexterousHand(LEFT, ...)", | Configuration field | Sets sdk_call to "ControlDexterousHand(LEFT, ...)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 560 | "section": "Section 23" | Configuration field | Sets section to "Section 23". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 561 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 562 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 563 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 564 | "id": "hand_open_right", | Configuration field | Sets id to "hand_open_right",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 565 | "label": "Open Right Hand", | Configuration field | Sets label to "Open Right Hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 566 | "kind": "open", | Configuration field | Sets kind to "open",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 567 | "effector": "dexterous_hand", | Configuration field | Sets effector to "dexterous_hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 568 | "side": "right", | Configuration field | Sets side to "right",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 569 | "group": "Dexterous Hand", | Configuration field | Sets group to "Dexterous Hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 570 | "description": "Open the right hand (all axes)", | Configuration field | Sets description to "Open the right hand (all axes)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 571 | "availability": "DRY_RUN", | Configuration field | Sets availability to "DRY_RUN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 572 | "availability_detail": "T2-supported: dry-run validation only", | Configuration field | Sets availability_detail to "T2-supported: dry-run validation only",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 573 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 574 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 575 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 576 | "mode_detail": "Not an approved Booster action: dry run only.", | Configuration field | Sets mode_detail to "Not an approved Booster action: dry run only.",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 577 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 578 | "requirement": "Dexterous hand installed and hand type verified (Section 23)", | Configuration field | Sets requirement to "Dexterous hand installed and hand type verified (Section 23)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 579 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 580 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 581 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 582 | "t2_support": "SUPPORTED", | Configuration field | Sets t2_support to "SUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 583 | "sdk_call": "ControlDexterousHand(RIGHT, ...)", | Configuration field | Sets sdk_call to "ControlDexterousHand(RIGHT, ...)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 584 | "section": "Section 23" | Configuration field | Sets section to "Section 23". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 585 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 586 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 587 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 588 | "id": "hand_close_right", | Configuration field | Sets id to "hand_close_right",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 589 | "label": "Close Right Hand", | Configuration field | Sets label to "Close Right Hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 590 | "kind": "close", | Configuration field | Sets kind to "close",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 591 | "effector": "dexterous_hand", | Configuration field | Sets effector to "dexterous_hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 592 | "side": "right", | Configuration field | Sets side to "right",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 593 | "group": "Dexterous Hand", | Configuration field | Sets group to "Dexterous Hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 594 | "description": "Close the right hand (all axes)", | Configuration field | Sets description to "Close the right hand (all axes)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 595 | "availability": "DRY_RUN", | Configuration field | Sets availability to "DRY_RUN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 596 | "availability_detail": "T2-supported: dry-run validation only", | Configuration field | Sets availability_detail to "T2-supported: dry-run validation only",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 597 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 598 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 599 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 600 | "mode_detail": "Not an approved Booster action: dry run only.", | Configuration field | Sets mode_detail to "Not an approved Booster action: dry run only.",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 601 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 602 | "requirement": "Dexterous hand installed and hand type verified (Section 23)", | Configuration field | Sets requirement to "Dexterous hand installed and hand type verified (Section 23)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 603 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 604 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 605 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 606 | "t2_support": "SUPPORTED", | Configuration field | Sets t2_support to "SUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 607 | "sdk_call": "ControlDexterousHand(RIGHT, ...)", | Configuration field | Sets sdk_call to "ControlDexterousHand(RIGHT, ...)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 608 | "section": "Section 23" | Configuration field | Sets section to "Section 23". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 609 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 610 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 611 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 612 | "id": "hand_grasp_left", | Configuration field | Sets id to "hand_grasp_left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 613 | "label": "Custom Grasp Left Hand", | Configuration field | Sets label to "Custom Grasp Left Hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 614 | "kind": "grasp", | Configuration field | Sets kind to "grasp",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 615 | "effector": "dexterous_hand", | Configuration field | Sets effector to "dexterous_hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 616 | "side": "left", | Configuration field | Sets side to "left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 617 | "group": "Dexterous Hand", | Configuration field | Sets group to "Dexterous Hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 618 | "description": "Close all axes of the left hand to a set closure (0 open, 1 closed)", | Configuration field | Sets description to "Close all axes of the left hand to a set closure (0 open, 1 closed)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 619 | "availability": "DRY_RUN", | Configuration field | Sets availability to "DRY_RUN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 620 | "availability_detail": "T2-supported: dry-run validation only", | Configuration field | Sets availability_detail to "T2-supported: dry-run validation only",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 621 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 622 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 623 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 624 | "mode_detail": "Not an approved Booster action: dry run only.", | Configuration field | Sets mode_detail to "Not an approved Booster action: dry run only.",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 625 | "param": "closure", | Configuration field | Sets param to "closure",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 626 | "requirement": "Dexterous hand installed and hand type verified (Section 23)", | Configuration field | Sets requirement to "Dexterous hand installed and hand type verified (Section 23)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 627 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 628 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 629 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 630 | "t2_support": "SUPPORTED", | Configuration field | Sets t2_support to "SUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 631 | "sdk_call": "ControlDexterousHand(LEFT, finger angles)", | Configuration field | Sets sdk_call to "ControlDexterousHand(LEFT, finger angles)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 632 | "section": "Section 23" | Configuration field | Sets section to "Section 23". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 633 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 634 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 635 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 636 | "id": "hand_grasp_right", | Configuration field | Sets id to "hand_grasp_right",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 637 | "label": "Custom Grasp Right Hand", | Configuration field | Sets label to "Custom Grasp Right Hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 638 | "kind": "grasp", | Configuration field | Sets kind to "grasp",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 639 | "effector": "dexterous_hand", | Configuration field | Sets effector to "dexterous_hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 640 | "side": "right", | Configuration field | Sets side to "right",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 641 | "group": "Dexterous Hand", | Configuration field | Sets group to "Dexterous Hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 642 | "description": "Close all axes of the right hand to a set closure (0 open, 1 closed)", | Configuration field | Sets description to "Close all axes of the right hand to a set closure (0 open, 1 closed)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 643 | "availability": "DRY_RUN", | Configuration field | Sets availability to "DRY_RUN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 644 | "availability_detail": "T2-supported: dry-run validation only", | Configuration field | Sets availability_detail to "T2-supported: dry-run validation only",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 645 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 646 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 647 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 648 | "mode_detail": "Not an approved Booster action: dry run only.", | Configuration field | Sets mode_detail to "Not an approved Booster action: dry run only.",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 649 | "param": "closure", | Configuration field | Sets param to "closure",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 650 | "requirement": "Dexterous hand installed and hand type verified (Section 23)", | Configuration field | Sets requirement to "Dexterous hand installed and hand type verified (Section 23)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 651 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 652 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 653 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 654 | "t2_support": "SUPPORTED", | Configuration field | Sets t2_support to "SUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 655 | "sdk_call": "ControlDexterousHand(RIGHT, finger angles)", | Configuration field | Sets sdk_call to "ControlDexterousHand(RIGHT, finger angles)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 656 | "section": "Section 23" | Configuration field | Sets section to "Section 23". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 657 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 658 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 659 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 660 | "actions_reason": "", | Configuration field | Sets actions_reason to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 661 | "commands": { | Configuration field | Sets commands to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 662 | "supported": true, | Configuration field | Sets supported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 663 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 664 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 665 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 666 | "detail": "Booster SDK end-effector actions through the Booster motion path: dry_run" | Configuration field | Sets detail to "Booster SDK end-effector actions through the Booster motion path: dry_run". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 667 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 668 | "last_request": null, | Configuration field | Sets last_request to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 669 | "issues": [ | Configuration field | Sets issues to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 670 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 671 | "code": "end_effector_unverified", | Configuration field | Sets code to "end_effector_unverified",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 672 | "severity": "info", | Configuration field | Sets severity to "info",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 673 | "message": "Which end effector is installed (gripper or dexterous hand) is not verified by the dashboard" | Configuration field | Sets message to "Which end effector is installed (gripper or dexterous hand) is not verified by the dashboard". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 674 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 675 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 676 | "code": "hand_state_not_reported", | Configuration field | Sets code to "hand_state_not_reported",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 677 | "severity": "info", | Configuration field | Sets severity to "info",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 678 | "message": "Hand / gripper state (rt/booster_hand_data) is not bridged to ROS 2: not published to the dashboard" | Configuration field | Sets message to "Hand / gripper state (rt/booster_hand_data) is not bridged to ROS 2: not published to the dashboard". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 679 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 680 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 681 | "code": "no_simulation", | Configuration field | Sets code to "no_simulation",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 682 | "severity": "info", | Configuration field | Sets severity to "info",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 683 | "message": "Simulation is not offered: hand and gripper actions are not approved in the Booster action port" | Configuration field | Sets message to "Simulation is not offered: hand and gripper actions are not approved in the Booster action port". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 684 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 685 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 686 | "code": "no_object_source", | Configuration field | Sets code to "no_object_source",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 687 | "severity": "info", | Configuration field | Sets severity to "info",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 688 | "message": "No object targets: No object source: No perception pipeline publishes results: the Booster SDK VisionClient (object / face detection) supports K1 and T1 only, not T2; a project pipeline is not built yet" | Configuration field | Sets message to "No object targets: No object source: No perception pipeline publishes results: the Booster SDK VisionClient (object / face detection) supp…. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 689 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 690 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 691 | "extensions": {} | Configuration field | Sets extensions to {}. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 692 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-12ca52377a965c"></a>

#### 10.652 Booster_T2/dashboard/frontend/src/test/fixtures/manipulation_booster_targets.json

- Package and format — · json · test/development. 711 lines.
- Role manipulation booster targets — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```json
    1  {
    2    "robot_id": "booster_t2",
    3    "server_time": 1790000000000.0,
    4    "capability": "available",
    5    "supported": true,
    6    "available": true,
    7    "origin": "ROBOT",
    8    "reason": "Booster SDK end-effector actions through the Booster motion path: dry_run",
    9    "execution": {
   10      "dry_run": true,
   11      "software_execution": true,
   12      "simulation": true,
   13      "real_adapter": true,
   14      "physical_execution": false,
   15      "cancel": false,
   16      "detail": "Requests go to the Booster action interface. Simulation runs the action lifecycle without the robot. Hardware adapter: no Booster RPC service is configured for this process; physical execution is disabled by policy. Physical execution is disabled by policy. No cancel: the Booster SDK has none."
   17    },
   18    "arms": [
   19      {
   20        "key": "arm:left",
   21        "label": "Left Arm",
   22        "supported": true,
   23        "available": true,
   24        "state": "LIVE",
   25        "freshness": {
   26          "received": true,
   27          "last_update": 1789999999818.0,
   28          "age_ms": 182,
   29          "stale": false,
   30          "stale_after_ms": 1000
   31        },
   32        "timestamp": 1789999999818.0,
   33        "source": "/low_state",
   34        "origin": "ROBOT",
   35        "reason": "",
   36        "devices": [],
   37        "extensions": {},
   38        "side": "left",
   39        "values": {
   40          "side": "left",
   41          "joints": [
   42            {
   43              "name": "left_shoulder_pitch",
   44              "index": 2,
   45              "group": "Left Arm",
   46              "reported": true,
   47              "position": 0.0,
   48              "velocity": 0.0,
   49              "effort": 0.0,
   50              "temperature_c": 40.0,
   51              "extensions": {
   52                "lost": 1
   53              }
   54            },
   55            {
   56              "name": "left_shoulder_roll",
   57              "index": 3,
   58              "group": "Left Arm",
   59              "reported": true,
   60              "position": 0.0,
   61              "velocity": 0.0,
   62              "effort": 0.0,
   63              "temperature_c": 40.0,
   64              "extensions": {
   65                "lost": 1
   66              }
   67            },
   68            {
   69              "name": "left_elbow_pitch",
   70              "index": 4,
   71              "group": "Left Arm",
   72              "reported": true,
   73              "position": 0.0,
   74              "velocity": 0.0,
   75              "effort": 0.0,
   76              "temperature_c": 40.0,
   77              "extensions": {
   78                "lost": 1
   79              }
   80            },
   81            {
   82              "name": "left_elbow_yaw",
   83              "index": 5,
   84              "group": "Left Arm",
   85              "reported": true,
   86              "position": 0.0,
   87              "velocity": 0.0,
   88              "effort": 0.0,
   89              "temperature_c": 40.0,
   90              "extensions": {
   91                "lost": 1
   92              }
   93            },
   94            {
   95              "name": "left_wrist_pitch",
   96              "index": 6,
   97              "group": "Left Arm",
   98              "reported": true,
   99              "position": 0.0,
  100              "velocity": 0.0,
  101              "effort": 0.0,
  102              "temperature_c": 40.0,
  103              "extensions": {
  104                "lost": 1
  105              }
  106            },
  107            {
  108              "name": "left_wrist_yaw",
  109              "index": 7,
  110              "group": "Left Arm",
  111              "reported": true,
  112              "position": 0.0,
  113              "velocity": 0.0,
  114              "effort": 0.0,
  115              "temperature_c": 40.0,
  116              "extensions": {
  117                "lost": 1
  118              }
  119            },
  120            {
  121              "name": "left_hand_roll",
  122              "index": 8,
  123              "group": "Left Arm",
  124              "reported": true,
  125              "position": 0.0,
  126              "velocity": 0.0,
  127              "effort": 0.0,
  128              "temperature_c": 40.0,
  129              "extensions": {
  130                "lost": 1
  131              }
  132            }
  133          ],
  134          "end_effector": null
  135        }
  136      },
  137      {
  138        "key": "arm:right",
  139        "label": "Right Arm",
  140        "supported": true,
  141        "available": true,
  142        "state": "LIVE",
  143        "freshness": {
  144          "received": true,
  145          "last_update": 1789999999818.0,
  146          "age_ms": 182,
  147          "stale": false,
  148          "stale_after_ms": 1000
  149        },
  150        "timestamp": 1789999999818.0,
  151        "source": "/low_state",
  152        "origin": "ROBOT",
  153        "reason": "",
  154        "devices": [],
  155        "extensions": {},
  156        "side": "right",
  157        "values": {
  158          "side": "right",
  159          "joints": [
  160            {
  161              "name": "right_shoulder_pitch",
  162              "index": 9,
  163              "group": "Right Arm",
  164              "reported": true,
  165              "position": 0.0,
  166              "velocity": 0.0,
  167              "effort": 0.0,
  168              "temperature_c": 40.0,
  169              "extensions": {
  170                "lost": 1
  171              }
  172            },
  173            {
  174              "name": "right_shoulder_roll",
  175              "index": 10,
  176              "group": "Right Arm",
  177              "reported": true,
  178              "position": 0.0,
  179              "velocity": 0.0,
  180              "effort": 0.0,
  181              "temperature_c": 40.0,
  182              "extensions": {
  183                "lost": 1
  184              }
  185            },
  186            {
  187              "name": "right_elbow_pitch",
  188              "index": 11,
  189              "group": "Right Arm",
  190              "reported": true,
  191              "position": 0.0,
  192              "velocity": 0.0,
  193              "effort": 0.0,
  194              "temperature_c": 40.0,
  195              "extensions": {
  196                "lost": 1
  197              }
  198            },
  199            {
  200              "name": "right_elbow_yaw",
  201              "index": 12,
  202              "group": "Right Arm",
  203              "reported": true,
  204              "position": 0.0,
  205              "velocity": 0.0,
  206              "effort": 0.0,
  207              "temperature_c": 40.0,
  208              "extensions": {
  209                "lost": 1
  210              }
  211            },
  212            {
  213              "name": "right_wrist_pitch",
  214              "index": 13,
  215              "group": "Right Arm",
  216              "reported": true,
  217              "position": 0.0,
  218              "velocity": 0.0,
  219              "effort": 0.0,
  220              "temperature_c": 40.0,
  221              "extensions": {
  222                "lost": 1
  223              }
  224            },
  225            {
  226              "name": "right_wrist_yaw",
  227              "index": 14,
  228              "group": "Right Arm",
  229              "reported": true,
  230              "position": 0.0,
  231              "velocity": 0.0,
  232              "effort": 0.0,
  233              "temperature_c": 40.0,
  234              "extensions": {
  235                "lost": 1
  236              }
  237            },
  238            {
  239              "name": "right_hand_roll",
  240              "index": 15,
  241              "group": "Right Arm",
  242              "reported": true,
  243              "position": 0.0,
  244              "velocity": 0.0,
  245              "effort": 0.0,
  246              "temperature_c": 40.0,
  247              "extensions": {
  248                "lost": 1
  249              }
  250            }
  251          ],
  252          "end_effector": null
  253        }
  254      }
  255    ],
  256    "arms_reason": "",
  257    "hands": [
  258      {
  259        "key": "hand:left",
  260        "label": "Left hand / gripper",
  261        "supported": false,
  262        "available": false,
  263        "state": "NOT_REPORTED",
  264        "freshness": null,
  265        "timestamp": null,
  266        "source": null,
  267        "origin": "NONE",
  268        "reason": "Hand / gripper state (rt/booster_hand_data) is not bridged to ROS 2: not published to the dashboard",
  269        "devices": [],
  270        "extensions": {},
  271        "side": "left",
  272        "values": null
  273      },
  274      {
  275        "key": "hand:right",
  276        "label": "Right hand / gripper",
  277        "supported": false,
  278        "available": false,
  279        "state": "NOT_REPORTED",
  280        "freshness": null,
  281        "timestamp": null,
  282        "source": null,
  283        "origin": "NONE",
  284        "reason": "Hand / gripper state (rt/booster_hand_data) is not bridged to ROS 2: not published to the dashboard",
  285        "devices": [],
  286        "extensions": {},
  287        "side": "right",
  288        "values": null
  289      }
  290    ],
  291    "hands_reason": "",
  292    "activity": {
  293      "key": "activity",
  294      "label": "Manipulation activity",
  295      "supported": false,
  296      "available": false,
  297      "state": "NOT_REPORTED",
  298      "freshness": null,
  299      "timestamp": null,
  300      "source": null,
  301      "origin": "NONE",
  302      "reason": "The Booster ROS 2 interface reports no manipulation task state",
  303      "devices": [],
  304      "extensions": {},
  305      "side": null,
  306      "values": null
  307    },
  308    "targets": {
  309      "key": "targets",
  310      "label": "Object targets",
  311      "supported": true,
  312      "available": true,
  313      "state": "LIVE",
  314      "freshness": {
  315        "received": true,
  316        "last_update": 1790000000000.0,
  317        "age_ms": 0,
  318        "stale": false,
  319        "stale_after_ms": 1000
  320      },
  321      "timestamp": 1790000000000.0,
  322      "source": "fixture:/perception/frame",
  323      "origin": "MOCK",
  324      "reason": "",
  325      "devices": [],
  326      "extensions": {},
  327      "side": null,
  328      "values": {
  329        "targets": [
  330          {
  331            "id": "1",
  332            "label": "person",
  333            "source": "fixture:/perception/frame",
  334            "confidence": 0.5,
  335            "pose": null,
  336            "bbox": {
  337              "x": 10.0,
  338              "y": 20.0,
  339              "width": 32.0,
  340              "height": 64.0,
  341              "unit": "px"
  342            },
  343            "timestamp": 1790000000000.0
  344          }
  345        ]
  346      }
  347    },
  348    "perception": {
  349      "state": "LIVE",
  350      "available": true,
  351      "source": "fixture:/perception/frame",
  352      "reason": ""
  353    },
  354    "actions": [
  355      {
  356        "id": "hand_ee_move",
  357        "label": "Hand End-Effector Move",
  358        "kind": "cartesian",
  359        "effector": "arm",
  360        "side": null,
  361        "group": "Cartesian Control",
  362        "description": "Cartesian single-hand motion",
  363        "availability": "UNAVAILABLE",
  364        "availability_detail": "Not supported on T2 (SDK 1.7.3)",
  365        "modes": [],
  366        "mode_detail": null,
  367        "param": null,
  368        "requirement": null,
  369        "hazard": null,
  370        "protected": false,
  371        "extensions": {
  372          "t2_support": "NOT_T2_SUPPORTED",
  373          "sdk_call": "MoveHandEndEffector / V2",
  374          "section": "Section 21"
  375        }
  376      },
  377      {
  378        "id": "dual_hand_ee_move",
  379        "label": "Dual-Hand End-Effector Move",
  380        "kind": "cartesian",
  381        "effector": "arm",
  382        "side": null,
  383        "group": "Cartesian Control",
  384        "description": "Cartesian dual-hand motion",
  385        "availability": "UNAVAILABLE",
  386        "availability_detail": "Not supported on T2 (SDK 1.7.3)",
  387        "modes": [],
  388        "mode_detail": null,
  389        "param": null,
  390        "requirement": null,
  391        "hazard": null,
  392        "protected": false,
  393        "extensions": {
  394          "t2_support": "NOT_T2_SUPPORTED",
  395          "sdk_call": "MoveDualHandEndEffector",
  396          "section": "Section 21"
  397        }
  398      },
  399      {
  400        "id": "hand_ee_stop",
  401        "label": "Stop Hand End-Effector",
  402        "kind": "stop",
  403        "effector": "arm",
  404        "side": null,
  405        "group": "Cartesian Control",
  406        "description": "Stop the K1/T1 Cartesian planner",
  407        "availability": "UNAVAILABLE",
  408        "availability_detail": "Not supported on T2 (SDK 1.7.3)",
  409        "modes": [],
  410        "mode_detail": null,
  411        "param": null,
  412        "requirement": null,
  413        "hazard": null,
  414        "protected": false,
  415        "extensions": {
  416          "t2_support": "NOT_T2_SUPPORTED",
  417          "sdk_call": "StopHandEndEffector",
  418          "section": "Section 21"
  419        }
  420      },
  421      {
  422        "id": "upper_body_custom",
  423        "label": "Upper-Body Custom Control",
  424        "kind": "custom",
  425        "effector": "arm",
  426        "side": null,
  427        "group": "Custom Control",
  428        "description": "Direct upper-body control",
  429        "availability": "UNAVAILABLE",
  430        "availability_detail": "Excluded by project policy",
  431        "modes": [],
  432        "mode_detail": null,
  433        "param": null,
  434        "requirement": null,
  435        "hazard": null,
  436        "protected": false,
  437        "extensions": {
  438          "t2_support": "EXCLUDED_BY_POLICY",
  439          "sdk_call": "UpperBodyCustomControl",
  440          "section": "Section 24"
  441        }
  442      },
  443      {
  444        "id": "gripper_open_left",
  445        "label": "Open Left",
  446        "kind": "open",
  447        "effector": "gripper",
  448        "side": "left",
  449        "group": "Gripper",
  450        "description": "Open the left gripper (position mode)",
  451        "availability": "DRY_RUN",
  452        "availability_detail": "T2-supported: dry-run validation only",
  453        "modes": [
  454          "dry_run"
  455        ],
  456        "mode_detail": "Not an approved Booster action: dry run only.",
  457        "param": null,
  458        "requirement": "Gripper end effector installed (JZ / YS gripper variant)",
  459        "hazard": null,
  460        "protected": false,
  461        "extensions": {
  462          "t2_support": "SUPPORTED",
  463          "sdk_call": "ControlGripper(LEFT, POSITION)",
  464          "section": "Section 22"
  465        }
  466      },
  467      {
  468        "id": "gripper_close_left",
  469        "label": "Close Left",
  470        "kind": "close",
  471        "effector": "gripper",
  472        "side": "left",
  473        "group": "Gripper",
  474        "description": "Close the left gripper (position mode)",
  475        "availability": "DRY_RUN",
  476        "availability_detail": "T2-supported: dry-run validation only",
  477        "modes": [
  478          "dry_run"
  479        ],
  480        "mode_detail": "Not an approved Booster action: dry run only.",
  481        "param": null,
  482        "requirement": "Gripper end effector installed (JZ / YS gripper variant)",
  483        "hazard": null,
  484        "protected": false,
  485        "extensions": {
  486          "t2_support": "SUPPORTED",
  487          "sdk_call": "ControlGripper(LEFT, POSITION)",
  488          "section": "Section 22"
  489        }
  490      },
  491      {
  492        "id": "gripper_open_right",
  493        "label": "Open Right",
  494        "kind": "open",
  495        "effector": "gripper",
  496        "side": "right",
  497        "group": "Gripper",
  498        "description": "Open the right gripper (position mode)",
  499        "availability": "DRY_RUN",
  500        "availability_detail": "T2-supported: dry-run validation only",
  501        "modes": [
  502          "dry_run"
  503        ],
  504        "mode_detail": "Not an approved Booster action: dry run only.",
  505        "param": null,
  506        "requirement": "Gripper end effector installed (JZ / YS gripper variant)",
  507        "hazard": null,
  508        "protected": false,
  509        "extensions": {
  510          "t2_support": "SUPPORTED",
  511          "sdk_call": "ControlGripper(RIGHT, POSITION)",
  512          "section": "Section 22"
  513        }
  514      },
  515      {
  516        "id": "gripper_close_right",
  517        "label": "Close Right",
  518        "kind": "close",
  519        "effector": "gripper",
  520        "side": "right",
  521        "group": "Gripper",
  522        "description": "Close the right gripper (position mode)",
  523        "availability": "DRY_RUN",
  524        "availability_detail": "T2-supported: dry-run validation only",
  525        "modes": [
  526          "dry_run"
  527        ],
  528        "mode_detail": "Not an approved Booster action: dry run only.",
  529        "param": null,
  530        "requirement": "Gripper end effector installed (JZ / YS gripper variant)",
  531        "hazard": null,
  532        "protected": false,
  533        "extensions": {
  534          "t2_support": "SUPPORTED",
  535          "sdk_call": "ControlGripper(RIGHT, POSITION)",
  536          "section": "Section 22"
  537        }
  538      },
  539      {
  540        "id": "hand_open_left",
  541        "label": "Open Left Hand",
  542        "kind": "open",
  543        "effector": "dexterous_hand",
  544        "side": "left",
  545        "group": "Dexterous Hand",
  546        "description": "Open the left hand (all axes)",
  547        "availability": "DRY_RUN",
  548        "availability_detail": "T2-supported: dry-run validation only",
  549        "modes": [
  550          "dry_run"
  551        ],
  552        "mode_detail": "Not an approved Booster action: dry run only.",
  553        "param": null,
  554        "requirement": "Dexterous hand installed and hand type verified (Section 23)",
  555        "hazard": null,
  556        "protected": false,
  557        "extensions": {
  558          "t2_support": "SUPPORTED",
  559          "sdk_call": "ControlDexterousHand(LEFT, ...)",
  560          "section": "Section 23"
  561        }
  562      },
  563      {
  564        "id": "hand_close_left",
  565        "label": "Close Left Hand",
  566        "kind": "close",
  567        "effector": "dexterous_hand",
  568        "side": "left",
  569        "group": "Dexterous Hand",
  570        "description": "Close the left hand (all axes)",
  571        "availability": "DRY_RUN",
  572        "availability_detail": "T2-supported: dry-run validation only",
  573        "modes": [
  574          "dry_run"
  575        ],
  576        "mode_detail": "Not an approved Booster action: dry run only.",
  577        "param": null,
  578        "requirement": "Dexterous hand installed and hand type verified (Section 23)",
  579        "hazard": null,
  580        "protected": false,
  581        "extensions": {
  582          "t2_support": "SUPPORTED",
  583          "sdk_call": "ControlDexterousHand(LEFT, ...)",
  584          "section": "Section 23"
  585        }
  586      },
  587      {
  588        "id": "hand_open_right",
  589        "label": "Open Right Hand",
  590        "kind": "open",
  591        "effector": "dexterous_hand",
  592        "side": "right",
  593        "group": "Dexterous Hand",
  594        "description": "Open the right hand (all axes)",
  595        "availability": "DRY_RUN",
  596        "availability_detail": "T2-supported: dry-run validation only",
  597        "modes": [
  598          "dry_run"
  599        ],
  600        "mode_detail": "Not an approved Booster action: dry run only.",
  601        "param": null,
  602        "requirement": "Dexterous hand installed and hand type verified (Section 23)",
  603        "hazard": null,
  604        "protected": false,
  605        "extensions": {
  606          "t2_support": "SUPPORTED",
  607          "sdk_call": "ControlDexterousHand(RIGHT, ...)",
  608          "section": "Section 23"
  609        }
  610      },
  611      {
  612        "id": "hand_close_right",
  613        "label": "Close Right Hand",
  614        "kind": "close",
  615        "effector": "dexterous_hand",
  616        "side": "right",
  617        "group": "Dexterous Hand",
  618        "description": "Close the right hand (all axes)",
  619        "availability": "DRY_RUN",
  620        "availability_detail": "T2-supported: dry-run validation only",
  621        "modes": [
  622          "dry_run"
  623        ],
  624        "mode_detail": "Not an approved Booster action: dry run only.",
  625        "param": null,
  626        "requirement": "Dexterous hand installed and hand type verified (Section 23)",
  627        "hazard": null,
  628        "protected": false,
  629        "extensions": {
  630          "t2_support": "SUPPORTED",
  631          "sdk_call": "ControlDexterousHand(RIGHT, ...)",
  632          "section": "Section 23"
  633        }
  634      },
  635      {
  636        "id": "hand_grasp_left",
  637        "label": "Custom Grasp Left Hand",
  638        "kind": "grasp",
  639        "effector": "dexterous_hand",
  640        "side": "left",
  641        "group": "Dexterous Hand",
  642        "description": "Close all axes of the left hand to a set closure (0 open, 1 closed)",
  643        "availability": "DRY_RUN",
  644        "availability_detail": "T2-supported: dry-run validation only",
  645        "modes": [
  646          "dry_run"
  647        ],
  648        "mode_detail": "Not an approved Booster action: dry run only.",
  649        "param": "closure",
  650        "requirement": "Dexterous hand installed and hand type verified (Section 23)",
  651        "hazard": null,
  652        "protected": false,
  653        "extensions": {
  654          "t2_support": "SUPPORTED",
  655          "sdk_call": "ControlDexterousHand(LEFT, finger angles)",
  656          "section": "Section 23"
  657        }
  658      },
  659      {
  660        "id": "hand_grasp_right",
  661        "label": "Custom Grasp Right Hand",
  662        "kind": "grasp",
  663        "effector": "dexterous_hand",
  664        "side": "right",
  665        "group": "Dexterous Hand",
  666        "description": "Close all axes of the right hand to a set closure (0 open, 1 closed)",
  667        "availability": "DRY_RUN",
  668        "availability_detail": "T2-supported: dry-run validation only",
  669        "modes": [
  670          "dry_run"
  671        ],
  672        "mode_detail": "Not an approved Booster action: dry run only.",
  673        "param": "closure",
  674        "requirement": "Dexterous hand installed and hand type verified (Section 23)",
  675        "hazard": null,
  676        "protected": false,
  677        "extensions": {
  678          "t2_support": "SUPPORTED",
  679          "sdk_call": "ControlDexterousHand(RIGHT, finger angles)",
  680          "section": "Section 23"
  681        }
  682      }
  683    ],
  684    "actions_reason": "",
  685    "commands": {
  686      "supported": true,
  687      "modes": [
  688        "dry_run"
  689      ],
  690      "detail": "Booster SDK end-effector actions through the Booster motion path: dry_run"
  691    },
  692    "last_request": null,
  693    "issues": [
  694      {
  695        "code": "end_effector_unverified",
  696        "severity": "info",
  697        "message": "Which end effector is installed (gripper or dexterous hand) is not verified by the dashboard"
  698      },
  699      {
  700        "code": "hand_state_not_reported",
  701        "severity": "info",
  702        "message": "Hand / gripper state (rt/booster_hand_data) is not bridged to ROS 2: not published to the dashboard"
  703      },
  704      {
  705        "code": "no_simulation",
  706        "severity": "info",
  707        "message": "Simulation is not offered: hand and gripper actions are not approved in the Booster action port"
  708      }
  709    ],
  710    "extensions": {}
  711  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 2 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3 | "server_time": 1790000000000.0, | Configuration field | Sets server_time to 1790000000000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 4 | "capability": "available", | Configuration field | Sets capability to "available",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 5 | "supported": true, | Configuration field | Sets supported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 6 | "available": true, | Configuration field | Sets available to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 7 | "origin": "ROBOT", | Configuration field | Sets origin to "ROBOT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 8 | "reason": "Booster SDK end-effector actions through the Booster motion path: dry_run", | Configuration field | Sets reason to "Booster SDK end-effector actions through the Booster motion path: dry_run",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 9 | "execution": { | Configuration field | Sets execution to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 10 | "dry_run": true, | Configuration field | Sets dry_run to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 11 | "software_execution": true, | Configuration field | Sets software_execution to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 12 | "simulation": true, | Configuration field | Sets simulation to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 13 | "real_adapter": true, | Configuration field | Sets real_adapter to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 14 | "physical_execution": false, | Configuration field | Sets physical_execution to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 15 | "cancel": false, | Configuration field | Sets cancel to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 16 | "detail": "Requests go to the Booster action interface. Simulation runs the action lifecycle without the robot. Hardware adapter: no Booster RPC service is configured for this process; physical execution is disabled by policy. Physical execution is disabled by policy. No cancel: the Booster SDK has none." | Configuration field | Sets detail to "Requests go to the Booster action interface. Simulation runs the action lifecycle without the robot. Hardware adapter: no Booster RPC serv…. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 17 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 | "arms": [ | Configuration field | Sets arms to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 19 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 | "key": "arm:left", | Configuration field | Sets key to "arm:left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 21 | "label": "Left Arm", | Configuration field | Sets label to "Left Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 22 | "supported": true, | Configuration field | Sets supported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 23 | "available": true, | Configuration field | Sets available to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 24 | "state": "LIVE", | Configuration field | Sets state to "LIVE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 25 | "freshness": { | Configuration field | Sets freshness to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 26 | "received": true, | Configuration field | Sets received to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 27 | "last_update": 1789999999818.0, | Configuration field | Sets last_update to 1789999999818.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 28 | "age_ms": 182, | Configuration field | Sets age_ms to 182,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 29 | "stale": false, | Configuration field | Sets stale to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 30 | "stale_after_ms": 1000 | Configuration field | Sets stale_after_ms to 1000. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 31 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 32 | "timestamp": 1789999999818.0, | Configuration field | Sets timestamp to 1789999999818.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 33 | "source": "/low_state", | Configuration field | Sets source to "/low_state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 34 | "origin": "ROBOT", | Configuration field | Sets origin to "ROBOT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 35 | "reason": "", | Configuration field | Sets reason to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 36 | "devices": [], | Configuration field | Sets devices to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 37 | "extensions": {}, | Configuration field | Sets extensions to {},. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 38 | "side": "left", | Configuration field | Sets side to "left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 39 | "values": { | Configuration field | Sets values to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 40 | "side": "left", | Configuration field | Sets side to "left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 41 | "joints": [ | Configuration field | Sets joints to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 42 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 43 | "name": "left_shoulder_pitch", | Configuration field | Sets name to "left_shoulder_pitch",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 44 | "index": 2, | Configuration field | Sets index to 2,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 45 | "group": "Left Arm", | Configuration field | Sets group to "Left Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 46 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 47 | "position": 0.0, | Configuration field | Sets position to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 48 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 49 | "effort": 0.0, | Configuration field | Sets effort to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 50 | "temperature_c": 40.0, | Configuration field | Sets temperature_c to 40.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 51 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 52 | "lost": 1 | Configuration field | Sets lost to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 53 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 54 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 55 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 56 | "name": "left_shoulder_roll", | Configuration field | Sets name to "left_shoulder_roll",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 57 | "index": 3, | Configuration field | Sets index to 3,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 58 | "group": "Left Arm", | Configuration field | Sets group to "Left Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 59 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 60 | "position": 0.0, | Configuration field | Sets position to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 61 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 62 | "effort": 0.0, | Configuration field | Sets effort to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 63 | "temperature_c": 40.0, | Configuration field | Sets temperature_c to 40.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 64 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 65 | "lost": 1 | Configuration field | Sets lost to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 66 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 67 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 68 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 69 | "name": "left_elbow_pitch", | Configuration field | Sets name to "left_elbow_pitch",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 70 | "index": 4, | Configuration field | Sets index to 4,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 71 | "group": "Left Arm", | Configuration field | Sets group to "Left Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 72 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 73 | "position": 0.0, | Configuration field | Sets position to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 74 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 75 | "effort": 0.0, | Configuration field | Sets effort to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 76 | "temperature_c": 40.0, | Configuration field | Sets temperature_c to 40.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 77 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 78 | "lost": 1 | Configuration field | Sets lost to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 79 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 80 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 81 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 82 | "name": "left_elbow_yaw", | Configuration field | Sets name to "left_elbow_yaw",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 83 | "index": 5, | Configuration field | Sets index to 5,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 84 | "group": "Left Arm", | Configuration field | Sets group to "Left Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 85 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 86 | "position": 0.0, | Configuration field | Sets position to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 87 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 88 | "effort": 0.0, | Configuration field | Sets effort to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 89 | "temperature_c": 40.0, | Configuration field | Sets temperature_c to 40.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 90 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 91 | "lost": 1 | Configuration field | Sets lost to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 92 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 93 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 94 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 95 | "name": "left_wrist_pitch", | Configuration field | Sets name to "left_wrist_pitch",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 96 | "index": 6, | Configuration field | Sets index to 6,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 97 | "group": "Left Arm", | Configuration field | Sets group to "Left Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 98 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 99 | "position": 0.0, | Configuration field | Sets position to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 100 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 101 | "effort": 0.0, | Configuration field | Sets effort to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 102 | "temperature_c": 40.0, | Configuration field | Sets temperature_c to 40.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 103 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 104 | "lost": 1 | Configuration field | Sets lost to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 105 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 106 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 107 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 108 | "name": "left_wrist_yaw", | Configuration field | Sets name to "left_wrist_yaw",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 109 | "index": 7, | Configuration field | Sets index to 7,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 110 | "group": "Left Arm", | Configuration field | Sets group to "Left Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 111 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 112 | "position": 0.0, | Configuration field | Sets position to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 113 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 114 | "effort": 0.0, | Configuration field | Sets effort to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 115 | "temperature_c": 40.0, | Configuration field | Sets temperature_c to 40.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 116 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 117 | "lost": 1 | Configuration field | Sets lost to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 118 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 119 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 120 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 121 | "name": "left_hand_roll", | Configuration field | Sets name to "left_hand_roll",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 122 | "index": 8, | Configuration field | Sets index to 8,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 123 | "group": "Left Arm", | Configuration field | Sets group to "Left Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 124 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 125 | "position": 0.0, | Configuration field | Sets position to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 126 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 127 | "effort": 0.0, | Configuration field | Sets effort to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 128 | "temperature_c": 40.0, | Configuration field | Sets temperature_c to 40.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 129 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 130 | "lost": 1 | Configuration field | Sets lost to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 131 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 132 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 133 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 134 | "end_effector": null | Configuration field | Sets end_effector to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 135 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 136 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 137 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 138 | "key": "arm:right", | Configuration field | Sets key to "arm:right",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 139 | "label": "Right Arm", | Configuration field | Sets label to "Right Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 140 | "supported": true, | Configuration field | Sets supported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 141 | "available": true, | Configuration field | Sets available to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 142 | "state": "LIVE", | Configuration field | Sets state to "LIVE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 143 | "freshness": { | Configuration field | Sets freshness to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 144 | "received": true, | Configuration field | Sets received to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 145 | "last_update": 1789999999818.0, | Configuration field | Sets last_update to 1789999999818.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 146 | "age_ms": 182, | Configuration field | Sets age_ms to 182,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 147 | "stale": false, | Configuration field | Sets stale to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 148 | "stale_after_ms": 1000 | Configuration field | Sets stale_after_ms to 1000. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 149 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 150 | "timestamp": 1789999999818.0, | Configuration field | Sets timestamp to 1789999999818.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 151 | "source": "/low_state", | Configuration field | Sets source to "/low_state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 152 | "origin": "ROBOT", | Configuration field | Sets origin to "ROBOT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 153 | "reason": "", | Configuration field | Sets reason to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 154 | "devices": [], | Configuration field | Sets devices to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 155 | "extensions": {}, | Configuration field | Sets extensions to {},. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 156 | "side": "right", | Configuration field | Sets side to "right",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 157 | "values": { | Configuration field | Sets values to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 158 | "side": "right", | Configuration field | Sets side to "right",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 159 | "joints": [ | Configuration field | Sets joints to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 160 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 161 | "name": "right_shoulder_pitch", | Configuration field | Sets name to "right_shoulder_pitch",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 162 | "index": 9, | Configuration field | Sets index to 9,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 163 | "group": "Right Arm", | Configuration field | Sets group to "Right Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 164 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 165 | "position": 0.0, | Configuration field | Sets position to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 166 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 167 | "effort": 0.0, | Configuration field | Sets effort to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 168 | "temperature_c": 40.0, | Configuration field | Sets temperature_c to 40.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 169 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 170 | "lost": 1 | Configuration field | Sets lost to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 171 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 172 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 173 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 174 | "name": "right_shoulder_roll", | Configuration field | Sets name to "right_shoulder_roll",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 175 | "index": 10, | Configuration field | Sets index to 10,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 176 | "group": "Right Arm", | Configuration field | Sets group to "Right Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 177 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 178 | "position": 0.0, | Configuration field | Sets position to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 179 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 180 | "effort": 0.0, | Configuration field | Sets effort to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 181 | "temperature_c": 40.0, | Configuration field | Sets temperature_c to 40.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 182 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 183 | "lost": 1 | Configuration field | Sets lost to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 184 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 185 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 186 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 187 | "name": "right_elbow_pitch", | Configuration field | Sets name to "right_elbow_pitch",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 188 | "index": 11, | Configuration field | Sets index to 11,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 189 | "group": "Right Arm", | Configuration field | Sets group to "Right Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 190 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 191 | "position": 0.0, | Configuration field | Sets position to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 192 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 193 | "effort": 0.0, | Configuration field | Sets effort to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 194 | "temperature_c": 40.0, | Configuration field | Sets temperature_c to 40.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 195 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 196 | "lost": 1 | Configuration field | Sets lost to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 197 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 198 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 199 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 200 | "name": "right_elbow_yaw", | Configuration field | Sets name to "right_elbow_yaw",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 201 | "index": 12, | Configuration field | Sets index to 12,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 202 | "group": "Right Arm", | Configuration field | Sets group to "Right Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 203 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 204 | "position": 0.0, | Configuration field | Sets position to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 205 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 206 | "effort": 0.0, | Configuration field | Sets effort to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 207 | "temperature_c": 40.0, | Configuration field | Sets temperature_c to 40.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 208 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 209 | "lost": 1 | Configuration field | Sets lost to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 210 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 211 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 212 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 213 | "name": "right_wrist_pitch", | Configuration field | Sets name to "right_wrist_pitch",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 214 | "index": 13, | Configuration field | Sets index to 13,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 215 | "group": "Right Arm", | Configuration field | Sets group to "Right Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 216 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 217 | "position": 0.0, | Configuration field | Sets position to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 218 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 219 | "effort": 0.0, | Configuration field | Sets effort to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 220 | "temperature_c": 40.0, | Configuration field | Sets temperature_c to 40.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 221 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 222 | "lost": 1 | Configuration field | Sets lost to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 223 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 224 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 225 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 226 | "name": "right_wrist_yaw", | Configuration field | Sets name to "right_wrist_yaw",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 227 | "index": 14, | Configuration field | Sets index to 14,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 228 | "group": "Right Arm", | Configuration field | Sets group to "Right Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 229 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 230 | "position": 0.0, | Configuration field | Sets position to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 231 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 232 | "effort": 0.0, | Configuration field | Sets effort to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 233 | "temperature_c": 40.0, | Configuration field | Sets temperature_c to 40.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 234 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 235 | "lost": 1 | Configuration field | Sets lost to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 236 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 237 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 238 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 239 | "name": "right_hand_roll", | Configuration field | Sets name to "right_hand_roll",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 240 | "index": 15, | Configuration field | Sets index to 15,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 241 | "group": "Right Arm", | Configuration field | Sets group to "Right Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 242 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 243 | "position": 0.0, | Configuration field | Sets position to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 244 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 245 | "effort": 0.0, | Configuration field | Sets effort to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 246 | "temperature_c": 40.0, | Configuration field | Sets temperature_c to 40.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 247 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 248 | "lost": 1 | Configuration field | Sets lost to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 249 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 250 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 251 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 252 | "end_effector": null | Configuration field | Sets end_effector to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 253 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 254 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 255 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 256 | "arms_reason": "", | Configuration field | Sets arms_reason to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 257 | "hands": [ | Configuration field | Sets hands to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 258 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 259 | "key": "hand:left", | Configuration field | Sets key to "hand:left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 260 | "label": "Left hand / gripper", | Configuration field | Sets label to "Left hand / gripper",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 261 | "supported": false, | Configuration field | Sets supported to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 262 | "available": false, | Configuration field | Sets available to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 263 | "state": "NOT_REPORTED", | Configuration field | Sets state to "NOT_REPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 264 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 265 | "timestamp": null, | Configuration field | Sets timestamp to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 266 | "source": null, | Configuration field | Sets source to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 267 | "origin": "NONE", | Configuration field | Sets origin to "NONE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 268 | "reason": "Hand / gripper state (rt/booster_hand_data) is not bridged to ROS 2: not published to the dashboard", | Configuration field | Sets reason to "Hand / gripper state (rt/booster_hand_data) is not bridged to ROS 2: not published to the dashboard",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 269 | "devices": [], | Configuration field | Sets devices to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 270 | "extensions": {}, | Configuration field | Sets extensions to {},. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 271 | "side": "left", | Configuration field | Sets side to "left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 272 | "values": null | Configuration field | Sets values to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 273 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 274 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 275 | "key": "hand:right", | Configuration field | Sets key to "hand:right",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 276 | "label": "Right hand / gripper", | Configuration field | Sets label to "Right hand / gripper",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 277 | "supported": false, | Configuration field | Sets supported to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 278 | "available": false, | Configuration field | Sets available to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 279 | "state": "NOT_REPORTED", | Configuration field | Sets state to "NOT_REPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 280 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 281 | "timestamp": null, | Configuration field | Sets timestamp to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 282 | "source": null, | Configuration field | Sets source to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 283 | "origin": "NONE", | Configuration field | Sets origin to "NONE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 284 | "reason": "Hand / gripper state (rt/booster_hand_data) is not bridged to ROS 2: not published to the dashboard", | Configuration field | Sets reason to "Hand / gripper state (rt/booster_hand_data) is not bridged to ROS 2: not published to the dashboard",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 285 | "devices": [], | Configuration field | Sets devices to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 286 | "extensions": {}, | Configuration field | Sets extensions to {},. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 287 | "side": "right", | Configuration field | Sets side to "right",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 288 | "values": null | Configuration field | Sets values to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 289 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 290 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 291 | "hands_reason": "", | Configuration field | Sets hands_reason to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 292 | "activity": { | Configuration field | Sets activity to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 293 | "key": "activity", | Configuration field | Sets key to "activity",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 294 | "label": "Manipulation activity", | Configuration field | Sets label to "Manipulation activity",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 295 | "supported": false, | Configuration field | Sets supported to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 296 | "available": false, | Configuration field | Sets available to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 297 | "state": "NOT_REPORTED", | Configuration field | Sets state to "NOT_REPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 298 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 299 | "timestamp": null, | Configuration field | Sets timestamp to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 300 | "source": null, | Configuration field | Sets source to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 301 | "origin": "NONE", | Configuration field | Sets origin to "NONE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 302 | "reason": "The Booster ROS 2 interface reports no manipulation task state", | Configuration field | Sets reason to "The Booster ROS 2 interface reports no manipulation task state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 303 | "devices": [], | Configuration field | Sets devices to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 304 | "extensions": {}, | Configuration field | Sets extensions to {},. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 305 | "side": null, | Configuration field | Sets side to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 306 | "values": null | Configuration field | Sets values to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 307 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 308 | "targets": { | Configuration field | Sets targets to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 309 | "key": "targets", | Configuration field | Sets key to "targets",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 310 | "label": "Object targets", | Configuration field | Sets label to "Object targets",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 311 | "supported": true, | Configuration field | Sets supported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 312 | "available": true, | Configuration field | Sets available to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 313 | "state": "LIVE", | Configuration field | Sets state to "LIVE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 314 | "freshness": { | Configuration field | Sets freshness to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 315 | "received": true, | Configuration field | Sets received to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 316 | "last_update": 1790000000000.0, | Configuration field | Sets last_update to 1790000000000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 317 | "age_ms": 0, | Configuration field | Sets age_ms to 0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 318 | "stale": false, | Configuration field | Sets stale to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 319 | "stale_after_ms": 1000 | Configuration field | Sets stale_after_ms to 1000. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 320 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 321 | "timestamp": 1790000000000.0, | Configuration field | Sets timestamp to 1790000000000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 322 | "source": "fixture:/perception/frame", | Configuration field | Sets source to "fixture:/perception/frame",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 323 | "origin": "MOCK", | Configuration field | Sets origin to "MOCK",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 324 | "reason": "", | Configuration field | Sets reason to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 325 | "devices": [], | Configuration field | Sets devices to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 326 | "extensions": {}, | Configuration field | Sets extensions to {},. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 327 | "side": null, | Configuration field | Sets side to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 328 | "values": { | Configuration field | Sets values to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 329 | "targets": [ | Configuration field | Sets targets to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 330 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 331 | "id": "1", | Configuration field | Sets id to "1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 332 | "label": "person", | Configuration field | Sets label to "person",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 333 | "source": "fixture:/perception/frame", | Configuration field | Sets source to "fixture:/perception/frame",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 334 | "confidence": 0.5, | Configuration field | Sets confidence to 0.5,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 335 | "pose": null, | Configuration field | Sets pose to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 336 | "bbox": { | Configuration field | Sets bbox to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 337 | "x": 10.0, | Configuration field | Sets x to 10.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 338 | "y": 20.0, | Configuration field | Sets y to 20.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 339 | "width": 32.0, | Configuration field | Sets width to 32.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 340 | "height": 64.0, | Configuration field | Sets height to 64.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 341 | "unit": "px" | Configuration field | Sets unit to "px". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 342 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 343 | "timestamp": 1790000000000.0 | Configuration field | Sets timestamp to 1790000000000.0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 344 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 345 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 346 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 347 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 348 | "perception": { | Configuration field | Sets perception to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 349 | "state": "LIVE", | Configuration field | Sets state to "LIVE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 350 | "available": true, | Configuration field | Sets available to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 351 | "source": "fixture:/perception/frame", | Configuration field | Sets source to "fixture:/perception/frame",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 352 | "reason": "" | Configuration field | Sets reason to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 353 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 354 | "actions": [ | Configuration field | Sets actions to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 355 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 356 | "id": "hand_ee_move", | Configuration field | Sets id to "hand_ee_move",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 357 | "label": "Hand End-Effector Move", | Configuration field | Sets label to "Hand End-Effector Move",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 358 | "kind": "cartesian", | Configuration field | Sets kind to "cartesian",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 359 | "effector": "arm", | Configuration field | Sets effector to "arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 360 | "side": null, | Configuration field | Sets side to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 361 | "group": "Cartesian Control", | Configuration field | Sets group to "Cartesian Control",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 362 | "description": "Cartesian single-hand motion", | Configuration field | Sets description to "Cartesian single-hand motion",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 363 | "availability": "UNAVAILABLE", | Configuration field | Sets availability to "UNAVAILABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 364 | "availability_detail": "Not supported on T2 (SDK 1.7.3)", | Configuration field | Sets availability_detail to "Not supported on T2 (SDK 1.7.3)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 365 | "modes": [], | Configuration field | Sets modes to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 366 | "mode_detail": null, | Configuration field | Sets mode_detail to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 367 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 368 | "requirement": null, | Configuration field | Sets requirement to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 369 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 370 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 371 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 372 | "t2_support": "NOT_T2_SUPPORTED", | Configuration field | Sets t2_support to "NOT_T2_SUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 373 | "sdk_call": "MoveHandEndEffector / V2", | Configuration field | Sets sdk_call to "MoveHandEndEffector / V2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 374 | "section": "Section 21" | Configuration field | Sets section to "Section 21". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 375 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 376 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 377 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 378 | "id": "dual_hand_ee_move", | Configuration field | Sets id to "dual_hand_ee_move",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 379 | "label": "Dual-Hand End-Effector Move", | Configuration field | Sets label to "Dual-Hand End-Effector Move",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 380 | "kind": "cartesian", | Configuration field | Sets kind to "cartesian",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 381 | "effector": "arm", | Configuration field | Sets effector to "arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 382 | "side": null, | Configuration field | Sets side to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 383 | "group": "Cartesian Control", | Configuration field | Sets group to "Cartesian Control",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 384 | "description": "Cartesian dual-hand motion", | Configuration field | Sets description to "Cartesian dual-hand motion",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 385 | "availability": "UNAVAILABLE", | Configuration field | Sets availability to "UNAVAILABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 386 | "availability_detail": "Not supported on T2 (SDK 1.7.3)", | Configuration field | Sets availability_detail to "Not supported on T2 (SDK 1.7.3)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 387 | "modes": [], | Configuration field | Sets modes to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 388 | "mode_detail": null, | Configuration field | Sets mode_detail to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 389 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 390 | "requirement": null, | Configuration field | Sets requirement to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 391 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 392 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 393 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 394 | "t2_support": "NOT_T2_SUPPORTED", | Configuration field | Sets t2_support to "NOT_T2_SUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 395 | "sdk_call": "MoveDualHandEndEffector", | Configuration field | Sets sdk_call to "MoveDualHandEndEffector",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 396 | "section": "Section 21" | Configuration field | Sets section to "Section 21". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 397 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 398 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 399 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 400 | "id": "hand_ee_stop", | Configuration field | Sets id to "hand_ee_stop",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 401 | "label": "Stop Hand End-Effector", | Configuration field | Sets label to "Stop Hand End-Effector",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 402 | "kind": "stop", | Configuration field | Sets kind to "stop",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 403 | "effector": "arm", | Configuration field | Sets effector to "arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 404 | "side": null, | Configuration field | Sets side to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 405 | "group": "Cartesian Control", | Configuration field | Sets group to "Cartesian Control",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 406 | "description": "Stop the K1/T1 Cartesian planner", | Configuration field | Sets description to "Stop the K1/T1 Cartesian planner",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 407 | "availability": "UNAVAILABLE", | Configuration field | Sets availability to "UNAVAILABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 408 | "availability_detail": "Not supported on T2 (SDK 1.7.3)", | Configuration field | Sets availability_detail to "Not supported on T2 (SDK 1.7.3)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 409 | "modes": [], | Configuration field | Sets modes to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 410 | "mode_detail": null, | Configuration field | Sets mode_detail to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 411 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 412 | "requirement": null, | Configuration field | Sets requirement to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 413 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 414 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 415 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 416 | "t2_support": "NOT_T2_SUPPORTED", | Configuration field | Sets t2_support to "NOT_T2_SUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 417 | "sdk_call": "StopHandEndEffector", | Configuration field | Sets sdk_call to "StopHandEndEffector",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 418 | "section": "Section 21" | Configuration field | Sets section to "Section 21". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 419 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 420 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 421 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 422 | "id": "upper_body_custom", | Configuration field | Sets id to "upper_body_custom",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 423 | "label": "Upper-Body Custom Control", | Configuration field | Sets label to "Upper-Body Custom Control",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 424 | "kind": "custom", | Configuration field | Sets kind to "custom",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 425 | "effector": "arm", | Configuration field | Sets effector to "arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 426 | "side": null, | Configuration field | Sets side to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 427 | "group": "Custom Control", | Configuration field | Sets group to "Custom Control",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 428 | "description": "Direct upper-body control", | Configuration field | Sets description to "Direct upper-body control",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 429 | "availability": "UNAVAILABLE", | Configuration field | Sets availability to "UNAVAILABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 430 | "availability_detail": "Excluded by project policy", | Configuration field | Sets availability_detail to "Excluded by project policy",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 431 | "modes": [], | Configuration field | Sets modes to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 432 | "mode_detail": null, | Configuration field | Sets mode_detail to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 433 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 434 | "requirement": null, | Configuration field | Sets requirement to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 435 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 436 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 437 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 438 | "t2_support": "EXCLUDED_BY_POLICY", | Configuration field | Sets t2_support to "EXCLUDED_BY_POLICY",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 439 | "sdk_call": "UpperBodyCustomControl", | Configuration field | Sets sdk_call to "UpperBodyCustomControl",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 440 | "section": "Section 24" | Configuration field | Sets section to "Section 24". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 441 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 442 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 443 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 444 | "id": "gripper_open_left", | Configuration field | Sets id to "gripper_open_left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 445 | "label": "Open Left", | Configuration field | Sets label to "Open Left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 446 | "kind": "open", | Configuration field | Sets kind to "open",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 447 | "effector": "gripper", | Configuration field | Sets effector to "gripper",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 448 | "side": "left", | Configuration field | Sets side to "left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 449 | "group": "Gripper", | Configuration field | Sets group to "Gripper",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 450 | "description": "Open the left gripper (position mode)", | Configuration field | Sets description to "Open the left gripper (position mode)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 451 | "availability": "DRY_RUN", | Configuration field | Sets availability to "DRY_RUN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 452 | "availability_detail": "T2-supported: dry-run validation only", | Configuration field | Sets availability_detail to "T2-supported: dry-run validation only",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 453 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 454 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 455 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 456 | "mode_detail": "Not an approved Booster action: dry run only.", | Configuration field | Sets mode_detail to "Not an approved Booster action: dry run only.",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 457 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 458 | "requirement": "Gripper end effector installed (JZ / YS gripper variant)", | Configuration field | Sets requirement to "Gripper end effector installed (JZ / YS gripper variant)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 459 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 460 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 461 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 462 | "t2_support": "SUPPORTED", | Configuration field | Sets t2_support to "SUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 463 | "sdk_call": "ControlGripper(LEFT, POSITION)", | Configuration field | Sets sdk_call to "ControlGripper(LEFT, POSITION)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 464 | "section": "Section 22" | Configuration field | Sets section to "Section 22". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 465 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 466 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 467 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 468 | "id": "gripper_close_left", | Configuration field | Sets id to "gripper_close_left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 469 | "label": "Close Left", | Configuration field | Sets label to "Close Left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 470 | "kind": "close", | Configuration field | Sets kind to "close",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 471 | "effector": "gripper", | Configuration field | Sets effector to "gripper",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 472 | "side": "left", | Configuration field | Sets side to "left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 473 | "group": "Gripper", | Configuration field | Sets group to "Gripper",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 474 | "description": "Close the left gripper (position mode)", | Configuration field | Sets description to "Close the left gripper (position mode)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 475 | "availability": "DRY_RUN", | Configuration field | Sets availability to "DRY_RUN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 476 | "availability_detail": "T2-supported: dry-run validation only", | Configuration field | Sets availability_detail to "T2-supported: dry-run validation only",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 477 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 478 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 479 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 480 | "mode_detail": "Not an approved Booster action: dry run only.", | Configuration field | Sets mode_detail to "Not an approved Booster action: dry run only.",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 481 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 482 | "requirement": "Gripper end effector installed (JZ / YS gripper variant)", | Configuration field | Sets requirement to "Gripper end effector installed (JZ / YS gripper variant)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 483 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 484 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 485 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 486 | "t2_support": "SUPPORTED", | Configuration field | Sets t2_support to "SUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 487 | "sdk_call": "ControlGripper(LEFT, POSITION)", | Configuration field | Sets sdk_call to "ControlGripper(LEFT, POSITION)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 488 | "section": "Section 22" | Configuration field | Sets section to "Section 22". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 489 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 490 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 491 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 492 | "id": "gripper_open_right", | Configuration field | Sets id to "gripper_open_right",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 493 | "label": "Open Right", | Configuration field | Sets label to "Open Right",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 494 | "kind": "open", | Configuration field | Sets kind to "open",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 495 | "effector": "gripper", | Configuration field | Sets effector to "gripper",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 496 | "side": "right", | Configuration field | Sets side to "right",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 497 | "group": "Gripper", | Configuration field | Sets group to "Gripper",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 498 | "description": "Open the right gripper (position mode)", | Configuration field | Sets description to "Open the right gripper (position mode)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 499 | "availability": "DRY_RUN", | Configuration field | Sets availability to "DRY_RUN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 500 | "availability_detail": "T2-supported: dry-run validation only", | Configuration field | Sets availability_detail to "T2-supported: dry-run validation only",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 501 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 502 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 503 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 504 | "mode_detail": "Not an approved Booster action: dry run only.", | Configuration field | Sets mode_detail to "Not an approved Booster action: dry run only.",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 505 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 506 | "requirement": "Gripper end effector installed (JZ / YS gripper variant)", | Configuration field | Sets requirement to "Gripper end effector installed (JZ / YS gripper variant)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 507 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 508 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 509 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 510 | "t2_support": "SUPPORTED", | Configuration field | Sets t2_support to "SUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 511 | "sdk_call": "ControlGripper(RIGHT, POSITION)", | Configuration field | Sets sdk_call to "ControlGripper(RIGHT, POSITION)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 512 | "section": "Section 22" | Configuration field | Sets section to "Section 22". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 513 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 514 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 515 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 516 | "id": "gripper_close_right", | Configuration field | Sets id to "gripper_close_right",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 517 | "label": "Close Right", | Configuration field | Sets label to "Close Right",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 518 | "kind": "close", | Configuration field | Sets kind to "close",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 519 | "effector": "gripper", | Configuration field | Sets effector to "gripper",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 520 | "side": "right", | Configuration field | Sets side to "right",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 521 | "group": "Gripper", | Configuration field | Sets group to "Gripper",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 522 | "description": "Close the right gripper (position mode)", | Configuration field | Sets description to "Close the right gripper (position mode)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 523 | "availability": "DRY_RUN", | Configuration field | Sets availability to "DRY_RUN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 524 | "availability_detail": "T2-supported: dry-run validation only", | Configuration field | Sets availability_detail to "T2-supported: dry-run validation only",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 525 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 526 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 527 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 528 | "mode_detail": "Not an approved Booster action: dry run only.", | Configuration field | Sets mode_detail to "Not an approved Booster action: dry run only.",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 529 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 530 | "requirement": "Gripper end effector installed (JZ / YS gripper variant)", | Configuration field | Sets requirement to "Gripper end effector installed (JZ / YS gripper variant)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 531 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 532 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 533 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 534 | "t2_support": "SUPPORTED", | Configuration field | Sets t2_support to "SUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 535 | "sdk_call": "ControlGripper(RIGHT, POSITION)", | Configuration field | Sets sdk_call to "ControlGripper(RIGHT, POSITION)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 536 | "section": "Section 22" | Configuration field | Sets section to "Section 22". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 537 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 538 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 539 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 540 | "id": "hand_open_left", | Configuration field | Sets id to "hand_open_left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 541 | "label": "Open Left Hand", | Configuration field | Sets label to "Open Left Hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 542 | "kind": "open", | Configuration field | Sets kind to "open",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 543 | "effector": "dexterous_hand", | Configuration field | Sets effector to "dexterous_hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 544 | "side": "left", | Configuration field | Sets side to "left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 545 | "group": "Dexterous Hand", | Configuration field | Sets group to "Dexterous Hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 546 | "description": "Open the left hand (all axes)", | Configuration field | Sets description to "Open the left hand (all axes)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 547 | "availability": "DRY_RUN", | Configuration field | Sets availability to "DRY_RUN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 548 | "availability_detail": "T2-supported: dry-run validation only", | Configuration field | Sets availability_detail to "T2-supported: dry-run validation only",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 549 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 550 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 551 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 552 | "mode_detail": "Not an approved Booster action: dry run only.", | Configuration field | Sets mode_detail to "Not an approved Booster action: dry run only.",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 553 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 554 | "requirement": "Dexterous hand installed and hand type verified (Section 23)", | Configuration field | Sets requirement to "Dexterous hand installed and hand type verified (Section 23)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 555 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 556 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 557 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 558 | "t2_support": "SUPPORTED", | Configuration field | Sets t2_support to "SUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 559 | "sdk_call": "ControlDexterousHand(LEFT, ...)", | Configuration field | Sets sdk_call to "ControlDexterousHand(LEFT, ...)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 560 | "section": "Section 23" | Configuration field | Sets section to "Section 23". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 561 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 562 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 563 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 564 | "id": "hand_close_left", | Configuration field | Sets id to "hand_close_left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 565 | "label": "Close Left Hand", | Configuration field | Sets label to "Close Left Hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 566 | "kind": "close", | Configuration field | Sets kind to "close",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 567 | "effector": "dexterous_hand", | Configuration field | Sets effector to "dexterous_hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 568 | "side": "left", | Configuration field | Sets side to "left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 569 | "group": "Dexterous Hand", | Configuration field | Sets group to "Dexterous Hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 570 | "description": "Close the left hand (all axes)", | Configuration field | Sets description to "Close the left hand (all axes)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 571 | "availability": "DRY_RUN", | Configuration field | Sets availability to "DRY_RUN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 572 | "availability_detail": "T2-supported: dry-run validation only", | Configuration field | Sets availability_detail to "T2-supported: dry-run validation only",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 573 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 574 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 575 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 576 | "mode_detail": "Not an approved Booster action: dry run only.", | Configuration field | Sets mode_detail to "Not an approved Booster action: dry run only.",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 577 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 578 | "requirement": "Dexterous hand installed and hand type verified (Section 23)", | Configuration field | Sets requirement to "Dexterous hand installed and hand type verified (Section 23)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 579 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 580 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 581 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 582 | "t2_support": "SUPPORTED", | Configuration field | Sets t2_support to "SUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 583 | "sdk_call": "ControlDexterousHand(LEFT, ...)", | Configuration field | Sets sdk_call to "ControlDexterousHand(LEFT, ...)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 584 | "section": "Section 23" | Configuration field | Sets section to "Section 23". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 585 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 586 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 587 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 588 | "id": "hand_open_right", | Configuration field | Sets id to "hand_open_right",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 589 | "label": "Open Right Hand", | Configuration field | Sets label to "Open Right Hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 590 | "kind": "open", | Configuration field | Sets kind to "open",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 591 | "effector": "dexterous_hand", | Configuration field | Sets effector to "dexterous_hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 592 | "side": "right", | Configuration field | Sets side to "right",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 593 | "group": "Dexterous Hand", | Configuration field | Sets group to "Dexterous Hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 594 | "description": "Open the right hand (all axes)", | Configuration field | Sets description to "Open the right hand (all axes)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 595 | "availability": "DRY_RUN", | Configuration field | Sets availability to "DRY_RUN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 596 | "availability_detail": "T2-supported: dry-run validation only", | Configuration field | Sets availability_detail to "T2-supported: dry-run validation only",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 597 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 598 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 599 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 600 | "mode_detail": "Not an approved Booster action: dry run only.", | Configuration field | Sets mode_detail to "Not an approved Booster action: dry run only.",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 601 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 602 | "requirement": "Dexterous hand installed and hand type verified (Section 23)", | Configuration field | Sets requirement to "Dexterous hand installed and hand type verified (Section 23)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 603 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 604 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 605 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 606 | "t2_support": "SUPPORTED", | Configuration field | Sets t2_support to "SUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 607 | "sdk_call": "ControlDexterousHand(RIGHT, ...)", | Configuration field | Sets sdk_call to "ControlDexterousHand(RIGHT, ...)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 608 | "section": "Section 23" | Configuration field | Sets section to "Section 23". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 609 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 610 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 611 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 612 | "id": "hand_close_right", | Configuration field | Sets id to "hand_close_right",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 613 | "label": "Close Right Hand", | Configuration field | Sets label to "Close Right Hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 614 | "kind": "close", | Configuration field | Sets kind to "close",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 615 | "effector": "dexterous_hand", | Configuration field | Sets effector to "dexterous_hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 616 | "side": "right", | Configuration field | Sets side to "right",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 617 | "group": "Dexterous Hand", | Configuration field | Sets group to "Dexterous Hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 618 | "description": "Close the right hand (all axes)", | Configuration field | Sets description to "Close the right hand (all axes)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 619 | "availability": "DRY_RUN", | Configuration field | Sets availability to "DRY_RUN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 620 | "availability_detail": "T2-supported: dry-run validation only", | Configuration field | Sets availability_detail to "T2-supported: dry-run validation only",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 621 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 622 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 623 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 624 | "mode_detail": "Not an approved Booster action: dry run only.", | Configuration field | Sets mode_detail to "Not an approved Booster action: dry run only.",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 625 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 626 | "requirement": "Dexterous hand installed and hand type verified (Section 23)", | Configuration field | Sets requirement to "Dexterous hand installed and hand type verified (Section 23)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 627 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 628 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 629 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 630 | "t2_support": "SUPPORTED", | Configuration field | Sets t2_support to "SUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 631 | "sdk_call": "ControlDexterousHand(RIGHT, ...)", | Configuration field | Sets sdk_call to "ControlDexterousHand(RIGHT, ...)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 632 | "section": "Section 23" | Configuration field | Sets section to "Section 23". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 633 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 634 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 635 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 636 | "id": "hand_grasp_left", | Configuration field | Sets id to "hand_grasp_left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 637 | "label": "Custom Grasp Left Hand", | Configuration field | Sets label to "Custom Grasp Left Hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 638 | "kind": "grasp", | Configuration field | Sets kind to "grasp",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 639 | "effector": "dexterous_hand", | Configuration field | Sets effector to "dexterous_hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 640 | "side": "left", | Configuration field | Sets side to "left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 641 | "group": "Dexterous Hand", | Configuration field | Sets group to "Dexterous Hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 642 | "description": "Close all axes of the left hand to a set closure (0 open, 1 closed)", | Configuration field | Sets description to "Close all axes of the left hand to a set closure (0 open, 1 closed)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 643 | "availability": "DRY_RUN", | Configuration field | Sets availability to "DRY_RUN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 644 | "availability_detail": "T2-supported: dry-run validation only", | Configuration field | Sets availability_detail to "T2-supported: dry-run validation only",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 645 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 646 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 647 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 648 | "mode_detail": "Not an approved Booster action: dry run only.", | Configuration field | Sets mode_detail to "Not an approved Booster action: dry run only.",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 649 | "param": "closure", | Configuration field | Sets param to "closure",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 650 | "requirement": "Dexterous hand installed and hand type verified (Section 23)", | Configuration field | Sets requirement to "Dexterous hand installed and hand type verified (Section 23)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 651 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 652 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 653 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 654 | "t2_support": "SUPPORTED", | Configuration field | Sets t2_support to "SUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 655 | "sdk_call": "ControlDexterousHand(LEFT, finger angles)", | Configuration field | Sets sdk_call to "ControlDexterousHand(LEFT, finger angles)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 656 | "section": "Section 23" | Configuration field | Sets section to "Section 23". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 657 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 658 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 659 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 660 | "id": "hand_grasp_right", | Configuration field | Sets id to "hand_grasp_right",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 661 | "label": "Custom Grasp Right Hand", | Configuration field | Sets label to "Custom Grasp Right Hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 662 | "kind": "grasp", | Configuration field | Sets kind to "grasp",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 663 | "effector": "dexterous_hand", | Configuration field | Sets effector to "dexterous_hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 664 | "side": "right", | Configuration field | Sets side to "right",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 665 | "group": "Dexterous Hand", | Configuration field | Sets group to "Dexterous Hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 666 | "description": "Close all axes of the right hand to a set closure (0 open, 1 closed)", | Configuration field | Sets description to "Close all axes of the right hand to a set closure (0 open, 1 closed)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 667 | "availability": "DRY_RUN", | Configuration field | Sets availability to "DRY_RUN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 668 | "availability_detail": "T2-supported: dry-run validation only", | Configuration field | Sets availability_detail to "T2-supported: dry-run validation only",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 669 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 670 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 671 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 672 | "mode_detail": "Not an approved Booster action: dry run only.", | Configuration field | Sets mode_detail to "Not an approved Booster action: dry run only.",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 673 | "param": "closure", | Configuration field | Sets param to "closure",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 674 | "requirement": "Dexterous hand installed and hand type verified (Section 23)", | Configuration field | Sets requirement to "Dexterous hand installed and hand type verified (Section 23)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 675 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 676 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 677 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 678 | "t2_support": "SUPPORTED", | Configuration field | Sets t2_support to "SUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 679 | "sdk_call": "ControlDexterousHand(RIGHT, finger angles)", | Configuration field | Sets sdk_call to "ControlDexterousHand(RIGHT, finger angles)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 680 | "section": "Section 23" | Configuration field | Sets section to "Section 23". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 681 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 682 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 683 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 684 | "actions_reason": "", | Configuration field | Sets actions_reason to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 685 | "commands": { | Configuration field | Sets commands to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 686 | "supported": true, | Configuration field | Sets supported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 687 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 688 | "dry_run" | Statement / continuation | Contributes "dry_run" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 689 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 690 | "detail": "Booster SDK end-effector actions through the Booster motion path: dry_run" | Configuration field | Sets detail to "Booster SDK end-effector actions through the Booster motion path: dry_run". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 691 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 692 | "last_request": null, | Configuration field | Sets last_request to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 693 | "issues": [ | Configuration field | Sets issues to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 694 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 695 | "code": "end_effector_unverified", | Configuration field | Sets code to "end_effector_unverified",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 696 | "severity": "info", | Configuration field | Sets severity to "info",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 697 | "message": "Which end effector is installed (gripper or dexterous hand) is not verified by the dashboard" | Configuration field | Sets message to "Which end effector is installed (gripper or dexterous hand) is not verified by the dashboard". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 698 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 699 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 700 | "code": "hand_state_not_reported", | Configuration field | Sets code to "hand_state_not_reported",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 701 | "severity": "info", | Configuration field | Sets severity to "info",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 702 | "message": "Hand / gripper state (rt/booster_hand_data) is not bridged to ROS 2: not published to the dashboard" | Configuration field | Sets message to "Hand / gripper state (rt/booster_hand_data) is not bridged to ROS 2: not published to the dashboard". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 703 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 704 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 705 | "code": "no_simulation", | Configuration field | Sets code to "no_simulation",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 706 | "severity": "info", | Configuration field | Sets severity to "info",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 707 | "message": "Simulation is not offered: hand and gripper actions are not approved in the Booster action port" | Configuration field | Sets message to "Simulation is not offered: hand and gripper actions are not approved in the Booster action port". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 708 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 709 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 710 | "extensions": {} | Configuration field | Sets extensions to {}. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 711 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-9f28f873849f36"></a>

#### 10.653 Booster_T2/dashboard/frontend/src/test/fixtures/manipulation_interface_simulate.json

- Package and format — · json · test/development. 452 lines.
- Role manipulation interface simulate — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```json
    1  {
    2    "robot_id": "booster_t2",
    3    "server_time": 1790000000000.0,
    4    "capability": "available",
    5    "supported": true,
    6    "available": true,
    7    "origin": "ROBOT",
    8    "reason": "Booster SDK end-effector actions through the Booster motion path: dry_run, simulate",
    9    "execution": {
   10      "dry_run": true,
   11      "software_execution": true,
   12      "simulation": true,
   13      "real_adapter": false,
   14      "physical_execution": false,
   15      "cancel": false,
   16      "detail": "fake action authority (simulation only)"
   17    },
   18    "arms": [
   19      {
   20        "key": "arm:left",
   21        "label": "Left Arm",
   22        "supported": true,
   23        "available": true,
   24        "state": "LIVE",
   25        "freshness": {
   26          "received": true,
   27          "last_update": 1789999999798.0,
   28          "age_ms": 202,
   29          "stale": false,
   30          "stale_after_ms": 1000
   31        },
   32        "timestamp": 1789999999798.0,
   33        "source": "/low_state",
   34        "origin": "ROBOT",
   35        "reason": "",
   36        "devices": [],
   37        "extensions": {},
   38        "side": "left",
   39        "values": {
   40          "side": "left",
   41          "joints": [
   42            {
   43              "name": "left_shoulder_pitch",
   44              "index": 2,
   45              "group": "Left Arm",
   46              "reported": true,
   47              "position": 0.0,
   48              "velocity": 0.0,
   49              "effort": 0.0,
   50              "temperature_c": 40.0,
   51              "extensions": {
   52                "lost": 1
   53              }
   54            },
   55            {
   56              "name": "left_shoulder_roll",
   57              "index": 3,
   58              "group": "Left Arm",
   59              "reported": true,
   60              "position": 0.0,
   61              "velocity": 0.0,
   62              "effort": 0.0,
   63              "temperature_c": 40.0,
   64              "extensions": {
   65                "lost": 1
   66              }
   67            },
   68            {
   69              "name": "left_elbow_pitch",
   70              "index": 4,
   71              "group": "Left Arm",
   72              "reported": true,
   73              "position": 0.0,
   74              "velocity": 0.0,
   75              "effort": 0.0,
   76              "temperature_c": 40.0,
   77              "extensions": {
   78                "lost": 1
   79              }
   80            },
   81            {
   82              "name": "left_elbow_yaw",
   83              "index": 5,
   84              "group": "Left Arm",
   85              "reported": true,
   86              "position": 0.0,
   87              "velocity": 0.0,
   88              "effort": 0.0,
   89              "temperature_c": 40.0,
   90              "extensions": {
   91                "lost": 1
   92              }
   93            },
   94            {
   95              "name": "left_wrist_pitch",
   96              "index": 6,
   97              "group": "Left Arm",
   98              "reported": true,
   99              "position": 0.0,
  100              "velocity": 0.0,
  101              "effort": 0.0,
  102              "temperature_c": 40.0,
  103              "extensions": {
  104                "lost": 1
  105              }
  106            },
  107            {
  108              "name": "left_wrist_yaw",
  109              "index": 7,
  110              "group": "Left Arm",
  111              "reported": true,
  112              "position": 0.0,
  113              "velocity": 0.0,
  114              "effort": 0.0,
  115              "temperature_c": 40.0,
  116              "extensions": {
  117                "lost": 1
  118              }
  119            },
  120            {
  121              "name": "left_hand_roll",
  122              "index": 8,
  123              "group": "Left Arm",
  124              "reported": true,
  125              "position": 0.0,
  126              "velocity": 0.0,
  127              "effort": 0.0,
  128              "temperature_c": 40.0,
  129              "extensions": {
  130                "lost": 1
  131              }
  132            }
  133          ],
  134          "end_effector": null
  135        }
  136      },
  137      {
  138        "key": "arm:right",
  139        "label": "Right Arm",
  140        "supported": true,
  141        "available": true,
  142        "state": "LIVE",
  143        "freshness": {
  144          "received": true,
  145          "last_update": 1789999999798.0,
  146          "age_ms": 202,
  147          "stale": false,
  148          "stale_after_ms": 1000
  149        },
  150        "timestamp": 1789999999798.0,
  151        "source": "/low_state",
  152        "origin": "ROBOT",
  153        "reason": "",
  154        "devices": [],
  155        "extensions": {},
  156        "side": "right",
  157        "values": {
  158          "side": "right",
  159          "joints": [
  160            {
  161              "name": "right_shoulder_pitch",
  162              "index": 9,
  163              "group": "Right Arm",
  164              "reported": true,
  165              "position": 0.0,
  166              "velocity": 0.0,
  167              "effort": 0.0,
  168              "temperature_c": 40.0,
  169              "extensions": {
  170                "lost": 1
  171              }
  172            },
  173            {
  174              "name": "right_shoulder_roll",
  175              "index": 10,
  176              "group": "Right Arm",
  177              "reported": true,
  178              "position": 0.0,
  179              "velocity": 0.0,
  180              "effort": 0.0,
  181              "temperature_c": 40.0,
  182              "extensions": {
  183                "lost": 1
  184              }
  185            },
  186            {
  187              "name": "right_elbow_pitch",
  188              "index": 11,
  189              "group": "Right Arm",
  190              "reported": true,
  191              "position": 0.0,
  192              "velocity": 0.0,
  193              "effort": 0.0,
  194              "temperature_c": 40.0,
  195              "extensions": {
  196                "lost": 1
  197              }
  198            },
  199            {
  200              "name": "right_elbow_yaw",
  201              "index": 12,
  202              "group": "Right Arm",
  203              "reported": true,
  204              "position": 0.0,
  205              "velocity": 0.0,
  206              "effort": 0.0,
  207              "temperature_c": 40.0,
  208              "extensions": {
  209                "lost": 1
  210              }
  211            },
  212            {
  213              "name": "right_wrist_pitch",
  214              "index": 13,
  215              "group": "Right Arm",
  216              "reported": true,
  217              "position": 0.0,
  218              "velocity": 0.0,
  219              "effort": 0.0,
  220              "temperature_c": 40.0,
  221              "extensions": {
  222                "lost": 1
  223              }
  224            },
  225            {
  226              "name": "right_wrist_yaw",
  227              "index": 14,
  228              "group": "Right Arm",
  229              "reported": true,
  230              "position": 0.0,
  231              "velocity": 0.0,
  232              "effort": 0.0,
  233              "temperature_c": 40.0,
  234              "extensions": {
  235                "lost": 1
  236              }
  237            },
  238            {
  239              "name": "right_hand_roll",
  240              "index": 15,
  241              "group": "Right Arm",
  242              "reported": true,
  243              "position": 0.0,
  244              "velocity": 0.0,
  245              "effort": 0.0,
  246              "temperature_c": 40.0,
  247              "extensions": {
  248                "lost": 1
  249              }
  250            }
  251          ],
  252          "end_effector": null
  253        }
  254      }
  255    ],
  256    "arms_reason": "",
  257    "hands": [
  258      {
  259        "key": "hand:left",
  260        "label": "Left hand / gripper",
  261        "supported": false,
  262        "available": false,
  263        "state": "NOT_REPORTED",
  264        "freshness": null,
  265        "timestamp": null,
  266        "source": null,
  267        "origin": "NONE",
  268        "reason": "Hand / gripper state (rt/booster_hand_data) is not bridged to ROS 2: not published to the dashboard",
  269        "devices": [],
  270        "extensions": {},
  271        "side": "left",
  272        "values": null
  273      },
  274      {
  275        "key": "hand:right",
  276        "label": "Right hand / gripper",
  277        "supported": false,
  278        "available": false,
  279        "state": "NOT_REPORTED",
  280        "freshness": null,
  281        "timestamp": null,
  282        "source": null,
  283        "origin": "NONE",
  284        "reason": "Hand / gripper state (rt/booster_hand_data) is not bridged to ROS 2: not published to the dashboard",
  285        "devices": [],
  286        "extensions": {},
  287        "side": "right",
  288        "values": null
  289      }
  290    ],
  291    "hands_reason": "",
  292    "activity": {
  293      "key": "activity",
  294      "label": "Manipulation activity",
  295      "supported": false,
  296      "available": false,
  297      "state": "NOT_REPORTED",
  298      "freshness": null,
  299      "timestamp": null,
  300      "source": null,
  301      "origin": "NONE",
  302      "reason": "The Booster ROS 2 interface reports no manipulation task state",
  303      "devices": [],
  304      "extensions": {},
  305      "side": null,
  306      "values": null
  307    },
  308    "targets": {
  309      "key": "targets",
  310      "label": "Object targets",
  311      "supported": false,
  312      "available": false,
  313      "state": "NOT_REPORTED",
  314      "freshness": null,
  315      "timestamp": null,
  316      "source": null,
  317      "origin": "NONE",
  318      "reason": "No object source: No perception pipeline publishes results: the Booster SDK VisionClient (object / face detection) supports K1 and T1 only, not T2; a project pipeline is not built yet",
  319      "devices": [],
  320      "extensions": {},
  321      "side": null,
  322      "values": null
  323    },
  324    "perception": {
  325      "state": "NOT_REPORTED",
  326      "available": false,
  327      "source": null,
  328      "reason": "No perception pipeline publishes results: the Booster SDK VisionClient (object / face detection) supports K1 and T1 only, not T2; a project pipeline is not built yet"
  329    },
  330    "actions": [
  331      {
  332        "id": "hand_open_left",
  333        "label": "Hand Open Left",
  334        "kind": "open",
  335        "effector": "dexterous_hand",
  336        "side": "left",
  337        "group": "Dexterous Hand",
  338        "description": "fake hand action",
  339        "availability": "DRY_RUN",
  340        "availability_detail": "fake",
  341        "modes": [
  342          "dry_run",
  343          "simulate"
  344        ],
  345        "mode_detail": null,
  346        "param": null,
  347        "requirement": null,
  348        "hazard": null,
  349        "protected": false,
  350        "extensions": {}
  351      },
  352      {
  353        "id": "hand_close_left",
  354        "label": "Hand Close Left",
  355        "kind": "close",
  356        "effector": "dexterous_hand",
  357        "side": "left",
  358        "group": "Dexterous Hand",
  359        "description": "fake hand action",
  360        "availability": "DRY_RUN",
  361        "availability_detail": "fake",
  362        "modes": [
  363          "dry_run",
  364          "simulate"
  365        ],
  366        "mode_detail": null,
  367        "param": null,
  368        "requirement": null,
  369        "hazard": null,
  370        "protected": false,
  371        "extensions": {}
  372      },
  373      {
  374        "id": "hand_grasp_left",
  375        "label": "Hand Grasp Left",
  376        "kind": "grasp",
  377        "effector": "dexterous_hand",
  378        "side": "left",
  379        "group": "Dexterous Hand",
  380        "description": "fake hand action",
  381        "availability": "DRY_RUN",
  382        "availability_detail": "fake",
  383        "modes": [
  384          "dry_run",
  385          "simulate"
  386        ],
  387        "mode_detail": null,
  388        "param": "closure",
  389        "requirement": null,
  390        "hazard": null,
  391        "protected": false,
  392        "extensions": {}
  393      }
  394    ],
  395    "actions_reason": "",
  396    "commands": {
  397      "supported": true,
  398      "modes": [
  399        "dry_run",
  400        "simulate"
  401      ],
  402      "detail": "Booster SDK end-effector actions through the Booster motion path: dry_run, simulate"
  403    },
  404    "last_request": {
  405      "robot_id": "booster_t2",
  406      "command": "motion_request",
  407      "accepted": true,
  408      "execution_mode": "MOCK",
  409      "request_id": "sim-1",
  410      "message": "fake",
  411      "seq": 1,
  412      "requested_at": 1790000000000.0,
  413      "started_at": null,
  414      "updated_at": 1790000000000.0,
  415      "finished_at": null,
  416      "action_id": "hand_open_left",
  417      "label": "hand_open_left",
  418      "category": "dexterous_hand",
  419      "mode": "simulate",
  420      "state": "ACCEPTED",
  421      "checks": [],
  422      "source": "MOCK",
  423      "closure": null,
  424      "backend": "simulation",
  425      "physical": false,
  426      "events": [
  427        {
  428          "state": "ACCEPTED",
  429          "at": 1790000000000.0,
  430          "reason": "fake"
  431        }
  432      ]
  433    },
  434    "issues": [
  435      {
  436        "code": "end_effector_unverified",
  437        "severity": "info",
  438        "message": "Which end effector is installed (gripper or dexterous hand) is not verified by the dashboard"
  439      },
  440      {
  441        "code": "hand_state_not_reported",
  442        "severity": "info",
  443        "message": "Hand / gripper state (rt/booster_hand_data) is not bridged to ROS 2: not published to the dashboard"
  444      },
  445      {
  446        "code": "no_object_source",
  447        "severity": "info",
  448        "message": "No object targets: No object source: No perception pipeline publishes results: the Booster SDK VisionClient (object / face detection) supports K1 and T1 only, not T2; a project pipeline is not built yet"
  449      }
  450    ],
  451    "extensions": {}
  452  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 2 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3 | "server_time": 1790000000000.0, | Configuration field | Sets server_time to 1790000000000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 4 | "capability": "available", | Configuration field | Sets capability to "available",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 5 | "supported": true, | Configuration field | Sets supported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 6 | "available": true, | Configuration field | Sets available to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 7 | "origin": "ROBOT", | Configuration field | Sets origin to "ROBOT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 8 | "reason": "Booster SDK end-effector actions through the Booster motion path: dry_run, simulate", | Configuration field | Sets reason to "Booster SDK end-effector actions through the Booster motion path: dry_run, simulate",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 9 | "execution": { | Configuration field | Sets execution to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 10 | "dry_run": true, | Configuration field | Sets dry_run to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 11 | "software_execution": true, | Configuration field | Sets software_execution to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 12 | "simulation": true, | Configuration field | Sets simulation to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 13 | "real_adapter": false, | Configuration field | Sets real_adapter to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 14 | "physical_execution": false, | Configuration field | Sets physical_execution to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 15 | "cancel": false, | Configuration field | Sets cancel to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 16 | "detail": "fake action authority (simulation only)" | Configuration field | Sets detail to "fake action authority (simulation only)". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 17 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 18 | "arms": [ | Configuration field | Sets arms to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 19 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 | "key": "arm:left", | Configuration field | Sets key to "arm:left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 21 | "label": "Left Arm", | Configuration field | Sets label to "Left Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 22 | "supported": true, | Configuration field | Sets supported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 23 | "available": true, | Configuration field | Sets available to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 24 | "state": "LIVE", | Configuration field | Sets state to "LIVE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 25 | "freshness": { | Configuration field | Sets freshness to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 26 | "received": true, | Configuration field | Sets received to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 27 | "last_update": 1789999999798.0, | Configuration field | Sets last_update to 1789999999798.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 28 | "age_ms": 202, | Configuration field | Sets age_ms to 202,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 29 | "stale": false, | Configuration field | Sets stale to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 30 | "stale_after_ms": 1000 | Configuration field | Sets stale_after_ms to 1000. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 31 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 32 | "timestamp": 1789999999798.0, | Configuration field | Sets timestamp to 1789999999798.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 33 | "source": "/low_state", | Configuration field | Sets source to "/low_state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 34 | "origin": "ROBOT", | Configuration field | Sets origin to "ROBOT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 35 | "reason": "", | Configuration field | Sets reason to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 36 | "devices": [], | Configuration field | Sets devices to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 37 | "extensions": {}, | Configuration field | Sets extensions to {},. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 38 | "side": "left", | Configuration field | Sets side to "left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 39 | "values": { | Configuration field | Sets values to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 40 | "side": "left", | Configuration field | Sets side to "left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 41 | "joints": [ | Configuration field | Sets joints to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 42 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 43 | "name": "left_shoulder_pitch", | Configuration field | Sets name to "left_shoulder_pitch",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 44 | "index": 2, | Configuration field | Sets index to 2,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 45 | "group": "Left Arm", | Configuration field | Sets group to "Left Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 46 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 47 | "position": 0.0, | Configuration field | Sets position to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 48 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 49 | "effort": 0.0, | Configuration field | Sets effort to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 50 | "temperature_c": 40.0, | Configuration field | Sets temperature_c to 40.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 51 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 52 | "lost": 1 | Configuration field | Sets lost to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 53 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 54 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 55 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 56 | "name": "left_shoulder_roll", | Configuration field | Sets name to "left_shoulder_roll",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 57 | "index": 3, | Configuration field | Sets index to 3,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 58 | "group": "Left Arm", | Configuration field | Sets group to "Left Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 59 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 60 | "position": 0.0, | Configuration field | Sets position to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 61 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 62 | "effort": 0.0, | Configuration field | Sets effort to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 63 | "temperature_c": 40.0, | Configuration field | Sets temperature_c to 40.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 64 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 65 | "lost": 1 | Configuration field | Sets lost to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 66 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 67 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 68 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 69 | "name": "left_elbow_pitch", | Configuration field | Sets name to "left_elbow_pitch",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 70 | "index": 4, | Configuration field | Sets index to 4,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 71 | "group": "Left Arm", | Configuration field | Sets group to "Left Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 72 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 73 | "position": 0.0, | Configuration field | Sets position to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 74 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 75 | "effort": 0.0, | Configuration field | Sets effort to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 76 | "temperature_c": 40.0, | Configuration field | Sets temperature_c to 40.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 77 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 78 | "lost": 1 | Configuration field | Sets lost to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 79 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 80 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 81 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 82 | "name": "left_elbow_yaw", | Configuration field | Sets name to "left_elbow_yaw",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 83 | "index": 5, | Configuration field | Sets index to 5,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 84 | "group": "Left Arm", | Configuration field | Sets group to "Left Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 85 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 86 | "position": 0.0, | Configuration field | Sets position to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 87 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 88 | "effort": 0.0, | Configuration field | Sets effort to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 89 | "temperature_c": 40.0, | Configuration field | Sets temperature_c to 40.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 90 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 91 | "lost": 1 | Configuration field | Sets lost to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 92 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 93 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 94 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 95 | "name": "left_wrist_pitch", | Configuration field | Sets name to "left_wrist_pitch",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 96 | "index": 6, | Configuration field | Sets index to 6,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 97 | "group": "Left Arm", | Configuration field | Sets group to "Left Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 98 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 99 | "position": 0.0, | Configuration field | Sets position to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 100 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 101 | "effort": 0.0, | Configuration field | Sets effort to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 102 | "temperature_c": 40.0, | Configuration field | Sets temperature_c to 40.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 103 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 104 | "lost": 1 | Configuration field | Sets lost to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 105 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 106 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 107 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 108 | "name": "left_wrist_yaw", | Configuration field | Sets name to "left_wrist_yaw",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 109 | "index": 7, | Configuration field | Sets index to 7,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 110 | "group": "Left Arm", | Configuration field | Sets group to "Left Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 111 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 112 | "position": 0.0, | Configuration field | Sets position to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 113 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 114 | "effort": 0.0, | Configuration field | Sets effort to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 115 | "temperature_c": 40.0, | Configuration field | Sets temperature_c to 40.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 116 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 117 | "lost": 1 | Configuration field | Sets lost to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 118 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 119 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 120 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 121 | "name": "left_hand_roll", | Configuration field | Sets name to "left_hand_roll",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 122 | "index": 8, | Configuration field | Sets index to 8,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 123 | "group": "Left Arm", | Configuration field | Sets group to "Left Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 124 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 125 | "position": 0.0, | Configuration field | Sets position to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 126 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 127 | "effort": 0.0, | Configuration field | Sets effort to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 128 | "temperature_c": 40.0, | Configuration field | Sets temperature_c to 40.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 129 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 130 | "lost": 1 | Configuration field | Sets lost to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 131 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 132 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 133 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 134 | "end_effector": null | Configuration field | Sets end_effector to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 135 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 136 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 137 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 138 | "key": "arm:right", | Configuration field | Sets key to "arm:right",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 139 | "label": "Right Arm", | Configuration field | Sets label to "Right Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 140 | "supported": true, | Configuration field | Sets supported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 141 | "available": true, | Configuration field | Sets available to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 142 | "state": "LIVE", | Configuration field | Sets state to "LIVE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 143 | "freshness": { | Configuration field | Sets freshness to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 144 | "received": true, | Configuration field | Sets received to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 145 | "last_update": 1789999999798.0, | Configuration field | Sets last_update to 1789999999798.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 146 | "age_ms": 202, | Configuration field | Sets age_ms to 202,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 147 | "stale": false, | Configuration field | Sets stale to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 148 | "stale_after_ms": 1000 | Configuration field | Sets stale_after_ms to 1000. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 149 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 150 | "timestamp": 1789999999798.0, | Configuration field | Sets timestamp to 1789999999798.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 151 | "source": "/low_state", | Configuration field | Sets source to "/low_state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 152 | "origin": "ROBOT", | Configuration field | Sets origin to "ROBOT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 153 | "reason": "", | Configuration field | Sets reason to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 154 | "devices": [], | Configuration field | Sets devices to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 155 | "extensions": {}, | Configuration field | Sets extensions to {},. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 156 | "side": "right", | Configuration field | Sets side to "right",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 157 | "values": { | Configuration field | Sets values to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 158 | "side": "right", | Configuration field | Sets side to "right",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 159 | "joints": [ | Configuration field | Sets joints to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 160 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 161 | "name": "right_shoulder_pitch", | Configuration field | Sets name to "right_shoulder_pitch",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 162 | "index": 9, | Configuration field | Sets index to 9,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 163 | "group": "Right Arm", | Configuration field | Sets group to "Right Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 164 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 165 | "position": 0.0, | Configuration field | Sets position to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 166 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 167 | "effort": 0.0, | Configuration field | Sets effort to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 168 | "temperature_c": 40.0, | Configuration field | Sets temperature_c to 40.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 169 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 170 | "lost": 1 | Configuration field | Sets lost to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 171 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 172 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 173 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 174 | "name": "right_shoulder_roll", | Configuration field | Sets name to "right_shoulder_roll",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 175 | "index": 10, | Configuration field | Sets index to 10,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 176 | "group": "Right Arm", | Configuration field | Sets group to "Right Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 177 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 178 | "position": 0.0, | Configuration field | Sets position to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 179 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 180 | "effort": 0.0, | Configuration field | Sets effort to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 181 | "temperature_c": 40.0, | Configuration field | Sets temperature_c to 40.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 182 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 183 | "lost": 1 | Configuration field | Sets lost to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 184 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 185 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 186 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 187 | "name": "right_elbow_pitch", | Configuration field | Sets name to "right_elbow_pitch",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 188 | "index": 11, | Configuration field | Sets index to 11,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 189 | "group": "Right Arm", | Configuration field | Sets group to "Right Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 190 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 191 | "position": 0.0, | Configuration field | Sets position to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 192 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 193 | "effort": 0.0, | Configuration field | Sets effort to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 194 | "temperature_c": 40.0, | Configuration field | Sets temperature_c to 40.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 195 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 196 | "lost": 1 | Configuration field | Sets lost to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 197 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 198 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 199 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 200 | "name": "right_elbow_yaw", | Configuration field | Sets name to "right_elbow_yaw",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 201 | "index": 12, | Configuration field | Sets index to 12,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 202 | "group": "Right Arm", | Configuration field | Sets group to "Right Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 203 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 204 | "position": 0.0, | Configuration field | Sets position to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 205 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 206 | "effort": 0.0, | Configuration field | Sets effort to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 207 | "temperature_c": 40.0, | Configuration field | Sets temperature_c to 40.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 208 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 209 | "lost": 1 | Configuration field | Sets lost to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 210 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 211 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 212 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 213 | "name": "right_wrist_pitch", | Configuration field | Sets name to "right_wrist_pitch",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 214 | "index": 13, | Configuration field | Sets index to 13,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 215 | "group": "Right Arm", | Configuration field | Sets group to "Right Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 216 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 217 | "position": 0.0, | Configuration field | Sets position to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 218 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 219 | "effort": 0.0, | Configuration field | Sets effort to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 220 | "temperature_c": 40.0, | Configuration field | Sets temperature_c to 40.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 221 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 222 | "lost": 1 | Configuration field | Sets lost to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 223 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 224 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 225 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 226 | "name": "right_wrist_yaw", | Configuration field | Sets name to "right_wrist_yaw",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 227 | "index": 14, | Configuration field | Sets index to 14,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 228 | "group": "Right Arm", | Configuration field | Sets group to "Right Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 229 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 230 | "position": 0.0, | Configuration field | Sets position to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 231 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 232 | "effort": 0.0, | Configuration field | Sets effort to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 233 | "temperature_c": 40.0, | Configuration field | Sets temperature_c to 40.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 234 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 235 | "lost": 1 | Configuration field | Sets lost to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 236 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 237 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 238 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 239 | "name": "right_hand_roll", | Configuration field | Sets name to "right_hand_roll",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 240 | "index": 15, | Configuration field | Sets index to 15,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 241 | "group": "Right Arm", | Configuration field | Sets group to "Right Arm",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 242 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 243 | "position": 0.0, | Configuration field | Sets position to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 244 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 245 | "effort": 0.0, | Configuration field | Sets effort to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 246 | "temperature_c": 40.0, | Configuration field | Sets temperature_c to 40.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 247 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 248 | "lost": 1 | Configuration field | Sets lost to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 249 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 250 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 251 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 252 | "end_effector": null | Configuration field | Sets end_effector to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 253 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 254 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 255 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 256 | "arms_reason": "", | Configuration field | Sets arms_reason to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 257 | "hands": [ | Configuration field | Sets hands to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 258 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 259 | "key": "hand:left", | Configuration field | Sets key to "hand:left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 260 | "label": "Left hand / gripper", | Configuration field | Sets label to "Left hand / gripper",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 261 | "supported": false, | Configuration field | Sets supported to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 262 | "available": false, | Configuration field | Sets available to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 263 | "state": "NOT_REPORTED", | Configuration field | Sets state to "NOT_REPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 264 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 265 | "timestamp": null, | Configuration field | Sets timestamp to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 266 | "source": null, | Configuration field | Sets source to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 267 | "origin": "NONE", | Configuration field | Sets origin to "NONE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 268 | "reason": "Hand / gripper state (rt/booster_hand_data) is not bridged to ROS 2: not published to the dashboard", | Configuration field | Sets reason to "Hand / gripper state (rt/booster_hand_data) is not bridged to ROS 2: not published to the dashboard",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 269 | "devices": [], | Configuration field | Sets devices to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 270 | "extensions": {}, | Configuration field | Sets extensions to {},. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 271 | "side": "left", | Configuration field | Sets side to "left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 272 | "values": null | Configuration field | Sets values to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 273 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 274 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 275 | "key": "hand:right", | Configuration field | Sets key to "hand:right",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 276 | "label": "Right hand / gripper", | Configuration field | Sets label to "Right hand / gripper",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 277 | "supported": false, | Configuration field | Sets supported to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 278 | "available": false, | Configuration field | Sets available to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 279 | "state": "NOT_REPORTED", | Configuration field | Sets state to "NOT_REPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 280 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 281 | "timestamp": null, | Configuration field | Sets timestamp to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 282 | "source": null, | Configuration field | Sets source to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 283 | "origin": "NONE", | Configuration field | Sets origin to "NONE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 284 | "reason": "Hand / gripper state (rt/booster_hand_data) is not bridged to ROS 2: not published to the dashboard", | Configuration field | Sets reason to "Hand / gripper state (rt/booster_hand_data) is not bridged to ROS 2: not published to the dashboard",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 285 | "devices": [], | Configuration field | Sets devices to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 286 | "extensions": {}, | Configuration field | Sets extensions to {},. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 287 | "side": "right", | Configuration field | Sets side to "right",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 288 | "values": null | Configuration field | Sets values to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 289 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 290 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 291 | "hands_reason": "", | Configuration field | Sets hands_reason to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 292 | "activity": { | Configuration field | Sets activity to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 293 | "key": "activity", | Configuration field | Sets key to "activity",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 294 | "label": "Manipulation activity", | Configuration field | Sets label to "Manipulation activity",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 295 | "supported": false, | Configuration field | Sets supported to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 296 | "available": false, | Configuration field | Sets available to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 297 | "state": "NOT_REPORTED", | Configuration field | Sets state to "NOT_REPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 298 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 299 | "timestamp": null, | Configuration field | Sets timestamp to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 300 | "source": null, | Configuration field | Sets source to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 301 | "origin": "NONE", | Configuration field | Sets origin to "NONE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 302 | "reason": "The Booster ROS 2 interface reports no manipulation task state", | Configuration field | Sets reason to "The Booster ROS 2 interface reports no manipulation task state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 303 | "devices": [], | Configuration field | Sets devices to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 304 | "extensions": {}, | Configuration field | Sets extensions to {},. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 305 | "side": null, | Configuration field | Sets side to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 306 | "values": null | Configuration field | Sets values to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 307 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 308 | "targets": { | Configuration field | Sets targets to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 309 | "key": "targets", | Configuration field | Sets key to "targets",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 310 | "label": "Object targets", | Configuration field | Sets label to "Object targets",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 311 | "supported": false, | Configuration field | Sets supported to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 312 | "available": false, | Configuration field | Sets available to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 313 | "state": "NOT_REPORTED", | Configuration field | Sets state to "NOT_REPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 314 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 315 | "timestamp": null, | Configuration field | Sets timestamp to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 316 | "source": null, | Configuration field | Sets source to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 317 | "origin": "NONE", | Configuration field | Sets origin to "NONE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 318 | "reason": "No object source: No perception pipeline publishes results: the Booster SDK VisionClient (object / face detection) supports K1 and T1 only, not T2; a project pipeline is not built yet", | Configuration field | Sets reason to "No object source: No perception pipeline publishes results: the Booster SDK VisionClient (object / face detection) supports K1 and T1 only…. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 319 | "devices": [], | Configuration field | Sets devices to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 320 | "extensions": {}, | Configuration field | Sets extensions to {},. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 321 | "side": null, | Configuration field | Sets side to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 322 | "values": null | Configuration field | Sets values to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 323 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 324 | "perception": { | Configuration field | Sets perception to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 325 | "state": "NOT_REPORTED", | Configuration field | Sets state to "NOT_REPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 326 | "available": false, | Configuration field | Sets available to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 327 | "source": null, | Configuration field | Sets source to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 328 | "reason": "No perception pipeline publishes results: the Booster SDK VisionClient (object / face detection) supports K1 and T1 only, not T2; a project pipeline is not built yet" | Configuration field | Sets reason to "No perception pipeline publishes results: the Booster SDK VisionClient (object / face detection) supports K1 and T1 only, not T2; a projec…. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 329 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 330 | "actions": [ | Configuration field | Sets actions to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 331 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 332 | "id": "hand_open_left", | Configuration field | Sets id to "hand_open_left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 333 | "label": "Hand Open Left", | Configuration field | Sets label to "Hand Open Left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 334 | "kind": "open", | Configuration field | Sets kind to "open",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 335 | "effector": "dexterous_hand", | Configuration field | Sets effector to "dexterous_hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 336 | "side": "left", | Configuration field | Sets side to "left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 337 | "group": "Dexterous Hand", | Configuration field | Sets group to "Dexterous Hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 338 | "description": "fake hand action", | Configuration field | Sets description to "fake hand action",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 339 | "availability": "DRY_RUN", | Configuration field | Sets availability to "DRY_RUN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 340 | "availability_detail": "fake", | Configuration field | Sets availability_detail to "fake",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 341 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 342 | "dry_run", | Statement / continuation | Contributes "dry_run", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 343 | "simulate" | Statement / continuation | Contributes "simulate" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 344 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 345 | "mode_detail": null, | Configuration field | Sets mode_detail to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 346 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 347 | "requirement": null, | Configuration field | Sets requirement to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 348 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 349 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 350 | "extensions": {} | Configuration field | Sets extensions to {}. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 351 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 352 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 353 | "id": "hand_close_left", | Configuration field | Sets id to "hand_close_left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 354 | "label": "Hand Close Left", | Configuration field | Sets label to "Hand Close Left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 355 | "kind": "close", | Configuration field | Sets kind to "close",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 356 | "effector": "dexterous_hand", | Configuration field | Sets effector to "dexterous_hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 357 | "side": "left", | Configuration field | Sets side to "left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 358 | "group": "Dexterous Hand", | Configuration field | Sets group to "Dexterous Hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 359 | "description": "fake hand action", | Configuration field | Sets description to "fake hand action",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 360 | "availability": "DRY_RUN", | Configuration field | Sets availability to "DRY_RUN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 361 | "availability_detail": "fake", | Configuration field | Sets availability_detail to "fake",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 362 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 363 | "dry_run", | Statement / continuation | Contributes "dry_run", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 364 | "simulate" | Statement / continuation | Contributes "simulate" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 365 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 366 | "mode_detail": null, | Configuration field | Sets mode_detail to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 367 | "param": null, | Configuration field | Sets param to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 368 | "requirement": null, | Configuration field | Sets requirement to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 369 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 370 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 371 | "extensions": {} | Configuration field | Sets extensions to {}. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 372 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 373 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 374 | "id": "hand_grasp_left", | Configuration field | Sets id to "hand_grasp_left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 375 | "label": "Hand Grasp Left", | Configuration field | Sets label to "Hand Grasp Left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 376 | "kind": "grasp", | Configuration field | Sets kind to "grasp",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 377 | "effector": "dexterous_hand", | Configuration field | Sets effector to "dexterous_hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 378 | "side": "left", | Configuration field | Sets side to "left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 379 | "group": "Dexterous Hand", | Configuration field | Sets group to "Dexterous Hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 380 | "description": "fake hand action", | Configuration field | Sets description to "fake hand action",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 381 | "availability": "DRY_RUN", | Configuration field | Sets availability to "DRY_RUN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 382 | "availability_detail": "fake", | Configuration field | Sets availability_detail to "fake",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 383 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 384 | "dry_run", | Statement / continuation | Contributes "dry_run", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 385 | "simulate" | Statement / continuation | Contributes "simulate" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 386 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 387 | "mode_detail": null, | Configuration field | Sets mode_detail to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 388 | "param": "closure", | Configuration field | Sets param to "closure",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 389 | "requirement": null, | Configuration field | Sets requirement to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 390 | "hazard": null, | Configuration field | Sets hazard to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 391 | "protected": false, | Configuration field | Sets protected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 392 | "extensions": {} | Configuration field | Sets extensions to {}. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 393 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 394 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 395 | "actions_reason": "", | Configuration field | Sets actions_reason to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 396 | "commands": { | Configuration field | Sets commands to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 397 | "supported": true, | Configuration field | Sets supported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 398 | "modes": [ | Configuration field | Sets modes to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 399 | "dry_run", | Statement / continuation | Contributes "dry_run", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 400 | "simulate" | Statement / continuation | Contributes "simulate" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 401 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 402 | "detail": "Booster SDK end-effector actions through the Booster motion path: dry_run, simulate" | Configuration field | Sets detail to "Booster SDK end-effector actions through the Booster motion path: dry_run, simulate". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 403 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 404 | "last_request": { | Configuration field | Sets last_request to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 405 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 406 | "command": "motion_request", | Configuration field | Sets command to "motion_request",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 407 | "accepted": true, | Configuration field | Sets accepted to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 408 | "execution_mode": "MOCK", | Configuration field | Sets execution_mode to "MOCK",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 409 | "request_id": "sim-1", | Configuration field | Sets request_id to "sim-1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 410 | "message": "fake", | Configuration field | Sets message to "fake",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 411 | "seq": 1, | Configuration field | Sets seq to 1,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 412 | "requested_at": 1790000000000.0, | Configuration field | Sets requested_at to 1790000000000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 413 | "started_at": null, | Configuration field | Sets started_at to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 414 | "updated_at": 1790000000000.0, | Configuration field | Sets updated_at to 1790000000000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 415 | "finished_at": null, | Configuration field | Sets finished_at to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 416 | "action_id": "hand_open_left", | Configuration field | Sets action_id to "hand_open_left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 417 | "label": "hand_open_left", | Configuration field | Sets label to "hand_open_left",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 418 | "category": "dexterous_hand", | Configuration field | Sets category to "dexterous_hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 419 | "mode": "simulate", | Configuration field | Sets mode to "simulate",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 420 | "state": "ACCEPTED", | Configuration field | Sets state to "ACCEPTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 421 | "checks": [], | Configuration field | Sets checks to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 422 | "source": "MOCK", | Configuration field | Sets source to "MOCK",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 423 | "closure": null, | Configuration field | Sets closure to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 424 | "backend": "simulation", | Configuration field | Sets backend to "simulation",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 425 | "physical": false, | Configuration field | Sets physical to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 426 | "events": [ | Configuration field | Sets events to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 427 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 428 | "state": "ACCEPTED", | Configuration field | Sets state to "ACCEPTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 429 | "at": 1790000000000.0, | Configuration field | Sets at to 1790000000000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 430 | "reason": "fake" | Configuration field | Sets reason to "fake". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 431 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 432 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 433 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 434 | "issues": [ | Configuration field | Sets issues to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 435 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 436 | "code": "end_effector_unverified", | Configuration field | Sets code to "end_effector_unverified",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 437 | "severity": "info", | Configuration field | Sets severity to "info",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 438 | "message": "Which end effector is installed (gripper or dexterous hand) is not verified by the dashboard" | Configuration field | Sets message to "Which end effector is installed (gripper or dexterous hand) is not verified by the dashboard". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 439 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 440 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 441 | "code": "hand_state_not_reported", | Configuration field | Sets code to "hand_state_not_reported",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 442 | "severity": "info", | Configuration field | Sets severity to "info",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 443 | "message": "Hand / gripper state (rt/booster_hand_data) is not bridged to ROS 2: not published to the dashboard" | Configuration field | Sets message to "Hand / gripper state (rt/booster_hand_data) is not bridged to ROS 2: not published to the dashboard". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 444 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 445 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 446 | "code": "no_object_source", | Configuration field | Sets code to "no_object_source",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 447 | "severity": "info", | Configuration field | Sets severity to "info",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 448 | "message": "No object targets: No object source: No perception pipeline publishes results: the Booster SDK VisionClient (object / face detection) supports K1 and T1 only, not T2; a project pipeline is not built yet" | Configuration field | Sets message to "No object targets: No object source: No perception pipeline publishes results: the Booster SDK VisionClient (object / face detection) supp…. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 449 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 450 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 451 | "extensions": {} | Configuration field | Sets extensions to {}. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 452 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-6a09179b51d5a7"></a>

#### 10.654 Booster_T2/dashboard/frontend/src/test/fixtures/manipulation_unitree_pending.json

- Package and format — · json · test/development. 73 lines.
- Role manipulation unitree pending — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```json
    1  {
    2    "robot_id": "unitree_r1",
    3    "server_time": 1790000000000.0,
    4    "capability": "integration_pending",
    5    "supported": false,
    6    "available": false,
    7    "origin": "NONE",
    8    "reason": "R1 arm actions run through the Unitree R1 project's arm action service (its own gates); the dashboard has no path to it yet: integration pending",
    9    "execution": null,
   10    "arms": [],
   11    "arms_reason": "No per-arm state is integrated; the R1's joints are on the Sensors page",
   12    "hands": [],
   13    "hands_reason": "R1 arm actions run through the Unitree R1 project's arm action service (its own gates); the dashboard has no path to it yet: integration pending",
   14    "activity": {
   15      "key": "activity",
   16      "label": "Manipulation activity",
   17      "supported": false,
   18      "available": false,
   19      "state": "INTEGRATION_PENDING",
   20      "freshness": null,
   21      "timestamp": null,
   22      "source": null,
   23      "origin": "NONE",
   24      "reason": "R1 arm action state (rt/arm/action/state: holding, id, name) is documented by the Unitree R1 project; its DDS type is unresolved and no subscriber is allowed yet",
   25      "devices": [],
   26      "extensions": {},
   27      "side": null,
   28      "values": null
   29    },
   30    "targets": {
   31      "key": "targets",
   32      "label": "Object targets",
   33      "supported": false,
   34      "available": false,
   35      "state": "UNSUPPORTED",
   36      "freshness": null,
   37      "timestamp": null,
   38      "source": null,
   39      "origin": "NONE",
   40      "reason": "No object source: Unitree R1 has no perception capability in the dashboard",
   41      "devices": [],
   42      "extensions": {},
   43      "side": null,
   44      "values": null
   45    },
   46    "perception": {
   47      "state": "UNSUPPORTED",
   48      "available": false,
   49      "source": null,
   50      "reason": "Unitree R1 has no perception capability in the dashboard"
   51    },
   52    "actions": [],
   53    "actions_reason": "The R1 arm action list is reported by the robot's arm service (GetActionList); not read by the dashboard",
   54    "commands": {
   55      "supported": false,
   56      "modes": [],
   57      "detail": "R1 arm actions run through the Unitree R1 project's arm action service (its own gates); the dashboard has no path to it yet: integration pending"
   58    },
   59    "last_request": null,
   60    "issues": [
   61      {
   62        "code": "arm_action_integration_pending",
   63        "severity": "info",
   64        "message": "R1 arm actions run through the Unitree R1 project's arm action service (its own gates); the dashboard has no path to it yet: integration pending"
   65      }
   66    ],
   67    "extensions": {
   68      "unitree_r1": {
   69        "arm_action_service": "integration_pending",
   70        "hardware_tested": false
   71      }
   72    }
   73  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 2 | "robot_id": "unitree_r1", | Configuration field | Sets robot_id to "unitree_r1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3 | "server_time": 1790000000000.0, | Configuration field | Sets server_time to 1790000000000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 4 | "capability": "integration_pending", | Configuration field | Sets capability to "integration_pending",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 5 | "supported": false, | Configuration field | Sets supported to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 6 | "available": false, | Configuration field | Sets available to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 7 | "origin": "NONE", | Configuration field | Sets origin to "NONE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 8 | "reason": "R1 arm actions run through the Unitree R1 project's arm action service (its own gates); the dashboard has no path to it yet: integration pending", | Configuration field | Sets reason to "R1 arm actions run through the Unitree R1 project's arm action service (its own gates); the dashboard has no path to it yet: integration p…. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 9 | "execution": null, | Configuration field | Sets execution to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 10 | "arms": [], | Configuration field | Sets arms to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 11 | "arms_reason": "No per-arm state is integrated; the R1's joints are on the Sensors page", | Configuration field | Sets arms_reason to "No per-arm state is integrated; the R1's joints are on the Sensors page",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 12 | "hands": [], | Configuration field | Sets hands to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 13 | "hands_reason": "R1 arm actions run through the Unitree R1 project's arm action service (its own gates); the dashboard has no path to it yet: integration pending", | Configuration field | Sets hands_reason to "R1 arm actions run through the Unitree R1 project's arm action service (its own gates); the dashboard has no path to it yet: integration p…. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 14 | "activity": { | Configuration field | Sets activity to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 15 | "key": "activity", | Configuration field | Sets key to "activity",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 16 | "label": "Manipulation activity", | Configuration field | Sets label to "Manipulation activity",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 17 | "supported": false, | Configuration field | Sets supported to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 18 | "available": false, | Configuration field | Sets available to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 19 | "state": "INTEGRATION_PENDING", | Configuration field | Sets state to "INTEGRATION_PENDING",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 20 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 21 | "timestamp": null, | Configuration field | Sets timestamp to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 22 | "source": null, | Configuration field | Sets source to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 23 | "origin": "NONE", | Configuration field | Sets origin to "NONE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 24 | "reason": "R1 arm action state (rt/arm/action/state: holding, id, name) is documented by the Unitree R1 project; its DDS type is unresolved and no subscriber is allowed yet", | Configuration field | Sets reason to "R1 arm action state (rt/arm/action/state: holding, id, name) is documented by the Unitree R1 project; its DDS type is unresolved and no su…. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 25 | "devices": [], | Configuration field | Sets devices to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 26 | "extensions": {}, | Configuration field | Sets extensions to {},. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 27 | "side": null, | Configuration field | Sets side to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 28 | "values": null | Configuration field | Sets values to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 29 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 30 | "targets": { | Configuration field | Sets targets to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 31 | "key": "targets", | Configuration field | Sets key to "targets",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 32 | "label": "Object targets", | Configuration field | Sets label to "Object targets",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 33 | "supported": false, | Configuration field | Sets supported to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 34 | "available": false, | Configuration field | Sets available to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 35 | "state": "UNSUPPORTED", | Configuration field | Sets state to "UNSUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 36 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 37 | "timestamp": null, | Configuration field | Sets timestamp to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 38 | "source": null, | Configuration field | Sets source to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 39 | "origin": "NONE", | Configuration field | Sets origin to "NONE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 40 | "reason": "No object source: Unitree R1 has no perception capability in the dashboard", | Configuration field | Sets reason to "No object source: Unitree R1 has no perception capability in the dashboard",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 41 | "devices": [], | Configuration field | Sets devices to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 42 | "extensions": {}, | Configuration field | Sets extensions to {},. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 43 | "side": null, | Configuration field | Sets side to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 44 | "values": null | Configuration field | Sets values to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 45 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 46 | "perception": { | Configuration field | Sets perception to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 47 | "state": "UNSUPPORTED", | Configuration field | Sets state to "UNSUPPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 48 | "available": false, | Configuration field | Sets available to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 49 | "source": null, | Configuration field | Sets source to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 50 | "reason": "Unitree R1 has no perception capability in the dashboard" | Configuration field | Sets reason to "Unitree R1 has no perception capability in the dashboard". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 51 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 52 | "actions": [], | Configuration field | Sets actions to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 53 | "actions_reason": "The R1 arm action list is reported by the robot's arm service (GetActionList); not read by the dashboard", | Configuration field | Sets actions_reason to "The R1 arm action list is reported by the robot's arm service (GetActionList); not read by the dashboard",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 54 | "commands": { | Configuration field | Sets commands to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 55 | "supported": false, | Configuration field | Sets supported to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 56 | "modes": [], | Configuration field | Sets modes to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 57 | "detail": "R1 arm actions run through the Unitree R1 project's arm action service (its own gates); the dashboard has no path to it yet: integration pending" | Configuration field | Sets detail to "R1 arm actions run through the Unitree R1 project's arm action service (its own gates); the dashboard has no path to it yet: integration p…. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 58 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 59 | "last_request": null, | Configuration field | Sets last_request to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 60 | "issues": [ | Configuration field | Sets issues to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 61 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 62 | "code": "arm_action_integration_pending", | Configuration field | Sets code to "arm_action_integration_pending",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 63 | "severity": "info", | Configuration field | Sets severity to "info",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 64 | "message": "R1 arm actions run through the Unitree R1 project's arm action service (its own gates); the dashboard has no path to it yet: integration pending" | Configuration field | Sets message to "R1 arm actions run through the Unitree R1 project's arm action service (its own gates); the dashboard has no path to it yet: integration p…. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 65 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 66 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 67 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 68 | "unitree_r1": { | Configuration field | Sets unitree_r1 to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 69 | "arm_action_service": "integration_pending", | Configuration field | Sets arm_action_service to "integration_pending",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 70 | "hardware_tested": false | Configuration field | Sets hardware_tested to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 71 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 72 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 73 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-a0d3f6c7d5a21f"></a>

#### 10.655 Booster_T2/dashboard/frontend/src/test/fixtures/mapping_booster_live.json

- Package and format — · json · test/development. 402 lines.
- Role mapping booster live — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```json
    1  {
    2   "robot_id": "booster_t2",
    3   "server_time": 1791424384870.0603,
    4   "available": true,
    5   "active": true,
    6   "state": "MAPPING",
    7   "detail": "Mapping: walk the robot slowly; revisit places to close loops",
    8   "mode": "new",
    9   "elapsed_s": 108.3,
   10   "pid": 211617,
   11   "cpu_percent": 93.6,
   12   "inputs": [
   13    {
   14     "key": "color",
   15     "label": "Head colour",
   16     "state": "OK",
   17     "source": "/camera/head/color/image_raw",
   18     "value": "480\u00d7272 \u00b7 8 FPS",
   19     "detail": ""
   20    },
   21    {
   22     "key": "depth",
   23     "label": "Head depth",
   24     "state": "OK",
   25     "source": "/camera/head/aligned_depth_to_color/image_raw",
   26     "value": "480\u00d7272 \u00b7 8 FPS",
   27     "detail": ""
   28    },
   29    {
   30     "key": "camera_info",
   31     "label": "Camera info",
   32     "state": "OK",
   33     "source": "/camera/head/color/camera_info",
   34     "value": "480\u00d7272 \u00b7 8 Hz",
   35     "detail": "Frame head_camera_color_optical_frame"
   36    },
   37    {
   38     "key": "imu",
   39     "label": "IMU",
   40     "state": "OK",
   41     "source": "/low_state",
   42     "value": "45 Hz",
   43     "detail": "/low_state's IMU, converted (100 Hz in), frame trunk"
   44    },
   45    {
   46     "key": "tf",
   47     "label": "Camera TF",
   48     "state": "OK",
   49     "source": "head_camera_color_optical_frame",
   50     "value": null,
   51     "detail": "Published: head joints from /low_state, the URDF head camera mount, head_camera_color_optical_frame as the URDF camera frame"
   52    },
   53    {
   54     "key": "clock",
   55     "label": "Robot clock",
   56     "state": "WARNING",
   57     "source": null,
   58     "value": "-1.18 s",
   59     "detail": "The robot's clock differs from this computer's: /low_state is stamped by estimate (sync the clocks with chrony for best results)"
   60    }
   61   ],
   62   "odometry": {
   63    "tracking": "OK",
   64    "inliers": 527,
   65    "features": 827,
   66    "time_ms": 49.7,
   67    "rate_hz": 8.5,
   68    "lost_events": 0
   69   },
   70   "slam": {
   71    "nodes": 69,
   72    "working_memory": 60,
   73    "loop_closures": 37,
   74    "last_loop_id": 40,
   75    "time_ms": 139.3,
   76    "rate_hz": 1.0,
   77    "path_length_m": 22.21
   78   },
   79   "body": {
   80    "height_m": 0.982,
   81    "roll": 0.018,
   82    "pitch": 0.034,
   83    "head_yaw": 0.21,
   84    "head_pitch": -0.25
   85   },
   86   "pose": {
   87    "frame": "map",
   88    "x": -2.669,
   89    "y": 0.316,
   90    "z": -0.097,
   91    "yaw": -2.813
   92   },
   93   "path": [
   94    [
   95     0.14,
   96     -0.828
   97    ],
   98    [
   99     0.253,
  100     -0.56
  101    ],
  102    [
  103     0.222,
  104     -0.33
  105    ],
  106    [
  107     0.091,
  108     -0.115
  109    ],
  110    [
  111     -0.168,
  112     0.092
  113    ],
  114    [
  115     -0.449,
  116     0.251
  117    ],
  118    [
  119     -0.764,
  120     0.363
  121    ],
  122    [
  123     -1.164,
  124     0.443
  125    ],
  126    [
  127     -1.524,
  128     0.471
  129    ],
  130    [
  131     -2.029,
  132     0.452
  133    ],
  134    [
  135     -2.406,
  136     0.394
  137    ],
  138    [
  139     -2.778,
  140     0.286
  141    ],
  142    [
  143     -3.095,
  144     0.134
  145    ],
  146    [
  147     -3.348,
  148     -0.041
  149    ],
  150    [
  151     -3.501,
  152     -0.231
  153    ],
  154    [
  155     -3.554,
  156     -0.453
  157    ],
  158    [
  159     -3.566,
  160     -0.701
  161    ],
  162    [
  163     -3.462,
  164     -0.911
  165    ],
  166    [
  167     -3.266,
  168     -1.107
  169    ],
  170    [
  171     -3.032,
  172     -1.252
  173    ],
  174    [
  175     -2.656,
  176     -1.409
  177    ],
  178    [
  179     -2.279,
  180     -1.499
  181    ],
  182    [
  183     -1.909,
  184     -1.543
  185    ],
  186    [
  187     -1.484,
  188     -1.545
  189    ],
  190    [
  191     -1.124,
  192     -1.499
  193    ],
  194    [
  195     -0.736,
  196     -1.412
  197    ],
  198    [
  199     -0.381,
  200     -1.283
  201    ],
  202    [
  203     -0.058,
  204     -1.073
  205    ],
  206    [
  207     0.132,
  208     -0.867
  209    ],
  210    [
  211     0.229,
  212     -0.653
  213    ],
  214    [
  215     0.242,
  216     -0.436
  217    ],
  218    [
  219     0.17,
  220     -0.216
  221    ],
  222    [
  223     0.003,
  224     -0.022
  225    ],
  226    [
  227     -0.258,
  228     0.158
  229    ],
  230    [
  231     -0.579,
  232     0.304
  233    ],
  234    [
  235     -0.938,
  236     0.404
  237    ],
  238    [
  239     -1.355,
  240     0.458
  241    ],
  242    [
  243     -1.778,
  244     0.462
  245    ],
  246    [
  247     -2.175,
  248     0.437
  249    ],
  250    [
  251     -2.561,
  252     0.349
  253    ],
  254    [
  255     -2.897,
  256     0.243
  257    ],
  258    [
  259     -3.179,
  260     0.101
  261    ],
  262    [
  263     -3.374,
  264     -0.08
  265    ],
  266    [
  267     -3.528,
  268     -0.287
  269    ],
  270    [
  271     -3.59,
  272     -0.505
  273    ],
  274    [
  275     -3.546,
  276     -0.762
  277    ],
  278    [
  279     -3.41,
  280     -0.963
  281    ],
  282    [
  283     -3.217,
  284     -1.139
  285    ],
  286    [
  287     -2.941,
  288     -1.288
  289    ],
  290    [
  291     -2.624,
  292     -1.406
  293    ],
  294    [
  295     -2.236,
  296     -1.494
  297    ],
  298    [
  299     -1.823,
  300     -1.54
  301    ],
  302    [
  303     -1.452,
  304     -1.524
  305    ],
  306    [
  307     -1.058,
  308     -1.473
  309    ],
  310    [
  311     -0.683,
  312     -1.384
  313    ],
  314    [
  315     -0.357,
  316     -1.242
  317    ],
  318    [
  319     -0.097,
  320     -1.081
  321    ],
  322    [
  323     0.093,
  324     -0.887
  325    ],
  326    [
  327     0.198,
  328     -0.682
  329    ],
  330    [
  331     0.219,
  332     -0.47
  333    ],
  334    [
  335     0.146,
  336     -0.257
  337    ],
  338    [
  339     0.006,
  340     -0.071
  341    ],
  342    [
  343     -0.237,
  344     0.11
  345    ],
  346    [
  347     -0.533,
  348     0.252
  349    ],
  350    [
  351     -0.87,
  352     0.354
  353    ],
  354    [
  355     -1.221,
  356     0.42
  357    ],
  358    [
  359     -1.595,
  360     0.445
  361    ],
  362    [
  363     -2.066,
  364     0.416
  365    ],
  366    [
  367     -2.457,
  368     0.343
  369    ]
  370   ],
  371   "grid": {
  372    "seq": 69,
  373    "width": 182,
  374    "height": 143,
  375    "resolution_m": 0.05000000074505806,
  376    "origin_x": -6.221843719482422,
  377    "origin_y": -4.004765510559082,
  378    "url": "/api/robots/booster_t2/navigation/mapping/grid?seq=69",
  379    "age_s": 0.8,
  380    "free_m2": 37.72,
  381    "occupied_m2": 5.03
  382   },
  383   "database": {
  384    "path": "/home/member1/.local/share/robot_dashboard/mapping/rtabmap.db",
  385    "exists": true,
  386    "size_mb": 16.5,
  387    "unsaved": true,
  388    "loaded_from": null
  389   },
  390   "maps": [],
  391   "log": [
  392    "[rgbd_odometry-3] [WARN] [1791424358.661545843] [booster_t2.mapping.rgbd_odometry]: Dropping image/scan data with stamp 1791424359.586329 (delay=-0.924786). Something is wrong because the clock difference with the previous topic received (0.001414s) is much lower than the expected one (0.084930s) estimated from the topic stamps (previous stamp=1791424359.501400). If you are processing a large bag with flaky replaying delay, consider setting parameter \"always_process_most_recent_frame:=false\" to avoid aggressively dropping data.",
  393    "[rgbd_odometry-3] [WARN] [1791424358.662623396] [booster_t2.mapping.rgbd_odometry]: Dropping image/scan data with stamp 1791424359.678012 (delay=-1.015391). Something is wrong because the clock difference with the previous topic received (0.001077s) is much lower than the expected one (0.091682s) estimated from the topic stamps (previous stamp=1791424359.586329). If you are processing a large bag with flaky replaying delay, consider setting parameter \"always_process_most_recent_frame:=false\" to avoid aggressively dropping data.",
  394    "[rgbd_odometry-3] [WARN] [1791424358.663723187] [booster_t2.mapping.rgbd_odometry]: Dropping image/scan data with stamp 1791424359.763620 (delay=-1.099899). Something is wrong because the clock difference with the previous topic received (0.001100s) is much lower than the expected one (0.085608s) estimated from the topic stamps (previous stamp=1791424359.678012). If you are processing a large bag with flaky replaying delay, consider setting parameter \"always_process_most_recent_frame:=false\" to avoid aggressively dropping data.",
  395    "[rgbd_odometry-3] [WARN] [1791424358.664608782] [booster_t2.mapping.rgbd_odometry]: Dropping image/scan data with stamp 1791424359.844944 (delay=-1.180338). Something is wrong because the clock difference with the previous topic received (0.000886s) is much lower than the expected one (0.081324s) estimated from the topic stamps (previous stamp=1791424359.763620). If you are processing a large bag with flaky replaying delay, consider setting parameter \"always_process_most_recent_frame:=false\" to avoid aggressively dropping data.",
  396    "[rgbd_odometry-3] [ WARN] (2026-10-07 18:52:38.259) MsgConversion.cpp:2026::getTransform() (getting transform \"t2_ground\" -> \"head_camera_color_optical_frame\") Lookup would require extrapolation into the future.  Requested time 1791424359.216933 but the latest data is at time 1791424359.173550, when looking up transform from frame [head_camera_color_optical_frame] to frame [t2_ground] (wait_for_transform=0.200000)",
  397    "[rgbd_odometry-3] [ WARN] (2026-10-07 18:52:38.464) MsgConversion.cpp:2026::getTransform() (getting transform \"t2_ground\" -> \"head_camera_color_optical_frame\") Lookup would require extrapolation into the future.  Requested time 1791424359.340109 but the latest data is at time 1791424359.173550, when looking up transform from frame [head_camera_color_optical_frame] to frame [t2_ground] (wait_for_transform=0.200000)"
  398   ],
  399   "can_start": false,
  400   "can_stop": true,
  401   "can_save": false
  402  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 2 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3 | "server_time": 1791424384870.0603, | Configuration field | Sets server_time to 1791424384870.0603,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 4 | "available": true, | Configuration field | Sets available to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 5 | "active": true, | Configuration field | Sets active to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 6 | "state": "MAPPING", | Configuration field | Sets state to "MAPPING",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 7 | "detail": "Mapping: walk the robot slowly; revisit places to close loops", | Configuration field | Sets detail to "Mapping: walk the robot slowly; revisit places to close loops",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 8 | "mode": "new", | Configuration field | Sets mode to "new",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 9 | "elapsed_s": 108.3, | Configuration field | Sets elapsed_s to 108.3,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 10 | "pid": 211617, | Configuration field | Sets pid to 211617,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 11 | "cpu_percent": 93.6, | Configuration field | Sets cpu_percent to 93.6,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 12 | "inputs": [ | Configuration field | Sets inputs to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 13 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 14 | "key": "color", | Configuration field | Sets key to "color",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 15 | "label": "Head colour", | Configuration field | Sets label to "Head colour",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 16 | "state": "OK", | Configuration field | Sets state to "OK",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 17 | "source": "/camera/head/color/image_raw", | Configuration field | Sets source to "/camera/head/color/image_raw",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 18 | "value": "480\\u00d7272 \\u00b7 8 FPS", | Configuration field | Sets value to "480\\u00d7272 \\u00b7 8 FPS",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 19 | "detail": "" | Configuration field | Sets detail to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 20 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 22 | "key": "depth", | Configuration field | Sets key to "depth",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 23 | "label": "Head depth", | Configuration field | Sets label to "Head depth",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 24 | "state": "OK", | Configuration field | Sets state to "OK",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 25 | "source": "/camera/head/aligned_depth_to_color/image_raw", | Configuration field | Sets source to "/camera/head/aligned_depth_to_color/image_raw",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 26 | "value": "480\\u00d7272 \\u00b7 8 FPS", | Configuration field | Sets value to "480\\u00d7272 \\u00b7 8 FPS",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 27 | "detail": "" | Configuration field | Sets detail to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 28 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 29 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 30 | "key": "camera_info", | Configuration field | Sets key to "camera_info",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 31 | "label": "Camera info", | Configuration field | Sets label to "Camera info",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 32 | "state": "OK", | Configuration field | Sets state to "OK",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 33 | "source": "/camera/head/color/camera_info", | Configuration field | Sets source to "/camera/head/color/camera_info",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 34 | "value": "480\\u00d7272 \\u00b7 8 Hz", | Configuration field | Sets value to "480\\u00d7272 \\u00b7 8 Hz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 35 | "detail": "Frame head_camera_color_optical_frame" | Configuration field | Sets detail to "Frame head_camera_color_optical_frame". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 36 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 37 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 38 | "key": "imu", | Configuration field | Sets key to "imu",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 39 | "label": "IMU", | Configuration field | Sets label to "IMU",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 40 | "state": "OK", | Configuration field | Sets state to "OK",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 41 | "source": "/low_state", | Configuration field | Sets source to "/low_state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 42 | "value": "45 Hz", | Configuration field | Sets value to "45 Hz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 43 | "detail": "/low_state's IMU, converted (100 Hz in), frame trunk" | Configuration field | Sets detail to "/low_state's IMU, converted (100 Hz in), frame trunk". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 44 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 45 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 46 | "key": "tf", | Configuration field | Sets key to "tf",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 47 | "label": "Camera TF", | Configuration field | Sets label to "Camera TF",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 48 | "state": "OK", | Configuration field | Sets state to "OK",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 49 | "source": "head_camera_color_optical_frame", | Configuration field | Sets source to "head_camera_color_optical_frame",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 50 | "value": null, | Configuration field | Sets value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 51 | "detail": "Published: head joints from /low_state, the URDF head camera mount, head_camera_color_optical_frame as the URDF camera frame" | Configuration field | Sets detail to "Published: head joints from /low_state, the URDF head camera mount, head_camera_color_optical_frame as the URDF camera frame". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 52 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 53 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 54 | "key": "clock", | Configuration field | Sets key to "clock",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 55 | "label": "Robot clock", | Configuration field | Sets label to "Robot clock",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 56 | "state": "WARNING", | Configuration field | Sets state to "WARNING",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 57 | "source": null, | Configuration field | Sets source to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 58 | "value": "-1.18 s", | Configuration field | Sets value to "-1.18 s",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 59 | "detail": "The robot's clock differs from this computer's: /low_state is stamped by estimate (sync the clocks with chrony for best results)" | Configuration field | Sets detail to "The robot's clock differs from this computer's: /low_state is stamped by estimate (sync the clocks with chrony for best results)". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 60 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 61 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 62 | "odometry": { | Configuration field | Sets odometry to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 63 | "tracking": "OK", | Configuration field | Sets tracking to "OK",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 64 | "inliers": 527, | Configuration field | Sets inliers to 527,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 65 | "features": 827, | Configuration field | Sets features to 827,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 66 | "time_ms": 49.7, | Configuration field | Sets time_ms to 49.7,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 67 | "rate_hz": 8.5, | Configuration field | Sets rate_hz to 8.5,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 68 | "lost_events": 0 | Configuration field | Sets lost_events to 0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 69 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 70 | "slam": { | Configuration field | Sets slam to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 71 | "nodes": 69, | Configuration field | Sets nodes to 69,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 72 | "working_memory": 60, | Configuration field | Sets working_memory to 60,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 73 | "loop_closures": 37, | Configuration field | Sets loop_closures to 37,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 74 | "last_loop_id": 40, | Configuration field | Sets last_loop_id to 40,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 75 | "time_ms": 139.3, | Configuration field | Sets time_ms to 139.3,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 76 | "rate_hz": 1.0, | Configuration field | Sets rate_hz to 1.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 77 | "path_length_m": 22.21 | Configuration field | Sets path_length_m to 22.21. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 78 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 79 | "body": { | Configuration field | Sets body to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 80 | "height_m": 0.982, | Configuration field | Sets height_m to 0.982,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 81 | "roll": 0.018, | Configuration field | Sets roll to 0.018,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 82 | "pitch": 0.034, | Configuration field | Sets pitch to 0.034,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 83 | "head_yaw": 0.21, | Configuration field | Sets head_yaw to 0.21,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 84 | "head_pitch": -0.25 | Configuration field | Sets head_pitch to -0.25. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 85 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 86 | "pose": { | Configuration field | Sets pose to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 87 | "frame": "map", | Configuration field | Sets frame to "map",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 88 | "x": -2.669, | Configuration field | Sets x to -2.669,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 89 | "y": 0.316, | Configuration field | Sets y to 0.316,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 90 | "z": -0.097, | Configuration field | Sets z to -0.097,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 91 | "yaw": -2.813 | Configuration field | Sets yaw to -2.813. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 92 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 93 | "path": [ | Configuration field | Sets path to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 94 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 95 | 0.14, | Statement / continuation | Contributes 0.14, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 96 | -0.828 | Statement / continuation | Contributes -0.828 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 97 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 98 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 99 | 0.253, | Statement / continuation | Contributes 0.253, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 100 | -0.56 | Statement / continuation | Contributes -0.56 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 101 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 102 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 103 | 0.222, | Statement / continuation | Contributes 0.222, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 104 | -0.33 | Statement / continuation | Contributes -0.33 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 105 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 106 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 107 | 0.091, | Statement / continuation | Contributes 0.091, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 108 | -0.115 | Statement / continuation | Contributes -0.115 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 109 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 110 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 111 | -0.168, | Statement / continuation | Contributes -0.168, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 112 | 0.092 | Statement / continuation | Contributes 0.092 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 113 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 114 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 115 | -0.449, | Statement / continuation | Contributes -0.449, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 116 | 0.251 | Statement / continuation | Contributes 0.251 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 117 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 118 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 119 | -0.764, | Statement / continuation | Contributes -0.764, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 120 | 0.363 | Statement / continuation | Contributes 0.363 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 121 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 122 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 123 | -1.164, | Statement / continuation | Contributes -1.164, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 124 | 0.443 | Statement / continuation | Contributes 0.443 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 125 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 126 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 127 | -1.524, | Statement / continuation | Contributes -1.524, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 128 | 0.471 | Statement / continuation | Contributes 0.471 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 129 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 130 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 131 | -2.029, | Statement / continuation | Contributes -2.029, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 132 | 0.452 | Statement / continuation | Contributes 0.452 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 133 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 134 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 135 | -2.406, | Statement / continuation | Contributes -2.406, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 136 | 0.394 | Statement / continuation | Contributes 0.394 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 137 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 138 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 139 | -2.778, | Statement / continuation | Contributes -2.778, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 140 | 0.286 | Statement / continuation | Contributes 0.286 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 141 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 142 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 143 | -3.095, | Statement / continuation | Contributes -3.095, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 144 | 0.134 | Statement / continuation | Contributes 0.134 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 145 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 146 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 147 | -3.348, | Statement / continuation | Contributes -3.348, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 148 | -0.041 | Statement / continuation | Contributes -0.041 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 149 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 150 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 151 | -3.501, | Statement / continuation | Contributes -3.501, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 152 | -0.231 | Statement / continuation | Contributes -0.231 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 153 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 154 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 155 | -3.554, | Statement / continuation | Contributes -3.554, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 156 | -0.453 | Statement / continuation | Contributes -0.453 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 157 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 158 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 159 | -3.566, | Statement / continuation | Contributes -3.566, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 160 | -0.701 | Statement / continuation | Contributes -0.701 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 161 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 162 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 163 | -3.462, | Statement / continuation | Contributes -3.462, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 164 | -0.911 | Statement / continuation | Contributes -0.911 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 165 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 166 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 167 | -3.266, | Statement / continuation | Contributes -3.266, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 168 | -1.107 | Statement / continuation | Contributes -1.107 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 169 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 170 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 171 | -3.032, | Statement / continuation | Contributes -3.032, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 172 | -1.252 | Statement / continuation | Contributes -1.252 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 173 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 174 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 175 | -2.656, | Statement / continuation | Contributes -2.656, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 176 | -1.409 | Statement / continuation | Contributes -1.409 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 177 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 178 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 179 | -2.279, | Statement / continuation | Contributes -2.279, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 180 | -1.499 | Statement / continuation | Contributes -1.499 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 181 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 182 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 183 | -1.909, | Statement / continuation | Contributes -1.909, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 184 | -1.543 | Statement / continuation | Contributes -1.543 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 185 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 186 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 187 | -1.484, | Statement / continuation | Contributes -1.484, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 188 | -1.545 | Statement / continuation | Contributes -1.545 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 189 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 190 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 191 | -1.124, | Statement / continuation | Contributes -1.124, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 192 | -1.499 | Statement / continuation | Contributes -1.499 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 193 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 194 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 195 | -0.736, | Statement / continuation | Contributes -0.736, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 196 | -1.412 | Statement / continuation | Contributes -1.412 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 197 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 198 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 199 | -0.381, | Statement / continuation | Contributes -0.381, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 200 | -1.283 | Statement / continuation | Contributes -1.283 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 201 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 202 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 203 | -0.058, | Statement / continuation | Contributes -0.058, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 204 | -1.073 | Statement / continuation | Contributes -1.073 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 205 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 206 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 207 | 0.132, | Statement / continuation | Contributes 0.132, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 208 | -0.867 | Statement / continuation | Contributes -0.867 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 209 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 210 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 211 | 0.229, | Statement / continuation | Contributes 0.229, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 212 | -0.653 | Statement / continuation | Contributes -0.653 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 213 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 214 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 215 | 0.242, | Statement / continuation | Contributes 0.242, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 216 | -0.436 | Statement / continuation | Contributes -0.436 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 217 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 218 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 219 | 0.17, | Statement / continuation | Contributes 0.17, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 220 | -0.216 | Statement / continuation | Contributes -0.216 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 221 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 222 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 223 | 0.003, | Statement / continuation | Contributes 0.003, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 224 | -0.022 | Statement / continuation | Contributes -0.022 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 225 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 226 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 227 | -0.258, | Statement / continuation | Contributes -0.258, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 228 | 0.158 | Statement / continuation | Contributes 0.158 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 229 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 230 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 231 | -0.579, | Statement / continuation | Contributes -0.579, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 232 | 0.304 | Statement / continuation | Contributes 0.304 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 233 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 234 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 235 | -0.938, | Statement / continuation | Contributes -0.938, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 236 | 0.404 | Statement / continuation | Contributes 0.404 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 237 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 238 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 239 | -1.355, | Statement / continuation | Contributes -1.355, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 240 | 0.458 | Statement / continuation | Contributes 0.458 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 241 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 242 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 243 | -1.778, | Statement / continuation | Contributes -1.778, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 244 | 0.462 | Statement / continuation | Contributes 0.462 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 245 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 246 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 247 | -2.175, | Statement / continuation | Contributes -2.175, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 248 | 0.437 | Statement / continuation | Contributes 0.437 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 249 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 250 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 251 | -2.561, | Statement / continuation | Contributes -2.561, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 252 | 0.349 | Statement / continuation | Contributes 0.349 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 253 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 254 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 255 | -2.897, | Statement / continuation | Contributes -2.897, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 256 | 0.243 | Statement / continuation | Contributes 0.243 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 257 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 258 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 259 | -3.179, | Statement / continuation | Contributes -3.179, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 260 | 0.101 | Statement / continuation | Contributes 0.101 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 261 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 262 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 263 | -3.374, | Statement / continuation | Contributes -3.374, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 264 | -0.08 | Statement / continuation | Contributes -0.08 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 265 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 266 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 267 | -3.528, | Statement / continuation | Contributes -3.528, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 268 | -0.287 | Statement / continuation | Contributes -0.287 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 269 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 270 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 271 | -3.59, | Statement / continuation | Contributes -3.59, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 272 | -0.505 | Statement / continuation | Contributes -0.505 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 273 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 274 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 275 | -3.546, | Statement / continuation | Contributes -3.546, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 276 | -0.762 | Statement / continuation | Contributes -0.762 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 277 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 278 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 279 | -3.41, | Statement / continuation | Contributes -3.41, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 280 | -0.963 | Statement / continuation | Contributes -0.963 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 281 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 282 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 283 | -3.217, | Statement / continuation | Contributes -3.217, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 284 | -1.139 | Statement / continuation | Contributes -1.139 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 285 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 286 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 287 | -2.941, | Statement / continuation | Contributes -2.941, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 288 | -1.288 | Statement / continuation | Contributes -1.288 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 289 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 290 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 291 | -2.624, | Statement / continuation | Contributes -2.624, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 292 | -1.406 | Statement / continuation | Contributes -1.406 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 293 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 294 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 295 | -2.236, | Statement / continuation | Contributes -2.236, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 296 | -1.494 | Statement / continuation | Contributes -1.494 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 297 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 298 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 299 | -1.823, | Statement / continuation | Contributes -1.823, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 300 | -1.54 | Statement / continuation | Contributes -1.54 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 301 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 302 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 303 | -1.452, | Statement / continuation | Contributes -1.452, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 304 | -1.524 | Statement / continuation | Contributes -1.524 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 305 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 306 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 307 | -1.058, | Statement / continuation | Contributes -1.058, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 308 | -1.473 | Statement / continuation | Contributes -1.473 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 309 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 310 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 311 | -0.683, | Statement / continuation | Contributes -0.683, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 312 | -1.384 | Statement / continuation | Contributes -1.384 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 313 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 314 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 315 | -0.357, | Statement / continuation | Contributes -0.357, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 316 | -1.242 | Statement / continuation | Contributes -1.242 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 317 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 318 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 319 | -0.097, | Statement / continuation | Contributes -0.097, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 320 | -1.081 | Statement / continuation | Contributes -1.081 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 321 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 322 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 323 | 0.093, | Statement / continuation | Contributes 0.093, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 324 | -0.887 | Statement / continuation | Contributes -0.887 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 325 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 326 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 327 | 0.198, | Statement / continuation | Contributes 0.198, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 328 | -0.682 | Statement / continuation | Contributes -0.682 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 329 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 330 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 331 | 0.219, | Statement / continuation | Contributes 0.219, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 332 | -0.47 | Statement / continuation | Contributes -0.47 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 333 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 334 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 335 | 0.146, | Statement / continuation | Contributes 0.146, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 336 | -0.257 | Statement / continuation | Contributes -0.257 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 337 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 338 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 339 | 0.006, | Statement / continuation | Contributes 0.006, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 340 | -0.071 | Statement / continuation | Contributes -0.071 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 341 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 342 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 343 | -0.237, | Statement / continuation | Contributes -0.237, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 344 | 0.11 | Statement / continuation | Contributes 0.11 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 345 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 346 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 347 | -0.533, | Statement / continuation | Contributes -0.533, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 348 | 0.252 | Statement / continuation | Contributes 0.252 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 349 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 350 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 351 | -0.87, | Statement / continuation | Contributes -0.87, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 352 | 0.354 | Statement / continuation | Contributes 0.354 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 353 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 354 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 355 | -1.221, | Statement / continuation | Contributes -1.221, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 356 | 0.42 | Statement / continuation | Contributes 0.42 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 357 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 358 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 359 | -1.595, | Statement / continuation | Contributes -1.595, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 360 | 0.445 | Statement / continuation | Contributes 0.445 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 361 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 362 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 363 | -2.066, | Statement / continuation | Contributes -2.066, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 364 | 0.416 | Statement / continuation | Contributes 0.416 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 365 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 366 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 367 | -2.457, | Statement / continuation | Contributes -2.457, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 368 | 0.343 | Statement / continuation | Contributes 0.343 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 369 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 370 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 371 | "grid": { | Configuration field | Sets grid to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 372 | "seq": 69, | Configuration field | Sets seq to 69,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 373 | "width": 182, | Configuration field | Sets width to 182,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 374 | "height": 143, | Configuration field | Sets height to 143,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 375 | "resolution_m": 0.05000000074505806, | Configuration field | Sets resolution_m to 0.05000000074505806,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 376 | "origin_x": -6.221843719482422, | Configuration field | Sets origin_x to -6.221843719482422,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 377 | "origin_y": -4.004765510559082, | Configuration field | Sets origin_y to -4.004765510559082,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 378 | "url": "/api/robots/booster_t2/navigation/mapping/grid?seq=69", | Configuration field | Sets url to "/api/robots/booster_t2/navigation/mapping/grid?seq=69",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 379 | "age_s": 0.8, | Configuration field | Sets age_s to 0.8,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 380 | "free_m2": 37.72, | Configuration field | Sets free_m2 to 37.72,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 381 | "occupied_m2": 5.03 | Configuration field | Sets occupied_m2 to 5.03. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 382 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 383 | "database": { | Configuration field | Sets database to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 384 | "path": "/home/member1/.local/share/robot_dashboard/mapping/rtabmap.db", | Configuration field | Sets path to "/home/member1/.local/share/robot_dashboard/mapping/rtabmap.db",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 385 | "exists": true, | Configuration field | Sets exists to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 386 | "size_mb": 16.5, | Configuration field | Sets size_mb to 16.5,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 387 | "unsaved": true, | Configuration field | Sets unsaved to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 388 | "loaded_from": null | Configuration field | Sets loaded_from to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 389 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 390 | "maps": [], | Configuration field | Sets maps to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 391 | "log": [ | Configuration field | Sets log to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 392 | "[rgbd_odometry-3] [WARN] [1791424358.661545843] [booster_t2.mapping.rgbd_odometry]: Dropping image/scan data with stamp 1791424359.586329 (delay=-0.924786). Something is wrong because the clock difference with the previous topic received (0.001414s) is much lower than the expected one (0.084930s) estimated from the topic stamps (previous stamp=1791424359.501400). If you are processing a large bag with flaky replaying delay, consider setting parameter \\"always_process_most_recent_frame:=false\\" to avoid aggressively dropping data.", | Statement / continuation | Contributes "[rgbd_odometry-3] [WARN] [1791424358.661545843] [booster_t2.mapping.rgbd_odometry]: Dropping image/scan data with stamp 1791424359.586329 (delay=-0.… to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 393 | "[rgbd_odometry-3] [WARN] [1791424358.662623396] [booster_t2.mapping.rgbd_odometry]: Dropping image/scan data with stamp 1791424359.678012 (delay=-1.015391). Something is wrong because the clock difference with the previous topic received (0.001077s) is much lower than the expected one (0.091682s) estimated from the topic stamps (previous stamp=1791424359.586329). If you are processing a large bag with flaky replaying delay, consider setting parameter \\"always_process_most_recent_frame:=false\\" to avoid aggressively dropping data.", | Statement / continuation | Contributes "[rgbd_odometry-3] [WARN] [1791424358.662623396] [booster_t2.mapping.rgbd_odometry]: Dropping image/scan data with stamp 1791424359.678012 (delay=-1.… to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 394 | "[rgbd_odometry-3] [WARN] [1791424358.663723187] [booster_t2.mapping.rgbd_odometry]: Dropping image/scan data with stamp 1791424359.763620 (delay=-1.099899). Something is wrong because the clock difference with the previous topic received (0.001100s) is much lower than the expected one (0.085608s) estimated from the topic stamps (previous stamp=1791424359.678012). If you are processing a large bag with flaky replaying delay, consider setting parameter \\"always_process_most_recent_frame:=false\\" to avoid aggressively dropping data.", | Statement / continuation | Contributes "[rgbd_odometry-3] [WARN] [1791424358.663723187] [booster_t2.mapping.rgbd_odometry]: Dropping image/scan data with stamp 1791424359.763620 (delay=-1.… to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 395 | "[rgbd_odometry-3] [WARN] [1791424358.664608782] [booster_t2.mapping.rgbd_odometry]: Dropping image/scan data with stamp 1791424359.844944 (delay=-1.180338). Something is wrong because the clock difference with the previous topic received (0.000886s) is much lower than the expected one (0.081324s) estimated from the topic stamps (previous stamp=1791424359.763620). If you are processing a large bag with flaky replaying delay, consider setting parameter \\"always_process_most_recent_frame:=false\\" to avoid aggressively dropping data.", | Statement / continuation | Contributes "[rgbd_odometry-3] [WARN] [1791424358.664608782] [booster_t2.mapping.rgbd_odometry]: Dropping image/scan data with stamp 1791424359.844944 (delay=-1.… to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 396 | "[rgbd_odometry-3] [ WARN] (2026-10-07 18:52:38.259) MsgConversion.cpp:2026::getTransform() (getting transform \\"t2_ground\\" -&gt; \\"head_camera_color_optical_frame\\") Lookup would require extrapolation into the future.  Requested time 1791424359.216933 but the latest data is at time 1791424359.173550, when looking up transform from frame [head_camera_color_optical_frame] to frame [t2_ground] (wait_for_transform=0.200000)", | Statement / continuation | Contributes "[rgbd_odometry-3] [ WARN] (2026-10-07 18:52:38.259) MsgConversion.cpp:2026::getTransform() (getting transform \\"t2_ground\\" -&gt; \\"head_camera_color_o… to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 397 | "[rgbd_odometry-3] [ WARN] (2026-10-07 18:52:38.464) MsgConversion.cpp:2026::getTransform() (getting transform \\"t2_ground\\" -&gt; \\"head_camera_color_optical_frame\\") Lookup would require extrapolation into the future.  Requested time 1791424359.340109 but the latest data is at time 1791424359.173550, when looking up transform from frame [head_camera_color_optical_frame] to frame [t2_ground] (wait_for_transform=0.200000)" | Statement / continuation | Contributes "[rgbd_odometry-3] [ WARN] (2026-10-07 18:52:38.464) MsgConversion.cpp:2026::getTransform() (getting transform \\"t2_ground\\" -&gt; \\"head_camera_color_o… to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 398 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 399 | "can_start": false, | Configuration field | Sets can_start to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 400 | "can_stop": true, | Configuration field | Sets can_stop to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 401 | "can_save": false | Configuration field | Sets can_save to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 402 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

