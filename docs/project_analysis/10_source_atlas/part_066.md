# Source atlas · Part 66

[Complete project analysis](../../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md) · [Section 10 index](../10_source_atlas.md) · [Previous part](part_065.md) · [Next part](part_067.md)

<a id="f-34086648a37401"></a>

#### 10.677 Booster_T2/dashboard/frontend/src/test/fixtures/sensors_unitree_live.json

- Package and format — · json · test/development. 920 lines.
- Role sensors unitree live — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```json
    1  {
    2    "robot_id": "unitree_r1",
    3    "server_time": 1791062055243.6038,
    4    "capability": "test_later",
    5    "origin": "ROBOT",
    6    "detail": "R1 state reader (rt/lowstate, rt/secondary_imu)",
    7    "joints": {
    8      "key": "joints",
    9      "label": "Joints",
   10      "supported": true,
   11      "available": true,
   12      "state": "LIVE",
   13      "freshness": {
   14        "received": true,
   15        "last_update": null,
   16        "age_ms": 200,
   17        "stale": false,
   18        "stale_after_ms": 1000
   19      },
   20      "timestamp": null,
   21      "source": "rt/lowstate",
   22      "origin": "ROBOT",
   23      "reason": "",
   24      "devices": [],
   25      "extensions": {},
   26      "values": {
   27        "joints": [
   28          {
   29            "name": "LeftHipPitch",
   30            "index": 0,
   31            "group": null,
   32            "reported": true,
   33            "position": 0.0,
   34            "velocity": 0.0,
   35            "effort": 0.25,
   36            "temperature_c": 34.0,
   37            "extensions": {
   38              "idl_index": 0,
   39              "mode": 1,
   40              "temperature_raw": [
   41                30,
   42                34
   43              ]
   44            }
   45          },
   46          {
   47            "name": "LeftHipRoll",
   48            "index": 1,
   49            "group": null,
   50            "reported": true,
   51            "position": 0.1,
   52            "velocity": 0.0,
   53            "effort": 0.25,
   54            "temperature_c": 34.0,
   55            "extensions": {
   56              "idl_index": 1,
   57              "mode": 1,
   58              "temperature_raw": [
   59                30,
   60                34
   61              ]
   62            }
   63          },
   64          {
   65            "name": "LeftHipYaw",
   66            "index": 2,
   67            "group": null,
   68            "reported": true,
   69            "position": 0.2,
   70            "velocity": 0.0,
   71            "effort": 0.25,
   72            "temperature_c": 34.0,
   73            "extensions": {
   74              "idl_index": 2,
   75              "mode": 1,
   76              "temperature_raw": [
   77                30,
   78                34
   79              ]
   80            }
   81          },
   82          {
   83            "name": "LeftKnee",
   84            "index": 3,
   85            "group": null,
   86            "reported": true,
   87            "position": 0.30000000000000004,
   88            "velocity": 0.0,
   89            "effort": 0.25,
   90            "temperature_c": 34.0,
   91            "extensions": {
   92              "idl_index": 3,
   93              "mode": 1,
   94              "temperature_raw": [
   95                30,
   96                34
   97              ]
   98            }
   99          },
  100          {
  101            "name": "LeftAnklePitch",
  102            "index": 4,
  103            "group": null,
  104            "reported": true,
  105            "position": 0.4,
  106            "velocity": 0.0,
  107            "effort": 0.25,
  108            "temperature_c": 34.0,
  109            "extensions": {
  110              "idl_index": 4,
  111              "mode": 1,
  112              "temperature_raw": [
  113                30,
  114                34
  115              ]
  116            }
  117          },
  118          {
  119            "name": "LeftAnkleRoll",
  120            "index": 5,
  121            "group": null,
  122            "reported": true,
  123            "position": 0.5,
  124            "velocity": 0.0,
  125            "effort": 0.25,
  126            "temperature_c": 34.0,
  127            "extensions": {
  128              "idl_index": 5,
  129              "mode": 1,
  130              "temperature_raw": [
  131                30,
  132                34
  133              ]
  134            }
  135          },
  136          {
  137            "name": "RightHipPitch",
  138            "index": 6,
  139            "group": null,
  140            "reported": true,
  141            "position": 0.6000000000000001,
  142            "velocity": 0.0,
  143            "effort": 0.25,
  144            "temperature_c": 34.0,
  145            "extensions": {
  146              "idl_index": 6,
  147              "mode": 1,
  148              "temperature_raw": [
  149                30,
  150                34
  151              ]
  152            }
  153          },
  154          {
  155            "name": "RightHipRoll",
  156            "index": 7,
  157            "group": null,
  158            "reported": true,
  159            "position": 0.7000000000000001,
  160            "velocity": 0.0,
  161            "effort": 0.25,
  162            "temperature_c": 34.0,
  163            "extensions": {
  164              "idl_index": 7,
  165              "mode": 1,
  166              "temperature_raw": [
  167                30,
  168                34
  169              ]
  170            }
  171          },
  172          {
  173            "name": "RightHipYaw",
  174            "index": 8,
  175            "group": null,
  176            "reported": true,
  177            "position": 0.8,
  178            "velocity": 0.0,
  179            "effort": 0.25,
  180            "temperature_c": 34.0,
  181            "extensions": {
  182              "idl_index": 8,
  183              "mode": 1,
  184              "temperature_raw": [
  185                30,
  186                34
  187              ]
  188            }
  189          },
  190          {
  191            "name": "RightKnee",
  192            "index": 9,
  193            "group": null,
  194            "reported": true,
  195            "position": 0.9,
  196            "velocity": 0.0,
  197            "effort": 0.25,
  198            "temperature_c": 34.0,
  199            "extensions": {
  200              "idl_index": 9,
  201              "mode": 1,
  202              "temperature_raw": [
  203                30,
  204                34
  205              ]
  206            }
  207          },
  208          {
  209            "name": "RightAnklePitch",
  210            "index": 10,
  211            "group": null,
  212            "reported": true,
  213            "position": 1.0,
  214            "velocity": 0.0,
  215            "effort": 0.25,
  216            "temperature_c": 34.0,
  217            "extensions": {
  218              "idl_index": 10,
  219              "mode": 1,
  220              "temperature_raw": [
  221                30,
  222                34
  223              ]
  224            }
  225          },
  226          {
  227            "name": "RightAnkleRoll",
  228            "index": 11,
  229            "group": null,
  230            "reported": true,
  231            "position": 1.1,
  232            "velocity": 0.0,
  233            "effort": 0.25,
  234            "temperature_c": 34.0,
  235            "extensions": {
  236              "idl_index": 11,
  237              "mode": 1,
  238              "temperature_raw": [
  239                30,
  240                34
  241              ]
  242            }
  243          },
  244          {
  245            "name": "WaistRoll",
  246            "index": 12,
  247            "group": null,
  248            "reported": true,
  249            "position": 1.2000000000000002,
  250            "velocity": 0.0,
  251            "effort": 0.25,
  252            "temperature_c": 34.0,
  253            "extensions": {
  254              "idl_index": 12,
  255              "mode": 1,
  256              "temperature_raw": [
  257                30,
  258                34
  259              ]
  260            }
  261          },
  262          {
  263            "name": "WaistYaw",
  264            "index": 13,
  265            "group": null,
  266            "reported": true,
  267            "position": 1.3,
  268            "velocity": 0.0,
  269            "effort": 0.25,
  270            "temperature_c": 34.0,
  271            "extensions": {
  272              "idl_index": 13,
  273              "mode": 1,
  274              "temperature_raw": [
  275                30,
  276                34
  277              ]
  278            }
  279          },
  280          {
  281            "name": "LeftShoulderPitch",
  282            "index": 14,
  283            "group": null,
  284            "reported": true,
  285            "position": 1.4000000000000001,
  286            "velocity": 0.0,
  287            "effort": 0.25,
  288            "temperature_c": 34.0,
  289            "extensions": {
  290              "idl_index": 14,
  291              "mode": 1,
  292              "temperature_raw": [
  293                30,
  294                34
  295              ]
  296            }
  297          },
  298          {
  299            "name": "LeftShoulderRoll",
  300            "index": 15,
  301            "group": null,
  302            "reported": true,
  303            "position": 1.5,
  304            "velocity": 0.0,
  305            "effort": 0.25,
  306            "temperature_c": 34.0,
  307            "extensions": {
  308              "idl_index": 15,
  309              "mode": 1,
  310              "temperature_raw": [
  311                30,
  312                34
  313              ]
  314            }
  315          },
  316          {
  317            "name": "LeftShoulderYaw",
  318            "index": 16,
  319            "group": null,
  320            "reported": true,
  321            "position": 1.6,
  322            "velocity": 0.0,
  323            "effort": 0.25,
  324            "temperature_c": 34.0,
  325            "extensions": {
  326              "idl_index": 16,
  327              "mode": 1,
  328              "temperature_raw": [
  329                30,
  330                34
  331              ]
  332            }
  333          },
  334          {
  335            "name": "LeftElbow",
  336            "index": 17,
  337            "group": null,
  338            "reported": true,
  339            "position": 1.7000000000000002,
  340            "velocity": 0.0,
  341            "effort": 0.25,
  342            "temperature_c": 34.0,
  343            "extensions": {
  344              "idl_index": 17,
  345              "mode": 1,
  346              "temperature_raw": [
  347                30,
  348                34
  349              ]
  350            }
  351          },
  352          {
  353            "name": "LeftWristRoll",
  354            "index": 18,
  355            "group": null,
  356            "reported": true,
  357            "position": 1.8,
  358            "velocity": 0.0,
  359            "effort": 0.25,
  360            "temperature_c": 34.0,
  361            "extensions": {
  362              "idl_index": 18,
  363              "mode": 1,
  364              "temperature_raw": [
  365                30,
  366                34
  367              ]
  368            }
  369          },
  370          {
  371            "name": "RightShoulderPitch",
  372            "index": 19,
  373            "group": null,
  374            "reported": true,
  375            "position": 1.9000000000000001,
  376            "velocity": 0.0,
  377            "effort": 0.25,
  378            "temperature_c": 34.0,
  379            "extensions": {
  380              "idl_index": 19,
  381              "mode": 1,
  382              "temperature_raw": [
  383                30,
  384                34
  385              ]
  386            }
  387          },
  388          {
  389            "name": "RightShoulderRoll",
  390            "index": 20,
  391            "group": null,
  392            "reported": true,
  393            "position": 2.0,
  394            "velocity": 0.0,
  395            "effort": 0.25,
  396            "temperature_c": 34.0,
  397            "extensions": {
  398              "idl_index": 20,
  399              "mode": 1,
  400              "temperature_raw": [
  401                30,
  402                34
  403              ]
  404            }
  405          },
  406          {
  407            "name": "RightShoulderYaw",
  408            "index": 21,
  409            "group": null,
  410            "reported": true,
  411            "position": 2.1,
  412            "velocity": 0.0,
  413            "effort": 0.25,
  414            "temperature_c": 34.0,
  415            "extensions": {
  416              "idl_index": 21,
  417              "mode": 1,
  418              "temperature_raw": [
  419                30,
  420                34
  421              ]
  422            }
  423          },
  424          {
  425            "name": "RightElbow",
  426            "index": 22,
  427            "group": null,
  428            "reported": true,
  429            "position": 2.2,
  430            "velocity": 0.0,
  431            "effort": 0.25,
  432            "temperature_c": 34.0,
  433            "extensions": {
  434              "idl_index": 22,
  435              "mode": 1,
  436              "temperature_raw": [
  437                30,
  438                34
  439              ]
  440            }
  441          },
  442          {
  443            "name": "RightWristRoll",
  444            "index": 23,
  445            "group": null,
  446            "reported": true,
  447            "position": 2.3000000000000003,
  448            "velocity": 0.0,
  449            "effort": 0.25,
  450            "temperature_c": 34.0,
  451            "extensions": {
  452              "idl_index": 23,
  453              "mode": 1,
  454              "temperature_raw": [
  455                30,
  456                34
  457              ]
  458            }
  459          },
  460          {
  461            "name": "HEAD_PITCH",
  462            "index": 24,
  463            "group": null,
  464            "reported": true,
  465            "position": 2.4000000000000004,
  466            "velocity": 0.0,
  467            "effort": 0.25,
  468            "temperature_c": 34.0,
  469            "extensions": {
  470              "idl_index": 24,
  471              "mode": 1,
  472              "temperature_raw": [
  473                30,
  474                34
  475              ]
  476            }
  477          },
  478          {
  479            "name": "HEAD_YAW",
  480            "index": 25,
  481            "group": null,
  482            "reported": true,
  483            "position": 2.5,
  484            "velocity": 0.0,
  485            "effort": 0.25,
  486            "temperature_c": 34.0,
  487            "extensions": {
  488              "idl_index": 25,
  489              "mode": 1,
  490              "temperature_raw": [
  491                30,
  492                34
  493              ]
  494            }
  495          }
  496        ],
  497        "layout": "R1 (config/r1_joint_mapping.json)",
  498        "expected_count": 26,
  499        "units": {
  500          "position": "rad",
  501          "velocity": "rad/s",
  502          "effort": "N\u00b7m",
  503          "temperature": "\u00b0C"
  504        }
  505      }
  506    },
  507    "imu": {
  508      "key": "imu",
  509      "label": "IMU",
  510      "supported": true,
  511      "available": true,
  512      "state": "STALE",
  513      "freshness": {
  514        "received": true,
  515        "last_update": null,
  516        "age_ms": 3000,
  517        "stale": true,
  518        "stale_after_ms": 1000
  519      },
  520      "timestamp": null,
  521      "source": "rt/secondary_imu",
  522      "origin": "ROBOT",
  523      "reason": "rt/secondary_imu: last update 3000 ms ago (stale after 1000 ms)",
  524      "devices": [],
  525      "extensions": {},
  526      "values": {
  527        "orientation": {
  528          "roll": 0.1,
  529          "pitch": -0.05,
  530          "yaw": 1.5,
  531          "unit": "rad"
  532        },
  533        "quaternion": {
  534          "w": 1.0,
  535          "x": 0.0,
  536          "y": 0.0,
  537          "z": 0.0
  538        },
  539        "angular_velocity": {
  540          "x": 0.01,
  541          "y": 0.02,
  542          "z": 0.03,
  543          "unit": "rad/s"
  544        },
  545        "linear_acceleration": {
  546          "x": 0.0,
  547          "y": 0.1,
  548          "z": 9.81,
  549          "unit": "m/s\u00b2"
  550        },
  551        "frame": "secondary IMU"
  552      }
  553    },
  554    "battery": {
  555      "key": "battery",
  556      "label": "Battery",
  557      "supported": false,
  558      "available": false,
  559      "state": "NOT_REPORTED",
  560      "freshness": null,
  561      "timestamp": null,
  562      "source": null,
  563      "origin": "NONE",
  564      "reason": "The R1 runtime reads no battery state (only rt/lowstate and rt/secondary_imu)",
  565      "devices": [],
  566      "extensions": {},
  567      "values": null
  568    },
  569    "temperatures": {
  570      "key": "temperatures",
  571      "label": "Temperatures",
  572      "supported": true,
  573      "available": true,
  574      "state": "LIVE",
  575      "freshness": {
  576        "received": true,
  577        "last_update": null,
  578        "age_ms": 200,
  579        "stale": false,
  580        "stale_after_ms": 1000
  581      },
  582      "timestamp": null,
  583      "source": "rt/lowstate",
  584      "origin": "ROBOT",
  585      "reason": "",
  586      "devices": [],
  587      "extensions": {},
  588      "values": {
  589        "readings": [
  590          {
  591            "name": "LeftHipPitch",
  592            "celsius": 34.0,
  593            "kind": "motor",
  594            "group": null
  595          },
  596          {
  597            "name": "LeftHipRoll",
  598            "celsius": 34.0,
  599            "kind": "motor",
  600            "group": null
  601          },
  602          {
  603            "name": "LeftHipYaw",
  604            "celsius": 34.0,
  605            "kind": "motor",
  606            "group": null
  607          },
  608          {
  609            "name": "LeftKnee",
  610            "celsius": 34.0,
  611            "kind": "motor",
  612            "group": null
  613          },
  614          {
  615            "name": "LeftAnklePitch",
  616            "celsius": 34.0,
  617            "kind": "motor",
  618            "group": null
  619          },
  620          {
  621            "name": "LeftAnkleRoll",
  622            "celsius": 34.0,
  623            "kind": "motor",
  624            "group": null
  625          },
  626          {
  627            "name": "RightHipPitch",
  628            "celsius": 34.0,
  629            "kind": "motor",
  630            "group": null
  631          },
  632          {
  633            "name": "RightHipRoll",
  634            "celsius": 34.0,
  635            "kind": "motor",
  636            "group": null
  637          },
  638          {
  639            "name": "RightHipYaw",
  640            "celsius": 34.0,
  641            "kind": "motor",
  642            "group": null
  643          },
  644          {
  645            "name": "RightKnee",
  646            "celsius": 34.0,
  647            "kind": "motor",
  648            "group": null
  649          },
  650          {
  651            "name": "RightAnklePitch",
  652            "celsius": 34.0,
  653            "kind": "motor",
  654            "group": null
  655          },
  656          {
  657            "name": "RightAnkleRoll",
  658            "celsius": 34.0,
  659            "kind": "motor",
  660            "group": null
  661          },
  662          {
  663            "name": "WaistRoll",
  664            "celsius": 34.0,
  665            "kind": "motor",
  666            "group": null
  667          },
  668          {
  669            "name": "WaistYaw",
  670            "celsius": 34.0,
  671            "kind": "motor",
  672            "group": null
  673          },
  674          {
  675            "name": "LeftShoulderPitch",
  676            "celsius": 34.0,
  677            "kind": "motor",
  678            "group": null
  679          },
  680          {
  681            "name": "LeftShoulderRoll",
  682            "celsius": 34.0,
  683            "kind": "motor",
  684            "group": null
  685          },
  686          {
  687            "name": "LeftShoulderYaw",
  688            "celsius": 34.0,
  689            "kind": "motor",
  690            "group": null
  691          },
  692          {
  693            "name": "LeftElbow",
  694            "celsius": 34.0,
  695            "kind": "motor",
  696            "group": null
  697          },
  698          {
  699            "name": "LeftWristRoll",
  700            "celsius": 34.0,
  701            "kind": "motor",
  702            "group": null
  703          },
  704          {
  705            "name": "RightShoulderPitch",
  706            "celsius": 34.0,
  707            "kind": "motor",
  708            "group": null
  709          },
  710          {
  711            "name": "RightShoulderRoll",
  712            "celsius": 34.0,
  713            "kind": "motor",
  714            "group": null
  715          },
  716          {
  717            "name": "RightShoulderYaw",
  718            "celsius": 34.0,
  719            "kind": "motor",
  720            "group": null
  721          },
  722          {
  723            "name": "RightElbow",
  724            "celsius": 34.0,
  725            "kind": "motor",
  726            "group": null
  727          },
  728          {
  729            "name": "RightWristRoll",
  730            "celsius": 34.0,
  731            "kind": "motor",
  732            "group": null
  733          },
  734          {
  735            "name": "HEAD_PITCH",
  736            "celsius": 34.0,
  737            "kind": "motor",
  738            "group": null
  739          },
  740          {
  741            "name": "HEAD_YAW",
  742            "celsius": 34.0,
  743            "kind": "motor",
  744            "group": null
  745          }
  746        ],
  747        "max_c": 34.0,
  748        "mean_c": 34.0,
  749        "hottest": "LeftHipPitch"
  750      }
  751    },
  752    "compute": {
  753      "key": "compute",
  754      "label": "Compute",
  755      "supported": false,
  756      "available": false,
  757      "state": "NOT_REPORTED",
  758      "freshness": null,
  759      "timestamp": null,
  760      "source": null,
  761      "origin": "NONE",
  762      "reason": "The R1 runtime reads no compute state",
  763      "devices": [],
  764      "extensions": {},
  765      "values": null
  766    },
  767    "network": {
  768      "key": "network",
  769      "label": "Network",
  770      "supported": true,
  771      "available": true,
  772      "state": "LIVE",
  773      "freshness": {
  774        "received": true,
  775        "last_update": null,
  776        "age_ms": 200,
  777        "stale": false,
  778        "stale_after_ms": 1000
  779      },
  780      "timestamp": null,
  781      "source": "R1 DDS streams",
  782      "origin": "ROBOT",
  783      "reason": "",
  784      "devices": [],
  785      "extensions": {},
  786      "values": {
  787        "transport": "DDS",
  788        "link": "CONNECTED",
  789        "detail": "rt/lowstate, rt/secondary_imu"
  790      }
  791    },
  792    "odometry": {
  793      "key": "odometry",
  794      "label": "Odometry",
  795      "supported": false,
  796      "available": false,
  797      "state": "NOT_REPORTED",
  798      "freshness": null,
  799      "timestamp": null,
  800      "source": null,
  801      "origin": "NONE",
  802      "reason": "The R1 runtime reads no odometry",
  803      "devices": [],
  804      "extensions": {},
  805      "values": null
  806    },
  807    "contact": {
  808      "key": "contact",
  809      "label": "Contact",
  810      "supported": false,
  811      "available": false,
  812      "state": "NOT_REPORTED",
  813      "freshness": null,
  814      "timestamp": null,
  815      "source": null,
  816      "origin": "NONE",
  817      "reason": "The R1 runtime reads no contact or pressure sensors",
  818      "devices": [],
  819      "extensions": {},
  820      "values": null
  821    },
  822    "cameras": {
  823      "key": "cameras",
  824      "label": "Cameras",
  825      "supported": false,
  826      "available": false,
  827      "state": "NOT_REPORTED",
  828      "freshness": null,
  829      "timestamp": null,
  830      "source": null,
  831      "origin": "NONE",
  832      "reason": "The R1 runtime has no camera source",
  833      "devices": [],
  834      "extensions": {},
  835      "values": null
  836    },
  837    "depth": {
  838      "key": "depth",
  839      "label": "Depth",
  840      "supported": false,
  841      "available": false,
  842      "state": "NOT_REPORTED",
  843      "freshness": null,
  844      "timestamp": null,
  845      "source": null,
  846      "origin": "NONE",
  847      "reason": "The R1 runtime has no depth source",
  848      "devices": [],
  849      "extensions": {},
  850      "values": null
  851    },
  852    "lidar": {
  853      "key": "lidar",
  854      "label": "LiDAR",
  855      "supported": false,
  856      "available": false,
  857      "state": "NOT_REPORTED",
  858      "freshness": null,
  859      "timestamp": null,
  860      "source": null,
  861      "origin": "NONE",
  862      "reason": "The R1 runtime has no LiDAR source",
  863      "devices": [],
  864      "extensions": {},
  865      "values": null
  866    },
  867    "audio": {
  868      "key": "audio",
  869      "label": "Microphones / audio",
  870      "supported": false,
  871      "available": false,
  872      "state": "NOT_REPORTED",
  873      "freshness": null,
  874      "timestamp": null,
  875      "source": null,
  876      "origin": "NONE",
  877      "reason": "The R1 runtime has no audio source",
  878      "devices": [],
  879      "extensions": {},
  880      "values": null
  881    },
  882    "robot_specific": [],
  883    "sources": [
  884      {
  885        "key": "lowstate",
  886        "name": "rt/lowstate",
  887        "state": "LIVE",
  888        "rate_hz": 0.0,
  889        "freshness": {
  890          "received": true,
  891          "last_update": null,
  892          "age_ms": 200,
  893          "stale": false,
  894          "stale_after_ms": 1000
  895        },
  896        "error": null
  897      },
  898      {
  899        "key": "secondary_imu",
  900        "name": "rt/secondary_imu",
  901        "state": "STALE",
  902        "rate_hz": null,
  903        "freshness": {
  904          "received": true,
  905          "last_update": null,
  906          "age_ms": 3000,
  907          "stale": true,
  908          "stale_after_ms": 1000
  909        },
  910        "error": null
  911      }
  912    ],
  913    "extensions": {
  914      "unitree_r1": {
  915        "hardware_tested": false,
  916        "state_reception": "test_later",
  917        "available_joint_count": 26
  918      }
  919    }
  920  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 2 | "robot_id": "unitree_r1", | Configuration field | Sets robot_id to "unitree_r1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3 | "server_time": 1791062055243.6038, | Configuration field | Sets server_time to 1791062055243.6038,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 4 | "capability": "test_later", | Configuration field | Sets capability to "test_later",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 5 | "origin": "ROBOT", | Configuration field | Sets origin to "ROBOT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 6 | "detail": "R1 state reader (rt/lowstate, rt/secondary_imu)", | Configuration field | Sets detail to "R1 state reader (rt/lowstate, rt/secondary_imu)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 7 | "joints": { | Configuration field | Sets joints to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 8 | "key": "joints", | Configuration field | Sets key to "joints",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 9 | "label": "Joints", | Configuration field | Sets label to "Joints",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 10 | "supported": true, | Configuration field | Sets supported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 11 | "available": true, | Configuration field | Sets available to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 12 | "state": "LIVE", | Configuration field | Sets state to "LIVE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 13 | "freshness": { | Configuration field | Sets freshness to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 14 | "received": true, | Configuration field | Sets received to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 15 | "last_update": null, | Configuration field | Sets last_update to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 16 | "age_ms": 200, | Configuration field | Sets age_ms to 200,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 17 | "stale": false, | Configuration field | Sets stale to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 18 | "stale_after_ms": 1000 | Configuration field | Sets stale_after_ms to 1000. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 19 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 | "timestamp": null, | Configuration field | Sets timestamp to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 21 | "source": "rt/lowstate", | Configuration field | Sets source to "rt/lowstate",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 22 | "origin": "ROBOT", | Configuration field | Sets origin to "ROBOT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 23 | "reason": "", | Configuration field | Sets reason to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 24 | "devices": [], | Configuration field | Sets devices to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 25 | "extensions": {}, | Configuration field | Sets extensions to {},. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 26 | "values": { | Configuration field | Sets values to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 27 | "joints": [ | Configuration field | Sets joints to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 28 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 29 | "name": "LeftHipPitch", | Configuration field | Sets name to "LeftHipPitch",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 30 | "index": 0, | Configuration field | Sets index to 0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 31 | "group": null, | Configuration field | Sets group to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 32 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 33 | "position": 0.0, | Configuration field | Sets position to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 34 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 35 | "effort": 0.25, | Configuration field | Sets effort to 0.25,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 36 | "temperature_c": 34.0, | Configuration field | Sets temperature_c to 34.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 37 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 38 | "idl_index": 0, | Configuration field | Sets idl_index to 0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 39 | "mode": 1, | Configuration field | Sets mode to 1,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 40 | "temperature_raw": [ | Configuration field | Sets temperature_raw to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 41 | 30, | Statement / continuation | Contributes 30, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | 34 | Statement / continuation | Contributes 34 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 44 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 45 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 46 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 47 | "name": "LeftHipRoll", | Configuration field | Sets name to "LeftHipRoll",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 48 | "index": 1, | Configuration field | Sets index to 1,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 49 | "group": null, | Configuration field | Sets group to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 50 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 51 | "position": 0.1, | Configuration field | Sets position to 0.1,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 52 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 53 | "effort": 0.25, | Configuration field | Sets effort to 0.25,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 54 | "temperature_c": 34.0, | Configuration field | Sets temperature_c to 34.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 55 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 56 | "idl_index": 1, | Configuration field | Sets idl_index to 1,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 57 | "mode": 1, | Configuration field | Sets mode to 1,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 58 | "temperature_raw": [ | Configuration field | Sets temperature_raw to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 59 | 30, | Statement / continuation | Contributes 30, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | 34 | Statement / continuation | Contributes 34 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 62 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 63 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 64 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 65 | "name": "LeftHipYaw", | Configuration field | Sets name to "LeftHipYaw",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 66 | "index": 2, | Configuration field | Sets index to 2,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 67 | "group": null, | Configuration field | Sets group to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 68 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 69 | "position": 0.2, | Configuration field | Sets position to 0.2,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 70 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 71 | "effort": 0.25, | Configuration field | Sets effort to 0.25,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 72 | "temperature_c": 34.0, | Configuration field | Sets temperature_c to 34.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 73 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 74 | "idl_index": 2, | Configuration field | Sets idl_index to 2,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 75 | "mode": 1, | Configuration field | Sets mode to 1,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 76 | "temperature_raw": [ | Configuration field | Sets temperature_raw to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 77 | 30, | Statement / continuation | Contributes 30, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 | 34 | Statement / continuation | Contributes 34 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 79 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 80 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 81 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 82 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 83 | "name": "LeftKnee", | Configuration field | Sets name to "LeftKnee",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 84 | "index": 3, | Configuration field | Sets index to 3,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 85 | "group": null, | Configuration field | Sets group to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 86 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 87 | "position": 0.30000000000000004, | Configuration field | Sets position to 0.30000000000000004,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 88 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 89 | "effort": 0.25, | Configuration field | Sets effort to 0.25,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 90 | "temperature_c": 34.0, | Configuration field | Sets temperature_c to 34.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 91 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 92 | "idl_index": 3, | Configuration field | Sets idl_index to 3,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 93 | "mode": 1, | Configuration field | Sets mode to 1,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 94 | "temperature_raw": [ | Configuration field | Sets temperature_raw to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 95 | 30, | Statement / continuation | Contributes 30, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 96 | 34 | Statement / continuation | Contributes 34 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 97 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 98 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 99 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 100 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 101 | "name": "LeftAnklePitch", | Configuration field | Sets name to "LeftAnklePitch",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 102 | "index": 4, | Configuration field | Sets index to 4,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 103 | "group": null, | Configuration field | Sets group to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 104 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 105 | "position": 0.4, | Configuration field | Sets position to 0.4,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 106 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 107 | "effort": 0.25, | Configuration field | Sets effort to 0.25,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 108 | "temperature_c": 34.0, | Configuration field | Sets temperature_c to 34.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 109 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 110 | "idl_index": 4, | Configuration field | Sets idl_index to 4,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 111 | "mode": 1, | Configuration field | Sets mode to 1,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 112 | "temperature_raw": [ | Configuration field | Sets temperature_raw to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 113 | 30, | Statement / continuation | Contributes 30, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 114 | 34 | Statement / continuation | Contributes 34 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 115 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 116 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 117 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 118 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 119 | "name": "LeftAnkleRoll", | Configuration field | Sets name to "LeftAnkleRoll",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 120 | "index": 5, | Configuration field | Sets index to 5,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 121 | "group": null, | Configuration field | Sets group to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 122 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 123 | "position": 0.5, | Configuration field | Sets position to 0.5,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 124 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 125 | "effort": 0.25, | Configuration field | Sets effort to 0.25,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 126 | "temperature_c": 34.0, | Configuration field | Sets temperature_c to 34.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 127 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 128 | "idl_index": 5, | Configuration field | Sets idl_index to 5,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 129 | "mode": 1, | Configuration field | Sets mode to 1,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 130 | "temperature_raw": [ | Configuration field | Sets temperature_raw to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 131 | 30, | Statement / continuation | Contributes 30, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 132 | 34 | Statement / continuation | Contributes 34 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 133 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 134 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 135 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 136 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 137 | "name": "RightHipPitch", | Configuration field | Sets name to "RightHipPitch",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 138 | "index": 6, | Configuration field | Sets index to 6,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 139 | "group": null, | Configuration field | Sets group to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 140 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 141 | "position": 0.6000000000000001, | Configuration field | Sets position to 0.6000000000000001,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 142 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 143 | "effort": 0.25, | Configuration field | Sets effort to 0.25,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 144 | "temperature_c": 34.0, | Configuration field | Sets temperature_c to 34.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 145 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 146 | "idl_index": 6, | Configuration field | Sets idl_index to 6,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 147 | "mode": 1, | Configuration field | Sets mode to 1,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 148 | "temperature_raw": [ | Configuration field | Sets temperature_raw to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 149 | 30, | Statement / continuation | Contributes 30, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 150 | 34 | Statement / continuation | Contributes 34 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 151 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 152 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 153 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 154 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 155 | "name": "RightHipRoll", | Configuration field | Sets name to "RightHipRoll",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 156 | "index": 7, | Configuration field | Sets index to 7,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 157 | "group": null, | Configuration field | Sets group to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 158 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 159 | "position": 0.7000000000000001, | Configuration field | Sets position to 0.7000000000000001,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 160 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 161 | "effort": 0.25, | Configuration field | Sets effort to 0.25,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 162 | "temperature_c": 34.0, | Configuration field | Sets temperature_c to 34.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 163 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 164 | "idl_index": 7, | Configuration field | Sets idl_index to 7,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 165 | "mode": 1, | Configuration field | Sets mode to 1,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 166 | "temperature_raw": [ | Configuration field | Sets temperature_raw to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 167 | 30, | Statement / continuation | Contributes 30, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 168 | 34 | Statement / continuation | Contributes 34 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 169 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 170 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 171 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 172 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 173 | "name": "RightHipYaw", | Configuration field | Sets name to "RightHipYaw",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 174 | "index": 8, | Configuration field | Sets index to 8,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 175 | "group": null, | Configuration field | Sets group to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 176 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 177 | "position": 0.8, | Configuration field | Sets position to 0.8,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 178 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 179 | "effort": 0.25, | Configuration field | Sets effort to 0.25,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 180 | "temperature_c": 34.0, | Configuration field | Sets temperature_c to 34.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 181 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 182 | "idl_index": 8, | Configuration field | Sets idl_index to 8,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 183 | "mode": 1, | Configuration field | Sets mode to 1,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 184 | "temperature_raw": [ | Configuration field | Sets temperature_raw to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 185 | 30, | Statement / continuation | Contributes 30, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 186 | 34 | Statement / continuation | Contributes 34 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 187 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 188 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 189 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 190 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 191 | "name": "RightKnee", | Configuration field | Sets name to "RightKnee",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 192 | "index": 9, | Configuration field | Sets index to 9,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 193 | "group": null, | Configuration field | Sets group to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 194 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 195 | "position": 0.9, | Configuration field | Sets position to 0.9,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 196 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 197 | "effort": 0.25, | Configuration field | Sets effort to 0.25,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 198 | "temperature_c": 34.0, | Configuration field | Sets temperature_c to 34.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 199 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 200 | "idl_index": 9, | Configuration field | Sets idl_index to 9,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 201 | "mode": 1, | Configuration field | Sets mode to 1,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 202 | "temperature_raw": [ | Configuration field | Sets temperature_raw to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 203 | 30, | Statement / continuation | Contributes 30, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 204 | 34 | Statement / continuation | Contributes 34 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 205 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 206 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 207 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 208 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 209 | "name": "RightAnklePitch", | Configuration field | Sets name to "RightAnklePitch",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 210 | "index": 10, | Configuration field | Sets index to 10,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 211 | "group": null, | Configuration field | Sets group to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 212 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 213 | "position": 1.0, | Configuration field | Sets position to 1.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 214 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 215 | "effort": 0.25, | Configuration field | Sets effort to 0.25,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 216 | "temperature_c": 34.0, | Configuration field | Sets temperature_c to 34.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 217 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 218 | "idl_index": 10, | Configuration field | Sets idl_index to 10,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 219 | "mode": 1, | Configuration field | Sets mode to 1,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 220 | "temperature_raw": [ | Configuration field | Sets temperature_raw to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 221 | 30, | Statement / continuation | Contributes 30, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 222 | 34 | Statement / continuation | Contributes 34 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 223 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 224 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 225 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 226 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 227 | "name": "RightAnkleRoll", | Configuration field | Sets name to "RightAnkleRoll",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 228 | "index": 11, | Configuration field | Sets index to 11,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 229 | "group": null, | Configuration field | Sets group to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 230 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 231 | "position": 1.1, | Configuration field | Sets position to 1.1,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 232 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 233 | "effort": 0.25, | Configuration field | Sets effort to 0.25,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 234 | "temperature_c": 34.0, | Configuration field | Sets temperature_c to 34.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 235 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 236 | "idl_index": 11, | Configuration field | Sets idl_index to 11,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 237 | "mode": 1, | Configuration field | Sets mode to 1,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 238 | "temperature_raw": [ | Configuration field | Sets temperature_raw to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 239 | 30, | Statement / continuation | Contributes 30, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 240 | 34 | Statement / continuation | Contributes 34 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 241 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 242 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 243 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 244 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 245 | "name": "WaistRoll", | Configuration field | Sets name to "WaistRoll",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 246 | "index": 12, | Configuration field | Sets index to 12,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 247 | "group": null, | Configuration field | Sets group to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 248 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 249 | "position": 1.2000000000000002, | Configuration field | Sets position to 1.2000000000000002,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 250 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 251 | "effort": 0.25, | Configuration field | Sets effort to 0.25,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 252 | "temperature_c": 34.0, | Configuration field | Sets temperature_c to 34.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 253 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 254 | "idl_index": 12, | Configuration field | Sets idl_index to 12,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 255 | "mode": 1, | Configuration field | Sets mode to 1,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 256 | "temperature_raw": [ | Configuration field | Sets temperature_raw to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 257 | 30, | Statement / continuation | Contributes 30, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 258 | 34 | Statement / continuation | Contributes 34 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 259 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 260 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 261 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 262 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 263 | "name": "WaistYaw", | Configuration field | Sets name to "WaistYaw",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 264 | "index": 13, | Configuration field | Sets index to 13,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 265 | "group": null, | Configuration field | Sets group to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 266 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 267 | "position": 1.3, | Configuration field | Sets position to 1.3,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 268 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 269 | "effort": 0.25, | Configuration field | Sets effort to 0.25,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 270 | "temperature_c": 34.0, | Configuration field | Sets temperature_c to 34.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 271 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 272 | "idl_index": 13, | Configuration field | Sets idl_index to 13,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 273 | "mode": 1, | Configuration field | Sets mode to 1,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 274 | "temperature_raw": [ | Configuration field | Sets temperature_raw to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 275 | 30, | Statement / continuation | Contributes 30, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 276 | 34 | Statement / continuation | Contributes 34 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 277 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 278 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 279 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 280 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 281 | "name": "LeftShoulderPitch", | Configuration field | Sets name to "LeftShoulderPitch",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 282 | "index": 14, | Configuration field | Sets index to 14,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 283 | "group": null, | Configuration field | Sets group to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 284 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 285 | "position": 1.4000000000000001, | Configuration field | Sets position to 1.4000000000000001,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 286 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 287 | "effort": 0.25, | Configuration field | Sets effort to 0.25,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 288 | "temperature_c": 34.0, | Configuration field | Sets temperature_c to 34.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 289 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 290 | "idl_index": 14, | Configuration field | Sets idl_index to 14,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 291 | "mode": 1, | Configuration field | Sets mode to 1,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 292 | "temperature_raw": [ | Configuration field | Sets temperature_raw to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 293 | 30, | Statement / continuation | Contributes 30, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 294 | 34 | Statement / continuation | Contributes 34 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 295 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 296 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 297 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 298 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 299 | "name": "LeftShoulderRoll", | Configuration field | Sets name to "LeftShoulderRoll",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 300 | "index": 15, | Configuration field | Sets index to 15,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 301 | "group": null, | Configuration field | Sets group to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 302 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 303 | "position": 1.5, | Configuration field | Sets position to 1.5,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 304 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 305 | "effort": 0.25, | Configuration field | Sets effort to 0.25,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 306 | "temperature_c": 34.0, | Configuration field | Sets temperature_c to 34.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 307 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 308 | "idl_index": 15, | Configuration field | Sets idl_index to 15,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 309 | "mode": 1, | Configuration field | Sets mode to 1,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 310 | "temperature_raw": [ | Configuration field | Sets temperature_raw to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 311 | 30, | Statement / continuation | Contributes 30, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 312 | 34 | Statement / continuation | Contributes 34 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 313 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 314 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 315 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 316 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 317 | "name": "LeftShoulderYaw", | Configuration field | Sets name to "LeftShoulderYaw",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 318 | "index": 16, | Configuration field | Sets index to 16,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 319 | "group": null, | Configuration field | Sets group to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 320 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 321 | "position": 1.6, | Configuration field | Sets position to 1.6,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 322 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 323 | "effort": 0.25, | Configuration field | Sets effort to 0.25,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 324 | "temperature_c": 34.0, | Configuration field | Sets temperature_c to 34.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 325 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 326 | "idl_index": 16, | Configuration field | Sets idl_index to 16,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 327 | "mode": 1, | Configuration field | Sets mode to 1,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 328 | "temperature_raw": [ | Configuration field | Sets temperature_raw to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 329 | 30, | Statement / continuation | Contributes 30, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 330 | 34 | Statement / continuation | Contributes 34 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 331 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 332 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 333 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 334 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 335 | "name": "LeftElbow", | Configuration field | Sets name to "LeftElbow",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 336 | "index": 17, | Configuration field | Sets index to 17,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 337 | "group": null, | Configuration field | Sets group to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 338 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 339 | "position": 1.7000000000000002, | Configuration field | Sets position to 1.7000000000000002,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 340 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 341 | "effort": 0.25, | Configuration field | Sets effort to 0.25,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 342 | "temperature_c": 34.0, | Configuration field | Sets temperature_c to 34.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 343 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 344 | "idl_index": 17, | Configuration field | Sets idl_index to 17,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 345 | "mode": 1, | Configuration field | Sets mode to 1,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 346 | "temperature_raw": [ | Configuration field | Sets temperature_raw to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 347 | 30, | Statement / continuation | Contributes 30, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 348 | 34 | Statement / continuation | Contributes 34 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 349 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 350 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 351 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 352 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 353 | "name": "LeftWristRoll", | Configuration field | Sets name to "LeftWristRoll",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 354 | "index": 18, | Configuration field | Sets index to 18,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 355 | "group": null, | Configuration field | Sets group to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 356 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 357 | "position": 1.8, | Configuration field | Sets position to 1.8,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 358 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 359 | "effort": 0.25, | Configuration field | Sets effort to 0.25,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 360 | "temperature_c": 34.0, | Configuration field | Sets temperature_c to 34.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 361 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 362 | "idl_index": 18, | Configuration field | Sets idl_index to 18,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 363 | "mode": 1, | Configuration field | Sets mode to 1,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 364 | "temperature_raw": [ | Configuration field | Sets temperature_raw to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 365 | 30, | Statement / continuation | Contributes 30, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 366 | 34 | Statement / continuation | Contributes 34 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 367 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 368 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 369 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 370 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 371 | "name": "RightShoulderPitch", | Configuration field | Sets name to "RightShoulderPitch",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 372 | "index": 19, | Configuration field | Sets index to 19,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 373 | "group": null, | Configuration field | Sets group to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 374 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 375 | "position": 1.9000000000000001, | Configuration field | Sets position to 1.9000000000000001,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 376 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 377 | "effort": 0.25, | Configuration field | Sets effort to 0.25,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 378 | "temperature_c": 34.0, | Configuration field | Sets temperature_c to 34.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 379 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 380 | "idl_index": 19, | Configuration field | Sets idl_index to 19,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 381 | "mode": 1, | Configuration field | Sets mode to 1,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 382 | "temperature_raw": [ | Configuration field | Sets temperature_raw to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 383 | 30, | Statement / continuation | Contributes 30, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 384 | 34 | Statement / continuation | Contributes 34 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 385 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 386 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 387 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 388 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 389 | "name": "RightShoulderRoll", | Configuration field | Sets name to "RightShoulderRoll",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 390 | "index": 20, | Configuration field | Sets index to 20,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 391 | "group": null, | Configuration field | Sets group to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 392 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 393 | "position": 2.0, | Configuration field | Sets position to 2.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 394 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 395 | "effort": 0.25, | Configuration field | Sets effort to 0.25,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 396 | "temperature_c": 34.0, | Configuration field | Sets temperature_c to 34.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 397 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 398 | "idl_index": 20, | Configuration field | Sets idl_index to 20,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 399 | "mode": 1, | Configuration field | Sets mode to 1,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 400 | "temperature_raw": [ | Configuration field | Sets temperature_raw to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 401 | 30, | Statement / continuation | Contributes 30, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 402 | 34 | Statement / continuation | Contributes 34 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 403 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 404 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 405 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 406 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 407 | "name": "RightShoulderYaw", | Configuration field | Sets name to "RightShoulderYaw",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 408 | "index": 21, | Configuration field | Sets index to 21,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 409 | "group": null, | Configuration field | Sets group to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 410 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 411 | "position": 2.1, | Configuration field | Sets position to 2.1,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 412 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 413 | "effort": 0.25, | Configuration field | Sets effort to 0.25,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 414 | "temperature_c": 34.0, | Configuration field | Sets temperature_c to 34.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 415 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 416 | "idl_index": 21, | Configuration field | Sets idl_index to 21,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 417 | "mode": 1, | Configuration field | Sets mode to 1,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 418 | "temperature_raw": [ | Configuration field | Sets temperature_raw to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 419 | 30, | Statement / continuation | Contributes 30, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 420 | 34 | Statement / continuation | Contributes 34 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 421 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 422 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 423 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 424 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 425 | "name": "RightElbow", | Configuration field | Sets name to "RightElbow",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 426 | "index": 22, | Configuration field | Sets index to 22,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 427 | "group": null, | Configuration field | Sets group to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 428 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 429 | "position": 2.2, | Configuration field | Sets position to 2.2,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 430 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 431 | "effort": 0.25, | Configuration field | Sets effort to 0.25,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 432 | "temperature_c": 34.0, | Configuration field | Sets temperature_c to 34.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 433 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 434 | "idl_index": 22, | Configuration field | Sets idl_index to 22,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 435 | "mode": 1, | Configuration field | Sets mode to 1,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 436 | "temperature_raw": [ | Configuration field | Sets temperature_raw to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 437 | 30, | Statement / continuation | Contributes 30, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 438 | 34 | Statement / continuation | Contributes 34 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 439 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 440 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 441 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 442 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 443 | "name": "RightWristRoll", | Configuration field | Sets name to "RightWristRoll",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 444 | "index": 23, | Configuration field | Sets index to 23,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 445 | "group": null, | Configuration field | Sets group to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 446 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 447 | "position": 2.3000000000000003, | Configuration field | Sets position to 2.3000000000000003,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 448 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 449 | "effort": 0.25, | Configuration field | Sets effort to 0.25,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 450 | "temperature_c": 34.0, | Configuration field | Sets temperature_c to 34.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 451 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 452 | "idl_index": 23, | Configuration field | Sets idl_index to 23,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 453 | "mode": 1, | Configuration field | Sets mode to 1,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 454 | "temperature_raw": [ | Configuration field | Sets temperature_raw to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 455 | 30, | Statement / continuation | Contributes 30, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 456 | 34 | Statement / continuation | Contributes 34 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 457 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 458 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 459 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 460 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 461 | "name": "HEAD_PITCH", | Configuration field | Sets name to "HEAD_PITCH",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 462 | "index": 24, | Configuration field | Sets index to 24,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 463 | "group": null, | Configuration field | Sets group to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 464 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 465 | "position": 2.4000000000000004, | Configuration field | Sets position to 2.4000000000000004,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 466 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 467 | "effort": 0.25, | Configuration field | Sets effort to 0.25,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 468 | "temperature_c": 34.0, | Configuration field | Sets temperature_c to 34.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 469 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 470 | "idl_index": 24, | Configuration field | Sets idl_index to 24,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 471 | "mode": 1, | Configuration field | Sets mode to 1,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 472 | "temperature_raw": [ | Configuration field | Sets temperature_raw to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 473 | 30, | Statement / continuation | Contributes 30, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 474 | 34 | Statement / continuation | Contributes 34 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 475 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 476 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 477 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 478 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 479 | "name": "HEAD_YAW", | Configuration field | Sets name to "HEAD_YAW",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 480 | "index": 25, | Configuration field | Sets index to 25,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 481 | "group": null, | Configuration field | Sets group to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 482 | "reported": true, | Configuration field | Sets reported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 483 | "position": 2.5, | Configuration field | Sets position to 2.5,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 484 | "velocity": 0.0, | Configuration field | Sets velocity to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 485 | "effort": 0.25, | Configuration field | Sets effort to 0.25,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 486 | "temperature_c": 34.0, | Configuration field | Sets temperature_c to 34.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 487 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 488 | "idl_index": 25, | Configuration field | Sets idl_index to 25,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 489 | "mode": 1, | Configuration field | Sets mode to 1,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 490 | "temperature_raw": [ | Configuration field | Sets temperature_raw to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 491 | 30, | Statement / continuation | Contributes 30, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 492 | 34 | Statement / continuation | Contributes 34 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 493 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 494 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 495 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 496 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 497 | "layout": "R1 (config/r1_joint_mapping.json)", | Configuration field | Sets layout to "R1 (config/r1_joint_mapping.json)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 498 | "expected_count": 26, | Configuration field | Sets expected_count to 26,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 499 | "units": { | Configuration field | Sets units to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 500 | "position": "rad", | Configuration field | Sets position to "rad",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 501 | "velocity": "rad/s", | Configuration field | Sets velocity to "rad/s",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 502 | "effort": "N\\u00b7m", | Configuration field | Sets effort to "N\\u00b7m",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 503 | "temperature": "\\u00b0C" | Configuration field | Sets temperature to "\\u00b0C". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 504 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 505 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 506 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 507 | "imu": { | Configuration field | Sets imu to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 508 | "key": "imu", | Configuration field | Sets key to "imu",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 509 | "label": "IMU", | Configuration field | Sets label to "IMU",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 510 | "supported": true, | Configuration field | Sets supported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 511 | "available": true, | Configuration field | Sets available to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 512 | "state": "STALE", | Configuration field | Sets state to "STALE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 513 | "freshness": { | Configuration field | Sets freshness to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 514 | "received": true, | Configuration field | Sets received to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 515 | "last_update": null, | Configuration field | Sets last_update to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 516 | "age_ms": 3000, | Configuration field | Sets age_ms to 3000,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 517 | "stale": true, | Configuration field | Sets stale to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 518 | "stale_after_ms": 1000 | Configuration field | Sets stale_after_ms to 1000. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 519 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 520 | "timestamp": null, | Configuration field | Sets timestamp to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 521 | "source": "rt/secondary_imu", | Configuration field | Sets source to "rt/secondary_imu",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 522 | "origin": "ROBOT", | Configuration field | Sets origin to "ROBOT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 523 | "reason": "rt/secondary_imu: last update 3000 ms ago (stale after 1000 ms)", | Configuration field | Sets reason to "rt/secondary_imu: last update 3000 ms ago (stale after 1000 ms)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 524 | "devices": [], | Configuration field | Sets devices to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 525 | "extensions": {}, | Configuration field | Sets extensions to {},. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 526 | "values": { | Configuration field | Sets values to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 527 | "orientation": { | Configuration field | Sets orientation to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 528 | "roll": 0.1, | Configuration field | Sets roll to 0.1,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 529 | "pitch": -0.05, | Configuration field | Sets pitch to -0.05,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 530 | "yaw": 1.5, | Configuration field | Sets yaw to 1.5,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 531 | "unit": "rad" | Configuration field | Sets unit to "rad". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 532 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 533 | "quaternion": { | Configuration field | Sets quaternion to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 534 | "w": 1.0, | Configuration field | Sets w to 1.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 535 | "x": 0.0, | Configuration field | Sets x to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 536 | "y": 0.0, | Configuration field | Sets y to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 537 | "z": 0.0 | Configuration field | Sets z to 0.0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 538 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 539 | "angular_velocity": { | Configuration field | Sets angular_velocity to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 540 | "x": 0.01, | Configuration field | Sets x to 0.01,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 541 | "y": 0.02, | Configuration field | Sets y to 0.02,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 542 | "z": 0.03, | Configuration field | Sets z to 0.03,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 543 | "unit": "rad/s" | Configuration field | Sets unit to "rad/s". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 544 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 545 | "linear_acceleration": { | Configuration field | Sets linear_acceleration to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 546 | "x": 0.0, | Configuration field | Sets x to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 547 | "y": 0.1, | Configuration field | Sets y to 0.1,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 548 | "z": 9.81, | Configuration field | Sets z to 9.81,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 549 | "unit": "m/s\\u00b2" | Configuration field | Sets unit to "m/s\\u00b2". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 550 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 551 | "frame": "secondary IMU" | Configuration field | Sets frame to "secondary IMU". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 552 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 553 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 554 | "battery": { | Configuration field | Sets battery to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 555 | "key": "battery", | Configuration field | Sets key to "battery",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 556 | "label": "Battery", | Configuration field | Sets label to "Battery",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 557 | "supported": false, | Configuration field | Sets supported to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 558 | "available": false, | Configuration field | Sets available to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 559 | "state": "NOT_REPORTED", | Configuration field | Sets state to "NOT_REPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 560 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 561 | "timestamp": null, | Configuration field | Sets timestamp to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 562 | "source": null, | Configuration field | Sets source to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 563 | "origin": "NONE", | Configuration field | Sets origin to "NONE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 564 | "reason": "The R1 runtime reads no battery state (only rt/lowstate and rt/secondary_imu)", | Configuration field | Sets reason to "The R1 runtime reads no battery state (only rt/lowstate and rt/secondary_imu)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 565 | "devices": [], | Configuration field | Sets devices to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 566 | "extensions": {}, | Configuration field | Sets extensions to {},. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 567 | "values": null | Configuration field | Sets values to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 568 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 569 | "temperatures": { | Configuration field | Sets temperatures to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 570 | "key": "temperatures", | Configuration field | Sets key to "temperatures",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 571 | "label": "Temperatures", | Configuration field | Sets label to "Temperatures",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 572 | "supported": true, | Configuration field | Sets supported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 573 | "available": true, | Configuration field | Sets available to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 574 | "state": "LIVE", | Configuration field | Sets state to "LIVE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 575 | "freshness": { | Configuration field | Sets freshness to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 576 | "received": true, | Configuration field | Sets received to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 577 | "last_update": null, | Configuration field | Sets last_update to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 578 | "age_ms": 200, | Configuration field | Sets age_ms to 200,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 579 | "stale": false, | Configuration field | Sets stale to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 580 | "stale_after_ms": 1000 | Configuration field | Sets stale_after_ms to 1000. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 581 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 582 | "timestamp": null, | Configuration field | Sets timestamp to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 583 | "source": "rt/lowstate", | Configuration field | Sets source to "rt/lowstate",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 584 | "origin": "ROBOT", | Configuration field | Sets origin to "ROBOT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 585 | "reason": "", | Configuration field | Sets reason to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 586 | "devices": [], | Configuration field | Sets devices to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 587 | "extensions": {}, | Configuration field | Sets extensions to {},. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 588 | "values": { | Configuration field | Sets values to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 589 | "readings": [ | Configuration field | Sets readings to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 590 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 591 | "name": "LeftHipPitch", | Configuration field | Sets name to "LeftHipPitch",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 592 | "celsius": 34.0, | Configuration field | Sets celsius to 34.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 593 | "kind": "motor", | Configuration field | Sets kind to "motor",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 594 | "group": null | Configuration field | Sets group to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 595 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 596 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 597 | "name": "LeftHipRoll", | Configuration field | Sets name to "LeftHipRoll",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 598 | "celsius": 34.0, | Configuration field | Sets celsius to 34.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 599 | "kind": "motor", | Configuration field | Sets kind to "motor",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 600 | "group": null | Configuration field | Sets group to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 601 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 602 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 603 | "name": "LeftHipYaw", | Configuration field | Sets name to "LeftHipYaw",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 604 | "celsius": 34.0, | Configuration field | Sets celsius to 34.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 605 | "kind": "motor", | Configuration field | Sets kind to "motor",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 606 | "group": null | Configuration field | Sets group to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 607 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 608 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 609 | "name": "LeftKnee", | Configuration field | Sets name to "LeftKnee",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 610 | "celsius": 34.0, | Configuration field | Sets celsius to 34.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 611 | "kind": "motor", | Configuration field | Sets kind to "motor",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 612 | "group": null | Configuration field | Sets group to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 613 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 614 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 615 | "name": "LeftAnklePitch", | Configuration field | Sets name to "LeftAnklePitch",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 616 | "celsius": 34.0, | Configuration field | Sets celsius to 34.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 617 | "kind": "motor", | Configuration field | Sets kind to "motor",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 618 | "group": null | Configuration field | Sets group to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 619 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 620 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 621 | "name": "LeftAnkleRoll", | Configuration field | Sets name to "LeftAnkleRoll",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 622 | "celsius": 34.0, | Configuration field | Sets celsius to 34.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 623 | "kind": "motor", | Configuration field | Sets kind to "motor",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 624 | "group": null | Configuration field | Sets group to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 625 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 626 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 627 | "name": "RightHipPitch", | Configuration field | Sets name to "RightHipPitch",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 628 | "celsius": 34.0, | Configuration field | Sets celsius to 34.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 629 | "kind": "motor", | Configuration field | Sets kind to "motor",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 630 | "group": null | Configuration field | Sets group to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 631 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 632 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 633 | "name": "RightHipRoll", | Configuration field | Sets name to "RightHipRoll",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 634 | "celsius": 34.0, | Configuration field | Sets celsius to 34.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 635 | "kind": "motor", | Configuration field | Sets kind to "motor",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 636 | "group": null | Configuration field | Sets group to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 637 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 638 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 639 | "name": "RightHipYaw", | Configuration field | Sets name to "RightHipYaw",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 640 | "celsius": 34.0, | Configuration field | Sets celsius to 34.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 641 | "kind": "motor", | Configuration field | Sets kind to "motor",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 642 | "group": null | Configuration field | Sets group to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 643 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 644 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 645 | "name": "RightKnee", | Configuration field | Sets name to "RightKnee",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 646 | "celsius": 34.0, | Configuration field | Sets celsius to 34.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 647 | "kind": "motor", | Configuration field | Sets kind to "motor",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 648 | "group": null | Configuration field | Sets group to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 649 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 650 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 651 | "name": "RightAnklePitch", | Configuration field | Sets name to "RightAnklePitch",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 652 | "celsius": 34.0, | Configuration field | Sets celsius to 34.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 653 | "kind": "motor", | Configuration field | Sets kind to "motor",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 654 | "group": null | Configuration field | Sets group to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 655 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 656 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 657 | "name": "RightAnkleRoll", | Configuration field | Sets name to "RightAnkleRoll",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 658 | "celsius": 34.0, | Configuration field | Sets celsius to 34.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 659 | "kind": "motor", | Configuration field | Sets kind to "motor",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 660 | "group": null | Configuration field | Sets group to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 661 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 662 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 663 | "name": "WaistRoll", | Configuration field | Sets name to "WaistRoll",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 664 | "celsius": 34.0, | Configuration field | Sets celsius to 34.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 665 | "kind": "motor", | Configuration field | Sets kind to "motor",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 666 | "group": null | Configuration field | Sets group to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 667 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 668 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 669 | "name": "WaistYaw", | Configuration field | Sets name to "WaistYaw",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 670 | "celsius": 34.0, | Configuration field | Sets celsius to 34.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 671 | "kind": "motor", | Configuration field | Sets kind to "motor",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 672 | "group": null | Configuration field | Sets group to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 673 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 674 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 675 | "name": "LeftShoulderPitch", | Configuration field | Sets name to "LeftShoulderPitch",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 676 | "celsius": 34.0, | Configuration field | Sets celsius to 34.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 677 | "kind": "motor", | Configuration field | Sets kind to "motor",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 678 | "group": null | Configuration field | Sets group to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 679 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 680 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 681 | "name": "LeftShoulderRoll", | Configuration field | Sets name to "LeftShoulderRoll",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 682 | "celsius": 34.0, | Configuration field | Sets celsius to 34.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 683 | "kind": "motor", | Configuration field | Sets kind to "motor",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 684 | "group": null | Configuration field | Sets group to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 685 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 686 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 687 | "name": "LeftShoulderYaw", | Configuration field | Sets name to "LeftShoulderYaw",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 688 | "celsius": 34.0, | Configuration field | Sets celsius to 34.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 689 | "kind": "motor", | Configuration field | Sets kind to "motor",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 690 | "group": null | Configuration field | Sets group to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 691 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 692 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 693 | "name": "LeftElbow", | Configuration field | Sets name to "LeftElbow",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 694 | "celsius": 34.0, | Configuration field | Sets celsius to 34.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 695 | "kind": "motor", | Configuration field | Sets kind to "motor",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 696 | "group": null | Configuration field | Sets group to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 697 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 698 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 699 | "name": "LeftWristRoll", | Configuration field | Sets name to "LeftWristRoll",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 700 | "celsius": 34.0, | Configuration field | Sets celsius to 34.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 701 | "kind": "motor", | Configuration field | Sets kind to "motor",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 702 | "group": null | Configuration field | Sets group to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 703 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 704 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 705 | "name": "RightShoulderPitch", | Configuration field | Sets name to "RightShoulderPitch",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 706 | "celsius": 34.0, | Configuration field | Sets celsius to 34.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 707 | "kind": "motor", | Configuration field | Sets kind to "motor",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 708 | "group": null | Configuration field | Sets group to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 709 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 710 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 711 | "name": "RightShoulderRoll", | Configuration field | Sets name to "RightShoulderRoll",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 712 | "celsius": 34.0, | Configuration field | Sets celsius to 34.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 713 | "kind": "motor", | Configuration field | Sets kind to "motor",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 714 | "group": null | Configuration field | Sets group to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 715 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 716 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 717 | "name": "RightShoulderYaw", | Configuration field | Sets name to "RightShoulderYaw",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 718 | "celsius": 34.0, | Configuration field | Sets celsius to 34.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 719 | "kind": "motor", | Configuration field | Sets kind to "motor",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 720 | "group": null | Configuration field | Sets group to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 721 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 722 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 723 | "name": "RightElbow", | Configuration field | Sets name to "RightElbow",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 724 | "celsius": 34.0, | Configuration field | Sets celsius to 34.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 725 | "kind": "motor", | Configuration field | Sets kind to "motor",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 726 | "group": null | Configuration field | Sets group to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 727 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 728 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 729 | "name": "RightWristRoll", | Configuration field | Sets name to "RightWristRoll",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 730 | "celsius": 34.0, | Configuration field | Sets celsius to 34.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 731 | "kind": "motor", | Configuration field | Sets kind to "motor",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 732 | "group": null | Configuration field | Sets group to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 733 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 734 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 735 | "name": "HEAD_PITCH", | Configuration field | Sets name to "HEAD_PITCH",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 736 | "celsius": 34.0, | Configuration field | Sets celsius to 34.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 737 | "kind": "motor", | Configuration field | Sets kind to "motor",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 738 | "group": null | Configuration field | Sets group to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 739 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 740 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 741 | "name": "HEAD_YAW", | Configuration field | Sets name to "HEAD_YAW",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 742 | "celsius": 34.0, | Configuration field | Sets celsius to 34.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 743 | "kind": "motor", | Configuration field | Sets kind to "motor",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 744 | "group": null | Configuration field | Sets group to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 745 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 746 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 747 | "max_c": 34.0, | Configuration field | Sets max_c to 34.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 748 | "mean_c": 34.0, | Configuration field | Sets mean_c to 34.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 749 | "hottest": "LeftHipPitch" | Configuration field | Sets hottest to "LeftHipPitch". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 750 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 751 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 752 | "compute": { | Configuration field | Sets compute to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 753 | "key": "compute", | Configuration field | Sets key to "compute",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 754 | "label": "Compute", | Configuration field | Sets label to "Compute",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 755 | "supported": false, | Configuration field | Sets supported to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 756 | "available": false, | Configuration field | Sets available to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 757 | "state": "NOT_REPORTED", | Configuration field | Sets state to "NOT_REPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 758 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 759 | "timestamp": null, | Configuration field | Sets timestamp to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 760 | "source": null, | Configuration field | Sets source to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 761 | "origin": "NONE", | Configuration field | Sets origin to "NONE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 762 | "reason": "The R1 runtime reads no compute state", | Configuration field | Sets reason to "The R1 runtime reads no compute state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 763 | "devices": [], | Configuration field | Sets devices to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 764 | "extensions": {}, | Configuration field | Sets extensions to {},. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 765 | "values": null | Configuration field | Sets values to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 766 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 767 | "network": { | Configuration field | Sets network to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 768 | "key": "network", | Configuration field | Sets key to "network",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 769 | "label": "Network", | Configuration field | Sets label to "Network",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 770 | "supported": true, | Configuration field | Sets supported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 771 | "available": true, | Configuration field | Sets available to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 772 | "state": "LIVE", | Configuration field | Sets state to "LIVE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 773 | "freshness": { | Configuration field | Sets freshness to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 774 | "received": true, | Configuration field | Sets received to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 775 | "last_update": null, | Configuration field | Sets last_update to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 776 | "age_ms": 200, | Configuration field | Sets age_ms to 200,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 777 | "stale": false, | Configuration field | Sets stale to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 778 | "stale_after_ms": 1000 | Configuration field | Sets stale_after_ms to 1000. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 779 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 780 | "timestamp": null, | Configuration field | Sets timestamp to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 781 | "source": "R1 DDS streams", | Configuration field | Sets source to "R1 DDS streams",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 782 | "origin": "ROBOT", | Configuration field | Sets origin to "ROBOT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 783 | "reason": "", | Configuration field | Sets reason to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 784 | "devices": [], | Configuration field | Sets devices to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 785 | "extensions": {}, | Configuration field | Sets extensions to {},. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 786 | "values": { | Configuration field | Sets values to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 787 | "transport": "DDS", | Configuration field | Sets transport to "DDS",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 788 | "link": "CONNECTED", | Configuration field | Sets link to "CONNECTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 789 | "detail": "rt/lowstate, rt/secondary_imu" | Configuration field | Sets detail to "rt/lowstate, rt/secondary_imu". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 790 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 791 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 792 | "odometry": { | Configuration field | Sets odometry to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 793 | "key": "odometry", | Configuration field | Sets key to "odometry",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 794 | "label": "Odometry", | Configuration field | Sets label to "Odometry",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 795 | "supported": false, | Configuration field | Sets supported to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 796 | "available": false, | Configuration field | Sets available to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 797 | "state": "NOT_REPORTED", | Configuration field | Sets state to "NOT_REPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 798 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 799 | "timestamp": null, | Configuration field | Sets timestamp to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 800 | "source": null, | Configuration field | Sets source to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 801 | "origin": "NONE", | Configuration field | Sets origin to "NONE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 802 | "reason": "The R1 runtime reads no odometry", | Configuration field | Sets reason to "The R1 runtime reads no odometry",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 803 | "devices": [], | Configuration field | Sets devices to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 804 | "extensions": {}, | Configuration field | Sets extensions to {},. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 805 | "values": null | Configuration field | Sets values to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 806 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 807 | "contact": { | Configuration field | Sets contact to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 808 | "key": "contact", | Configuration field | Sets key to "contact",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 809 | "label": "Contact", | Configuration field | Sets label to "Contact",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 810 | "supported": false, | Configuration field | Sets supported to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 811 | "available": false, | Configuration field | Sets available to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 812 | "state": "NOT_REPORTED", | Configuration field | Sets state to "NOT_REPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 813 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 814 | "timestamp": null, | Configuration field | Sets timestamp to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 815 | "source": null, | Configuration field | Sets source to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 816 | "origin": "NONE", | Configuration field | Sets origin to "NONE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 817 | "reason": "The R1 runtime reads no contact or pressure sensors", | Configuration field | Sets reason to "The R1 runtime reads no contact or pressure sensors",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 818 | "devices": [], | Configuration field | Sets devices to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 819 | "extensions": {}, | Configuration field | Sets extensions to {},. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 820 | "values": null | Configuration field | Sets values to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 821 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 822 | "cameras": { | Configuration field | Sets cameras to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 823 | "key": "cameras", | Configuration field | Sets key to "cameras",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 824 | "label": "Cameras", | Configuration field | Sets label to "Cameras",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 825 | "supported": false, | Configuration field | Sets supported to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 826 | "available": false, | Configuration field | Sets available to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 827 | "state": "NOT_REPORTED", | Configuration field | Sets state to "NOT_REPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 828 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 829 | "timestamp": null, | Configuration field | Sets timestamp to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 830 | "source": null, | Configuration field | Sets source to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 831 | "origin": "NONE", | Configuration field | Sets origin to "NONE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 832 | "reason": "The R1 runtime has no camera source", | Configuration field | Sets reason to "The R1 runtime has no camera source",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 833 | "devices": [], | Configuration field | Sets devices to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 834 | "extensions": {}, | Configuration field | Sets extensions to {},. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 835 | "values": null | Configuration field | Sets values to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 836 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 837 | "depth": { | Configuration field | Sets depth to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 838 | "key": "depth", | Configuration field | Sets key to "depth",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 839 | "label": "Depth", | Configuration field | Sets label to "Depth",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 840 | "supported": false, | Configuration field | Sets supported to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 841 | "available": false, | Configuration field | Sets available to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 842 | "state": "NOT_REPORTED", | Configuration field | Sets state to "NOT_REPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 843 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 844 | "timestamp": null, | Configuration field | Sets timestamp to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 845 | "source": null, | Configuration field | Sets source to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 846 | "origin": "NONE", | Configuration field | Sets origin to "NONE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 847 | "reason": "The R1 runtime has no depth source", | Configuration field | Sets reason to "The R1 runtime has no depth source",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 848 | "devices": [], | Configuration field | Sets devices to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 849 | "extensions": {}, | Configuration field | Sets extensions to {},. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 850 | "values": null | Configuration field | Sets values to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 851 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 852 | "lidar": { | Configuration field | Sets lidar to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 853 | "key": "lidar", | Configuration field | Sets key to "lidar",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 854 | "label": "LiDAR", | Configuration field | Sets label to "LiDAR",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 855 | "supported": false, | Configuration field | Sets supported to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 856 | "available": false, | Configuration field | Sets available to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 857 | "state": "NOT_REPORTED", | Configuration field | Sets state to "NOT_REPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 858 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 859 | "timestamp": null, | Configuration field | Sets timestamp to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 860 | "source": null, | Configuration field | Sets source to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 861 | "origin": "NONE", | Configuration field | Sets origin to "NONE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 862 | "reason": "The R1 runtime has no LiDAR source", | Configuration field | Sets reason to "The R1 runtime has no LiDAR source",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 863 | "devices": [], | Configuration field | Sets devices to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 864 | "extensions": {}, | Configuration field | Sets extensions to {},. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 865 | "values": null | Configuration field | Sets values to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 866 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 867 | "audio": { | Configuration field | Sets audio to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 868 | "key": "audio", | Configuration field | Sets key to "audio",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 869 | "label": "Microphones / audio", | Configuration field | Sets label to "Microphones / audio",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 870 | "supported": false, | Configuration field | Sets supported to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 871 | "available": false, | Configuration field | Sets available to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 872 | "state": "NOT_REPORTED", | Configuration field | Sets state to "NOT_REPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 873 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 874 | "timestamp": null, | Configuration field | Sets timestamp to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 875 | "source": null, | Configuration field | Sets source to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 876 | "origin": "NONE", | Configuration field | Sets origin to "NONE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 877 | "reason": "The R1 runtime has no audio source", | Configuration field | Sets reason to "The R1 runtime has no audio source",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 878 | "devices": [], | Configuration field | Sets devices to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 879 | "extensions": {}, | Configuration field | Sets extensions to {},. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 880 | "values": null | Configuration field | Sets values to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 881 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 882 | "robot_specific": [], | Configuration field | Sets robot_specific to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 883 | "sources": [ | Configuration field | Sets sources to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 884 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 885 | "key": "lowstate", | Configuration field | Sets key to "lowstate",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 886 | "name": "rt/lowstate", | Configuration field | Sets name to "rt/lowstate",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 887 | "state": "LIVE", | Configuration field | Sets state to "LIVE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 888 | "rate_hz": 0.0, | Configuration field | Sets rate_hz to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 889 | "freshness": { | Configuration field | Sets freshness to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 890 | "received": true, | Configuration field | Sets received to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 891 | "last_update": null, | Configuration field | Sets last_update to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 892 | "age_ms": 200, | Configuration field | Sets age_ms to 200,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 893 | "stale": false, | Configuration field | Sets stale to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 894 | "stale_after_ms": 1000 | Configuration field | Sets stale_after_ms to 1000. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 895 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 896 | "error": null | Configuration field | Sets error to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 897 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 898 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 899 | "key": "secondary_imu", | Configuration field | Sets key to "secondary_imu",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 900 | "name": "rt/secondary_imu", | Configuration field | Sets name to "rt/secondary_imu",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 901 | "state": "STALE", | Configuration field | Sets state to "STALE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 902 | "rate_hz": null, | Configuration field | Sets rate_hz to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 903 | "freshness": { | Configuration field | Sets freshness to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 904 | "received": true, | Configuration field | Sets received to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 905 | "last_update": null, | Configuration field | Sets last_update to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 906 | "age_ms": 3000, | Configuration field | Sets age_ms to 3000,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 907 | "stale": true, | Configuration field | Sets stale to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 908 | "stale_after_ms": 1000 | Configuration field | Sets stale_after_ms to 1000. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 909 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 910 | "error": null | Configuration field | Sets error to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 911 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 912 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 913 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 914 | "unitree_r1": { | Configuration field | Sets unitree_r1 to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 915 | "hardware_tested": false, | Configuration field | Sets hardware_tested to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 916 | "state_reception": "test_later", | Configuration field | Sets state_reception to "test_later",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 917 | "available_joint_count": 26 | Configuration field | Sets available_joint_count to 26. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 918 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 919 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 920 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-d7a5a974674334"></a>

#### 10.678 Booster_T2/dashboard/frontend/src/test/fixtures/sensors_unitree_unavailable.json

- Package and format — · json · test/development. 195 lines.
- Role sensors unitree unavailable — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```json
    1  {
    2    "robot_id": "unitree_r1",
    3    "server_time": 1791062045134.6992,
    4    "capability": "test_later",
    5    "origin": "NONE",
    6    "detail": "R1Robot runtime not loaded in this backend process: R1 sensor data needs a backend that owns the R1 runtime and DDS (G48)",
    7    "joints": {
    8      "key": "joints",
    9      "label": "Joints",
   10      "supported": true,
   11      "available": false,
   12      "state": "UNAVAILABLE",
   13      "freshness": null,
   14      "timestamp": null,
   15      "source": null,
   16      "origin": "NONE",
   17      "reason": "R1Robot runtime not loaded in this backend process: R1 sensor data needs a backend that owns the R1 runtime and DDS (G48)",
   18      "devices": [],
   19      "extensions": {},
   20      "values": null
   21    },
   22    "imu": {
   23      "key": "imu",
   24      "label": "IMU",
   25      "supported": true,
   26      "available": false,
   27      "state": "UNAVAILABLE",
   28      "freshness": null,
   29      "timestamp": null,
   30      "source": null,
   31      "origin": "NONE",
   32      "reason": "R1Robot runtime not loaded in this backend process: R1 sensor data needs a backend that owns the R1 runtime and DDS (G48)",
   33      "devices": [],
   34      "extensions": {},
   35      "values": null
   36    },
   37    "battery": {
   38      "key": "battery",
   39      "label": "Battery",
   40      "supported": false,
   41      "available": false,
   42      "state": "NOT_REPORTED",
   43      "freshness": null,
   44      "timestamp": null,
   45      "source": null,
   46      "origin": "NONE",
   47      "reason": "The R1 runtime reads no battery state (only rt/lowstate and rt/secondary_imu)",
   48      "devices": [],
   49      "extensions": {},
   50      "values": null
   51    },
   52    "temperatures": {
   53      "key": "temperatures",
   54      "label": "Temperatures",
   55      "supported": true,
   56      "available": false,
   57      "state": "UNAVAILABLE",
   58      "freshness": null,
   59      "timestamp": null,
   60      "source": null,
   61      "origin": "NONE",
   62      "reason": "R1Robot runtime not loaded in this backend process: R1 sensor data needs a backend that owns the R1 runtime and DDS (G48)",
   63      "devices": [],
   64      "extensions": {},
   65      "values": null
   66    },
   67    "compute": {
   68      "key": "compute",
   69      "label": "Compute",
   70      "supported": false,
   71      "available": false,
   72      "state": "NOT_REPORTED",
   73      "freshness": null,
   74      "timestamp": null,
   75      "source": null,
   76      "origin": "NONE",
   77      "reason": "The R1 runtime reads no compute state",
   78      "devices": [],
   79      "extensions": {},
   80      "values": null
   81    },
   82    "network": {
   83      "key": "network",
   84      "label": "Network",
   85      "supported": true,
   86      "available": false,
   87      "state": "UNAVAILABLE",
   88      "freshness": null,
   89      "timestamp": null,
   90      "source": null,
   91      "origin": "NONE",
   92      "reason": "R1Robot runtime not loaded in this backend process: R1 sensor data needs a backend that owns the R1 runtime and DDS (G48)",
   93      "devices": [],
   94      "extensions": {},
   95      "values": null
   96    },
   97    "odometry": {
   98      "key": "odometry",
   99      "label": "Odometry",
  100      "supported": false,
  101      "available": false,
  102      "state": "NOT_REPORTED",
  103      "freshness": null,
  104      "timestamp": null,
  105      "source": null,
  106      "origin": "NONE",
  107      "reason": "The R1 runtime reads no odometry",
  108      "devices": [],
  109      "extensions": {},
  110      "values": null
  111    },
  112    "contact": {
  113      "key": "contact",
  114      "label": "Contact",
  115      "supported": false,
  116      "available": false,
  117      "state": "NOT_REPORTED",
  118      "freshness": null,
  119      "timestamp": null,
  120      "source": null,
  121      "origin": "NONE",
  122      "reason": "The R1 runtime reads no contact or pressure sensors",
  123      "devices": [],
  124      "extensions": {},
  125      "values": null
  126    },
  127    "cameras": {
  128      "key": "cameras",
  129      "label": "Cameras",
  130      "supported": false,
  131      "available": false,
  132      "state": "NOT_REPORTED",
  133      "freshness": null,
  134      "timestamp": null,
  135      "source": null,
  136      "origin": "NONE",
  137      "reason": "The R1 runtime has no camera source",
  138      "devices": [],
  139      "extensions": {},
  140      "values": null
  141    },
  142    "depth": {
  143      "key": "depth",
  144      "label": "Depth",
  145      "supported": false,
  146      "available": false,
  147      "state": "NOT_REPORTED",
  148      "freshness": null,
  149      "timestamp": null,
  150      "source": null,
  151      "origin": "NONE",
  152      "reason": "The R1 runtime has no depth source",
  153      "devices": [],
  154      "extensions": {},
  155      "values": null
  156    },
  157    "lidar": {
  158      "key": "lidar",
  159      "label": "LiDAR",
  160      "supported": false,
  161      "available": false,
  162      "state": "NOT_REPORTED",
  163      "freshness": null,
  164      "timestamp": null,
  165      "source": null,
  166      "origin": "NONE",
  167      "reason": "The R1 runtime has no LiDAR source",
  168      "devices": [],
  169      "extensions": {},
  170      "values": null
  171    },
  172    "audio": {
  173      "key": "audio",
  174      "label": "Microphones / audio",
  175      "supported": false,
  176      "available": false,
  177      "state": "NOT_REPORTED",
  178      "freshness": null,
  179      "timestamp": null,
  180      "source": null,
  181      "origin": "NONE",
  182      "reason": "The R1 runtime has no audio source",
  183      "devices": [],
  184      "extensions": {},
  185      "values": null
  186    },
  187    "robot_specific": [],
  188    "sources": [],
  189    "extensions": {
  190      "unitree_r1": {
  191        "hardware_tested": false,
  192        "state_reception": "test_later"
  193      }
  194    }
  195  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 2 | "robot_id": "unitree_r1", | Configuration field | Sets robot_id to "unitree_r1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3 | "server_time": 1791062045134.6992, | Configuration field | Sets server_time to 1791062045134.6992,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 4 | "capability": "test_later", | Configuration field | Sets capability to "test_later",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 5 | "origin": "NONE", | Configuration field | Sets origin to "NONE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 6 | "detail": "R1Robot runtime not loaded in this backend process: R1 sensor data needs a backend that owns the R1 runtime and DDS (G48)", | Configuration field | Sets detail to "R1Robot runtime not loaded in this backend process: R1 sensor data needs a backend that owns the R1 runtime and DDS (G48)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 7 | "joints": { | Configuration field | Sets joints to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 8 | "key": "joints", | Configuration field | Sets key to "joints",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 9 | "label": "Joints", | Configuration field | Sets label to "Joints",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 10 | "supported": true, | Configuration field | Sets supported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 11 | "available": false, | Configuration field | Sets available to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 12 | "state": "UNAVAILABLE", | Configuration field | Sets state to "UNAVAILABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 13 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 14 | "timestamp": null, | Configuration field | Sets timestamp to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 15 | "source": null, | Configuration field | Sets source to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 16 | "origin": "NONE", | Configuration field | Sets origin to "NONE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 17 | "reason": "R1Robot runtime not loaded in this backend process: R1 sensor data needs a backend that owns the R1 runtime and DDS (G48)", | Configuration field | Sets reason to "R1Robot runtime not loaded in this backend process: R1 sensor data needs a backend that owns the R1 runtime and DDS (G48)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 18 | "devices": [], | Configuration field | Sets devices to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 19 | "extensions": {}, | Configuration field | Sets extensions to {},. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 20 | "values": null | Configuration field | Sets values to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 21 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 22 | "imu": { | Configuration field | Sets imu to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 23 | "key": "imu", | Configuration field | Sets key to "imu",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 24 | "label": "IMU", | Configuration field | Sets label to "IMU",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 25 | "supported": true, | Configuration field | Sets supported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 26 | "available": false, | Configuration field | Sets available to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 27 | "state": "UNAVAILABLE", | Configuration field | Sets state to "UNAVAILABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 28 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 29 | "timestamp": null, | Configuration field | Sets timestamp to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 30 | "source": null, | Configuration field | Sets source to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 31 | "origin": "NONE", | Configuration field | Sets origin to "NONE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 32 | "reason": "R1Robot runtime not loaded in this backend process: R1 sensor data needs a backend that owns the R1 runtime and DDS (G48)", | Configuration field | Sets reason to "R1Robot runtime not loaded in this backend process: R1 sensor data needs a backend that owns the R1 runtime and DDS (G48)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 33 | "devices": [], | Configuration field | Sets devices to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 34 | "extensions": {}, | Configuration field | Sets extensions to {},. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 35 | "values": null | Configuration field | Sets values to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 36 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 37 | "battery": { | Configuration field | Sets battery to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 38 | "key": "battery", | Configuration field | Sets key to "battery",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 39 | "label": "Battery", | Configuration field | Sets label to "Battery",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 40 | "supported": false, | Configuration field | Sets supported to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 41 | "available": false, | Configuration field | Sets available to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 42 | "state": "NOT_REPORTED", | Configuration field | Sets state to "NOT_REPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 43 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 44 | "timestamp": null, | Configuration field | Sets timestamp to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 45 | "source": null, | Configuration field | Sets source to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 46 | "origin": "NONE", | Configuration field | Sets origin to "NONE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 47 | "reason": "The R1 runtime reads no battery state (only rt/lowstate and rt/secondary_imu)", | Configuration field | Sets reason to "The R1 runtime reads no battery state (only rt/lowstate and rt/secondary_imu)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 48 | "devices": [], | Configuration field | Sets devices to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 49 | "extensions": {}, | Configuration field | Sets extensions to {},. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 50 | "values": null | Configuration field | Sets values to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 51 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 52 | "temperatures": { | Configuration field | Sets temperatures to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 53 | "key": "temperatures", | Configuration field | Sets key to "temperatures",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 54 | "label": "Temperatures", | Configuration field | Sets label to "Temperatures",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 55 | "supported": true, | Configuration field | Sets supported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 56 | "available": false, | Configuration field | Sets available to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 57 | "state": "UNAVAILABLE", | Configuration field | Sets state to "UNAVAILABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 58 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 59 | "timestamp": null, | Configuration field | Sets timestamp to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 60 | "source": null, | Configuration field | Sets source to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 61 | "origin": "NONE", | Configuration field | Sets origin to "NONE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 62 | "reason": "R1Robot runtime not loaded in this backend process: R1 sensor data needs a backend that owns the R1 runtime and DDS (G48)", | Configuration field | Sets reason to "R1Robot runtime not loaded in this backend process: R1 sensor data needs a backend that owns the R1 runtime and DDS (G48)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 63 | "devices": [], | Configuration field | Sets devices to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 64 | "extensions": {}, | Configuration field | Sets extensions to {},. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 65 | "values": null | Configuration field | Sets values to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 66 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 67 | "compute": { | Configuration field | Sets compute to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 68 | "key": "compute", | Configuration field | Sets key to "compute",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 69 | "label": "Compute", | Configuration field | Sets label to "Compute",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 70 | "supported": false, | Configuration field | Sets supported to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 71 | "available": false, | Configuration field | Sets available to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 72 | "state": "NOT_REPORTED", | Configuration field | Sets state to "NOT_REPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 73 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 74 | "timestamp": null, | Configuration field | Sets timestamp to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 75 | "source": null, | Configuration field | Sets source to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 76 | "origin": "NONE", | Configuration field | Sets origin to "NONE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 77 | "reason": "The R1 runtime reads no compute state", | Configuration field | Sets reason to "The R1 runtime reads no compute state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 78 | "devices": [], | Configuration field | Sets devices to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 79 | "extensions": {}, | Configuration field | Sets extensions to {},. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 80 | "values": null | Configuration field | Sets values to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 81 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 82 | "network": { | Configuration field | Sets network to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 83 | "key": "network", | Configuration field | Sets key to "network",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 84 | "label": "Network", | Configuration field | Sets label to "Network",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 85 | "supported": true, | Configuration field | Sets supported to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 86 | "available": false, | Configuration field | Sets available to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 87 | "state": "UNAVAILABLE", | Configuration field | Sets state to "UNAVAILABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 88 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 89 | "timestamp": null, | Configuration field | Sets timestamp to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 90 | "source": null, | Configuration field | Sets source to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 91 | "origin": "NONE", | Configuration field | Sets origin to "NONE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 92 | "reason": "R1Robot runtime not loaded in this backend process: R1 sensor data needs a backend that owns the R1 runtime and DDS (G48)", | Configuration field | Sets reason to "R1Robot runtime not loaded in this backend process: R1 sensor data needs a backend that owns the R1 runtime and DDS (G48)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 93 | "devices": [], | Configuration field | Sets devices to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 94 | "extensions": {}, | Configuration field | Sets extensions to {},. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 95 | "values": null | Configuration field | Sets values to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 96 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 97 | "odometry": { | Configuration field | Sets odometry to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 98 | "key": "odometry", | Configuration field | Sets key to "odometry",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 99 | "label": "Odometry", | Configuration field | Sets label to "Odometry",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 100 | "supported": false, | Configuration field | Sets supported to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 101 | "available": false, | Configuration field | Sets available to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 102 | "state": "NOT_REPORTED", | Configuration field | Sets state to "NOT_REPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 103 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 104 | "timestamp": null, | Configuration field | Sets timestamp to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 105 | "source": null, | Configuration field | Sets source to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 106 | "origin": "NONE", | Configuration field | Sets origin to "NONE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 107 | "reason": "The R1 runtime reads no odometry", | Configuration field | Sets reason to "The R1 runtime reads no odometry",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 108 | "devices": [], | Configuration field | Sets devices to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 109 | "extensions": {}, | Configuration field | Sets extensions to {},. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 110 | "values": null | Configuration field | Sets values to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 111 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 112 | "contact": { | Configuration field | Sets contact to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 113 | "key": "contact", | Configuration field | Sets key to "contact",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 114 | "label": "Contact", | Configuration field | Sets label to "Contact",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 115 | "supported": false, | Configuration field | Sets supported to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 116 | "available": false, | Configuration field | Sets available to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 117 | "state": "NOT_REPORTED", | Configuration field | Sets state to "NOT_REPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 118 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 119 | "timestamp": null, | Configuration field | Sets timestamp to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 120 | "source": null, | Configuration field | Sets source to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 121 | "origin": "NONE", | Configuration field | Sets origin to "NONE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 122 | "reason": "The R1 runtime reads no contact or pressure sensors", | Configuration field | Sets reason to "The R1 runtime reads no contact or pressure sensors",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 123 | "devices": [], | Configuration field | Sets devices to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 124 | "extensions": {}, | Configuration field | Sets extensions to {},. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 125 | "values": null | Configuration field | Sets values to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 126 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 127 | "cameras": { | Configuration field | Sets cameras to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 128 | "key": "cameras", | Configuration field | Sets key to "cameras",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 129 | "label": "Cameras", | Configuration field | Sets label to "Cameras",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 130 | "supported": false, | Configuration field | Sets supported to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 131 | "available": false, | Configuration field | Sets available to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 132 | "state": "NOT_REPORTED", | Configuration field | Sets state to "NOT_REPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 133 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 134 | "timestamp": null, | Configuration field | Sets timestamp to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 135 | "source": null, | Configuration field | Sets source to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 136 | "origin": "NONE", | Configuration field | Sets origin to "NONE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 137 | "reason": "The R1 runtime has no camera source", | Configuration field | Sets reason to "The R1 runtime has no camera source",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 138 | "devices": [], | Configuration field | Sets devices to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 139 | "extensions": {}, | Configuration field | Sets extensions to {},. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 140 | "values": null | Configuration field | Sets values to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 141 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 142 | "depth": { | Configuration field | Sets depth to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 143 | "key": "depth", | Configuration field | Sets key to "depth",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 144 | "label": "Depth", | Configuration field | Sets label to "Depth",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 145 | "supported": false, | Configuration field | Sets supported to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 146 | "available": false, | Configuration field | Sets available to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 147 | "state": "NOT_REPORTED", | Configuration field | Sets state to "NOT_REPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 148 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 149 | "timestamp": null, | Configuration field | Sets timestamp to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 150 | "source": null, | Configuration field | Sets source to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 151 | "origin": "NONE", | Configuration field | Sets origin to "NONE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 152 | "reason": "The R1 runtime has no depth source", | Configuration field | Sets reason to "The R1 runtime has no depth source",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 153 | "devices": [], | Configuration field | Sets devices to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 154 | "extensions": {}, | Configuration field | Sets extensions to {},. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 155 | "values": null | Configuration field | Sets values to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 156 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 157 | "lidar": { | Configuration field | Sets lidar to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 158 | "key": "lidar", | Configuration field | Sets key to "lidar",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 159 | "label": "LiDAR", | Configuration field | Sets label to "LiDAR",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 160 | "supported": false, | Configuration field | Sets supported to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 161 | "available": false, | Configuration field | Sets available to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 162 | "state": "NOT_REPORTED", | Configuration field | Sets state to "NOT_REPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 163 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 164 | "timestamp": null, | Configuration field | Sets timestamp to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 165 | "source": null, | Configuration field | Sets source to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 166 | "origin": "NONE", | Configuration field | Sets origin to "NONE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 167 | "reason": "The R1 runtime has no LiDAR source", | Configuration field | Sets reason to "The R1 runtime has no LiDAR source",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 168 | "devices": [], | Configuration field | Sets devices to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 169 | "extensions": {}, | Configuration field | Sets extensions to {},. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 170 | "values": null | Configuration field | Sets values to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 171 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 172 | "audio": { | Configuration field | Sets audio to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 173 | "key": "audio", | Configuration field | Sets key to "audio",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 174 | "label": "Microphones / audio", | Configuration field | Sets label to "Microphones / audio",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 175 | "supported": false, | Configuration field | Sets supported to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 176 | "available": false, | Configuration field | Sets available to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 177 | "state": "NOT_REPORTED", | Configuration field | Sets state to "NOT_REPORTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 178 | "freshness": null, | Configuration field | Sets freshness to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 179 | "timestamp": null, | Configuration field | Sets timestamp to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 180 | "source": null, | Configuration field | Sets source to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 181 | "origin": "NONE", | Configuration field | Sets origin to "NONE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 182 | "reason": "The R1 runtime has no audio source", | Configuration field | Sets reason to "The R1 runtime has no audio source",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 183 | "devices": [], | Configuration field | Sets devices to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 184 | "extensions": {}, | Configuration field | Sets extensions to {},. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 185 | "values": null | Configuration field | Sets values to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 186 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 187 | "robot_specific": [], | Configuration field | Sets robot_specific to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 188 | "sources": [], | Configuration field | Sets sources to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 189 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 190 | "unitree_r1": { | Configuration field | Sets unitree_r1 to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 191 | "hardware_tested": false, | Configuration field | Sets hardware_tested to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 192 | "state_reception": "test_later" | Configuration field | Sets state_reception to "test_later". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 193 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 194 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 195 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-979b43103f4f6d"></a>

#### 10.679 Booster_T2/dashboard/frontend/src/test/fixtures/snapshot_mock.json

- Package and format — · json · test/development. 297 lines.
- Role snapshot mock — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```json
    1  {
    2    "robot_id": "booster_t2",
    3    "schema_version": 2,
    4    "source": "MOCK",
    5    "server_time": 1790966953359.6926,
    6    "backend": {
    7      "version": "0.1.0",
    8      "uptime_s": 0.0,
    9      "mode": "MOCK"
   10    },
   11    "connections": {
   12      "backend_ros": {
   13        "state": "MOCK",
   14        "detail": "Mock feed, ROS 2 not used"
   15      },
   16      "ros_robot": {
   17        "state": "MOCK",
   18        "detail": "No robot, simulated status only"
   19      }
   20    },
   21    "robot": {
   22      "link": {
   23        "state": "MOCK",
   24        "detail": "No robot, simulated status only"
   25      },
   26      "sdk": "MOCK",
   27      "sdk_detail": "Booster SDK not used in mock mode",
   28      "application_state": "ACTIVE",
   29      "robot_mode": "PREPARE",
   30      "execution": "DRY_RUN",
   31      "uptime_s": null
   32    },
   33    "bridge": {
   34      "initialized": true,
   35      "execution_enabled": false,
   36      "application_state": "ACTIVE",
   37      "backend_name": "MOCK-dashboard-feed",
   38      "operation_count": 0,
   39      "error": null,
   40      "freshness": {
   41        "received": true,
   42        "last_update": 1790966953352.2983,
   43        "age_ms": 7,
   44        "stale": false,
   45        "stale_after_ms": 2000
   46      }
   47    },
   48    "teleop": {
   49      "state": "IDLE",
   50      "valid": false,
   51      "deadman": false,
   52      "execute_requested": false,
   53      "watchdog_ok": false,
   54      "limits_ok": true,
   55      "finite": true,
   56      "stop_required": true,
   57      "dry_run_only": true,
   58      "command": {
   59        "vx": 0.0,
   60        "vy": 0.0,
   61        "vyaw": 0.0
   62      },
   63      "reason": "NO_COMMAND",
   64      "error": null,
   65      "freshness": {
   66        "received": true,
   67        "last_update": 1790966953352.2817,
   68        "age_ms": 7,
   69        "stale": false,
   70        "stale_after_ms": 1000
   71      }
   72    },
   73    "robot_state": {
   74      "link": {
   75        "state": "MOCK",
   76        "detail": "No robot, simulated status only"
   77      },
   78      "mode": "PREPARE",
   79      "mode_code": 1,
   80      "body_control": "PREPARE",
   81      "body_control_code": 2,
   82      "actions": [],
   83      "fall_state": "IS_READY",
   84      "recovery_available": false,
   85      "imu": {
   86        "roll": 3.7302505871706853e-06,
   87        "pitch": 3.873722055967989e-06,
   88        "yaw": 0.0,
   89        "gyro": [
   90          3.0128940021588712e-06,
   91          0.0014999988846054817,
   92          0.0
   93        ],
   94        "acc": [
   95          1.4347118492011672e-05,
   96          0.009999997427002057,
   97          9.81
   98        ]
   99      },
  100      "odometry": {
  101        "x": 0.0,
  102        "y": 0.0,
  103        "theta": 0.0
  104      },
  105      "motors": {
  106        "count": 31,
  107        "max_temp_c": 44.0,
  108        "mean_temp_c": 40.8,
  109        "hottest_index": 6,
  110        "lost_total": 0
  111      },
  112      "topics": [
  113        {
  114          "key": "low_state",
  115          "topic": "/low_state",
  116          "rate_hz": 10.0,
  117          "error": null,
  118          "freshness": {
  119            "received": true,
  120            "last_update": 1790966953352.3774,
  121            "age_ms": 7,
  122            "stale": false,
  123            "stale_after_ms": 1000
  124          }
  125        },
  126        {
  127          "key": "robot_states",
  128          "topic": "/robot_states",
  129          "rate_hz": 10.0,
  130          "error": null,
  131          "freshness": {
  132            "received": true,
  133            "last_update": 1790966953352.3855,
  134            "age_ms": 7,
  135            "stale": false,
  136            "stale_after_ms": 3000
  137          }
  138        },
  139        {
  140          "key": "odometer",
  141          "topic": "/odometer_state",
  142          "rate_hz": 10.0,
  143          "error": null,
  144          "freshness": {
  145            "received": true,
  146            "last_update": 1790966953352.3916,
  147            "age_ms": 7,
  148            "stale": false,
  149            "stale_after_ms": 1000
  150          }
  151        },
  152        {
  153          "key": "fall_down",
  154          "topic": "/fall_down",
  155          "rate_hz": 1.0,
  156          "error": null,
  157          "freshness": {
  158            "received": true,
  159            "last_update": 1790966953351.6401,
  160            "age_ms": 7,
  161            "stale": false,
  162            "stale_after_ms": 0
  163          }
  164        }
  165      ]
  166    },
  167    "capabilities": [
  168      {
  169        "key": "locomotion",
  170        "label": "Locomotion",
  171        "state": "DRY_RUN",
  172        "detail": "Teleop node, dry-run only"
  173      },
  174      {
  175        "key": "posture",
  176        "label": "Posture",
  177        "state": "UNAVAILABLE",
  178        "detail": "Not exposed by ROS bridge"
  179      },
  180      {
  181        "key": "builtin_action",
  182        "label": "Built-in actions",
  183        "state": "UNAVAILABLE",
  184        "detail": "Not exposed by ROS bridge"
  185      },
  186      {
  187        "key": "head",
  188        "label": "Head",
  189        "state": "UNAVAILABLE",
  190        "detail": "Not exposed by ROS bridge"
  191      },
  192      {
  193        "key": "arms",
  194        "label": "Arms",
  195        "state": "NOT_CONFIGURED",
  196        "detail": "Arm state exists in core; not exposed over ROS 2"
  197      },
  198      {
  199        "key": "gripper",
  200        "label": "Gripper",
  201        "state": "UNAVAILABLE",
  202        "detail": "Not exposed by ROS bridge"
  203      },
  204      {
  205        "key": "dexterous_hand",
  206        "label": "Dexterous hand",
  207        "state": "UNAVAILABLE",
  208        "detail": "Not exposed by ROS bridge"
  209      },
  210      {
  211        "key": "perception",
  212        "label": "Perception",
  213        "state": "NOT_CONFIGURED",
  214        "detail": "Module not integrated yet"
  215      },
  216      {
  217        "key": "navigation",
  218        "label": "Navigation",
  219        "state": "NOT_CONFIGURED",
  220        "detail": "Module not integrated yet"
  221      },
  222      {
  223        "key": "voice",
  224        "label": "Voice",
  225        "state": "NOT_CONFIGURED",
  226        "detail": "Module not integrated yet"
  227      },
  228      {
  229        "key": "ai",
  230        "label": "AI",
  231        "state": "NOT_CONFIGURED",
  232        "detail": "Module not integrated yet"
  233      }
  234    ],
  235    "health": [
  236      {
  237        "key": "robot",
  238        "label": "Robot",
  239        "state": "MOCK",
  240        "detail": "Simulated robot topics"
  241      },
  242      {
  243        "key": "ros",
  244        "label": "ROS 2",
  245        "state": "MOCK",
  246        "detail": "Simulated topics"
  247      },
  248      {
  249        "key": "backend",
  250        "label": "Backend",
  251        "state": "OK",
  252        "detail": "Serving API"
  253      },
  254      {
  255        "key": "network",
  256        "label": "Network",
  257        "state": "MOCK",
  258        "detail": "Simulated"
  259      },
  260      {
  261        "key": "sensors",
  262        "label": "Sensors",
  263        "state": "MOCK",
  264        "detail": "Simulated IMU and joints"
  265      },
  266      {
  267        "key": "perception",
  268        "label": "Perception",
  269        "state": "NOT_CONFIGURED",
  270        "detail": "Not integrated yet"
  271      },
  272      {
  273        "key": "navigation",
  274        "label": "Navigation",
  275        "state": "NOT_CONFIGURED",
  276        "detail": "Not integrated yet"
  277      },
  278      {
  279        "key": "ai",
  280        "label": "AI",
  281        "state": "NOT_CONFIGURED",
  282        "detail": "Not integrated yet"
  283      }
  284    ],
  285    "alerts": [
  286      {
  287        "severity": "INFO",
  288        "subsystem": "dashboard",
  289        "message": "Mock mode: all robot data is simulated"
  290      }
  291    ],
  292    "limits": {
  293      "vx_max": 2.0,
  294      "vy_max": 0.5,
  295      "vyaw_max": 1.0
  296    }
  297  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 2 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3 | "schema_version": 2, | Configuration field | Sets schema_version to 2,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 4 | "source": "MOCK", | Configuration field | Sets source to "MOCK",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 5 | "server_time": 1790966953359.6926, | Configuration field | Sets server_time to 1790966953359.6926,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 6 | "backend": { | Configuration field | Sets backend to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 7 | "version": "0.1.0", | Configuration field | Sets version to "0.1.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 8 | "uptime_s": 0.0, | Configuration field | Sets uptime_s to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 9 | "mode": "MOCK" | Configuration field | Sets mode to "MOCK". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 10 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | "connections": { | Configuration field | Sets connections to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 12 | "backend_ros": { | Configuration field | Sets backend_ros to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 13 | "state": "MOCK", | Configuration field | Sets state to "MOCK",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 14 | "detail": "Mock feed, ROS 2 not used" | Configuration field | Sets detail to "Mock feed, ROS 2 not used". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 15 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 16 | "ros_robot": { | Configuration field | Sets ros_robot to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 17 | "state": "MOCK", | Configuration field | Sets state to "MOCK",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 18 | "detail": "No robot, simulated status only" | Configuration field | Sets detail to "No robot, simulated status only". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 19 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 | "robot": { | Configuration field | Sets robot to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 22 | "link": { | Configuration field | Sets link to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 23 | "state": "MOCK", | Configuration field | Sets state to "MOCK",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 24 | "detail": "No robot, simulated status only" | Configuration field | Sets detail to "No robot, simulated status only". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 25 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 26 | "sdk": "MOCK", | Configuration field | Sets sdk to "MOCK",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 27 | "sdk_detail": "Booster SDK not used in mock mode", | Configuration field | Sets sdk_detail to "Booster SDK not used in mock mode",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 28 | "application_state": "ACTIVE", | Configuration field | Sets application_state to "ACTIVE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 29 | "robot_mode": "PREPARE", | Configuration field | Sets robot_mode to "PREPARE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 30 | "execution": "DRY_RUN", | Configuration field | Sets execution to "DRY_RUN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 31 | "uptime_s": null | Configuration field | Sets uptime_s to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 32 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 33 | "bridge": { | Configuration field | Sets bridge to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 34 | "initialized": true, | Configuration field | Sets initialized to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 35 | "execution_enabled": false, | Configuration field | Sets execution_enabled to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 36 | "application_state": "ACTIVE", | Configuration field | Sets application_state to "ACTIVE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 37 | "backend_name": "MOCK-dashboard-feed", | Configuration field | Sets backend_name to "MOCK-dashboard-feed",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 38 | "operation_count": 0, | Configuration field | Sets operation_count to 0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 39 | "error": null, | Configuration field | Sets error to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 40 | "freshness": { | Configuration field | Sets freshness to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 41 | "received": true, | Configuration field | Sets received to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 42 | "last_update": 1790966953352.2983, | Configuration field | Sets last_update to 1790966953352.2983,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 43 | "age_ms": 7, | Configuration field | Sets age_ms to 7,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 44 | "stale": false, | Configuration field | Sets stale to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 45 | "stale_after_ms": 2000 | Configuration field | Sets stale_after_ms to 2000. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 46 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 47 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 48 | "teleop": { | Configuration field | Sets teleop to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 49 | "state": "IDLE", | Configuration field | Sets state to "IDLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 50 | "valid": false, | Configuration field | Sets valid to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 51 | "deadman": false, | Configuration field | Sets deadman to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 52 | "execute_requested": false, | Configuration field | Sets execute_requested to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 53 | "watchdog_ok": false, | Configuration field | Sets watchdog_ok to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 54 | "limits_ok": true, | Configuration field | Sets limits_ok to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 55 | "finite": true, | Configuration field | Sets finite to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 56 | "stop_required": true, | Configuration field | Sets stop_required to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 57 | "dry_run_only": true, | Configuration field | Sets dry_run_only to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 58 | "command": { | Configuration field | Sets command to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 59 | "vx": 0.0, | Configuration field | Sets vx to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 60 | "vy": 0.0, | Configuration field | Sets vy to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 61 | "vyaw": 0.0 | Configuration field | Sets vyaw to 0.0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 62 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 63 | "reason": "NO_COMMAND", | Configuration field | Sets reason to "NO_COMMAND",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 64 | "error": null, | Configuration field | Sets error to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 65 | "freshness": { | Configuration field | Sets freshness to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 66 | "received": true, | Configuration field | Sets received to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 67 | "last_update": 1790966953352.2817, | Configuration field | Sets last_update to 1790966953352.2817,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 68 | "age_ms": 7, | Configuration field | Sets age_ms to 7,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 69 | "stale": false, | Configuration field | Sets stale to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 70 | "stale_after_ms": 1000 | Configuration field | Sets stale_after_ms to 1000. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 71 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 72 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 73 | "robot_state": { | Configuration field | Sets robot_state to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 74 | "link": { | Configuration field | Sets link to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 75 | "state": "MOCK", | Configuration field | Sets state to "MOCK",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 76 | "detail": "No robot, simulated status only" | Configuration field | Sets detail to "No robot, simulated status only". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 77 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 78 | "mode": "PREPARE", | Configuration field | Sets mode to "PREPARE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 79 | "mode_code": 1, | Configuration field | Sets mode_code to 1,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 80 | "body_control": "PREPARE", | Configuration field | Sets body_control to "PREPARE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 81 | "body_control_code": 2, | Configuration field | Sets body_control_code to 2,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 82 | "actions": [], | Configuration field | Sets actions to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 83 | "fall_state": "IS_READY", | Configuration field | Sets fall_state to "IS_READY",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 84 | "recovery_available": false, | Configuration field | Sets recovery_available to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 85 | "imu": { | Configuration field | Sets imu to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 86 | "roll": 3.7302505871706853e-06, | Configuration field | Sets roll to 3.7302505871706853e-06,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 87 | "pitch": 3.873722055967989e-06, | Configuration field | Sets pitch to 3.873722055967989e-06,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 88 | "yaw": 0.0, | Configuration field | Sets yaw to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 89 | "gyro": [ | Configuration field | Sets gyro to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 90 | 3.0128940021588712e-06, | Statement / continuation | Contributes 3.0128940021588712e-06, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 91 | 0.0014999988846054817, | Statement / continuation | Contributes 0.0014999988846054817, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 92 | 0.0 | Statement / continuation | Contributes 0.0 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 93 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 94 | "acc": [ | Configuration field | Sets acc to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 95 | 1.4347118492011672e-05, | Statement / continuation | Contributes 1.4347118492011672e-05, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 96 | 0.009999997427002057, | Statement / continuation | Contributes 0.009999997427002057, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 97 | 9.81 | Statement / continuation | Contributes 9.81 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 98 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 99 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 100 | "odometry": { | Configuration field | Sets odometry to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 101 | "x": 0.0, | Configuration field | Sets x to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 102 | "y": 0.0, | Configuration field | Sets y to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 103 | "theta": 0.0 | Configuration field | Sets theta to 0.0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 104 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 105 | "motors": { | Configuration field | Sets motors to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 106 | "count": 31, | Configuration field | Sets count to 31,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 107 | "max_temp_c": 44.0, | Configuration field | Sets max_temp_c to 44.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 108 | "mean_temp_c": 40.8, | Configuration field | Sets mean_temp_c to 40.8,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 109 | "hottest_index": 6, | Configuration field | Sets hottest_index to 6,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 110 | "lost_total": 0 | Configuration field | Sets lost_total to 0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 111 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 112 | "topics": [ | Configuration field | Sets topics to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 113 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 114 | "key": "low_state", | Configuration field | Sets key to "low_state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 115 | "topic": "/low_state", | Configuration field | Sets topic to "/low_state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 116 | "rate_hz": 10.0, | Configuration field | Sets rate_hz to 10.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 117 | "error": null, | Configuration field | Sets error to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 118 | "freshness": { | Configuration field | Sets freshness to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 119 | "received": true, | Configuration field | Sets received to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 120 | "last_update": 1790966953352.3774, | Configuration field | Sets last_update to 1790966953352.3774,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 121 | "age_ms": 7, | Configuration field | Sets age_ms to 7,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 122 | "stale": false, | Configuration field | Sets stale to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 123 | "stale_after_ms": 1000 | Configuration field | Sets stale_after_ms to 1000. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 124 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 125 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 126 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 127 | "key": "robot_states", | Configuration field | Sets key to "robot_states",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 128 | "topic": "/robot_states", | Configuration field | Sets topic to "/robot_states",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 129 | "rate_hz": 10.0, | Configuration field | Sets rate_hz to 10.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 130 | "error": null, | Configuration field | Sets error to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 131 | "freshness": { | Configuration field | Sets freshness to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 132 | "received": true, | Configuration field | Sets received to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 133 | "last_update": 1790966953352.3855, | Configuration field | Sets last_update to 1790966953352.3855,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 134 | "age_ms": 7, | Configuration field | Sets age_ms to 7,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 135 | "stale": false, | Configuration field | Sets stale to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 136 | "stale_after_ms": 3000 | Configuration field | Sets stale_after_ms to 3000. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 137 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 138 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 139 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 140 | "key": "odometer", | Configuration field | Sets key to "odometer",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 141 | "topic": "/odometer_state", | Configuration field | Sets topic to "/odometer_state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 142 | "rate_hz": 10.0, | Configuration field | Sets rate_hz to 10.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 143 | "error": null, | Configuration field | Sets error to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 144 | "freshness": { | Configuration field | Sets freshness to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 145 | "received": true, | Configuration field | Sets received to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 146 | "last_update": 1790966953352.3916, | Configuration field | Sets last_update to 1790966953352.3916,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 147 | "age_ms": 7, | Configuration field | Sets age_ms to 7,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 148 | "stale": false, | Configuration field | Sets stale to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 149 | "stale_after_ms": 1000 | Configuration field | Sets stale_after_ms to 1000. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 150 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 151 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 152 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 153 | "key": "fall_down", | Configuration field | Sets key to "fall_down",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 154 | "topic": "/fall_down", | Configuration field | Sets topic to "/fall_down",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 155 | "rate_hz": 1.0, | Configuration field | Sets rate_hz to 1.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 156 | "error": null, | Configuration field | Sets error to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 157 | "freshness": { | Configuration field | Sets freshness to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 158 | "received": true, | Configuration field | Sets received to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 159 | "last_update": 1790966953351.6401, | Configuration field | Sets last_update to 1790966953351.6401,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 160 | "age_ms": 7, | Configuration field | Sets age_ms to 7,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 161 | "stale": false, | Configuration field | Sets stale to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 162 | "stale_after_ms": 0 | Configuration field | Sets stale_after_ms to 0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 163 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 164 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 165 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 166 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 167 | "capabilities": [ | Configuration field | Sets capabilities to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 168 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 169 | "key": "locomotion", | Configuration field | Sets key to "locomotion",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 170 | "label": "Locomotion", | Configuration field | Sets label to "Locomotion",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 171 | "state": "DRY_RUN", | Configuration field | Sets state to "DRY_RUN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 172 | "detail": "Teleop node, dry-run only" | Configuration field | Sets detail to "Teleop node, dry-run only". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 173 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 174 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 175 | "key": "posture", | Configuration field | Sets key to "posture",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 176 | "label": "Posture", | Configuration field | Sets label to "Posture",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 177 | "state": "UNAVAILABLE", | Configuration field | Sets state to "UNAVAILABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 178 | "detail": "Not exposed by ROS bridge" | Configuration field | Sets detail to "Not exposed by ROS bridge". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 179 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 180 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 181 | "key": "builtin_action", | Configuration field | Sets key to "builtin_action",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 182 | "label": "Built-in actions", | Configuration field | Sets label to "Built-in actions",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 183 | "state": "UNAVAILABLE", | Configuration field | Sets state to "UNAVAILABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 184 | "detail": "Not exposed by ROS bridge" | Configuration field | Sets detail to "Not exposed by ROS bridge". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 185 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 186 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 187 | "key": "head", | Configuration field | Sets key to "head",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 188 | "label": "Head", | Configuration field | Sets label to "Head",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 189 | "state": "UNAVAILABLE", | Configuration field | Sets state to "UNAVAILABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 190 | "detail": "Not exposed by ROS bridge" | Configuration field | Sets detail to "Not exposed by ROS bridge". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 191 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 192 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 193 | "key": "arms", | Configuration field | Sets key to "arms",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 194 | "label": "Arms", | Configuration field | Sets label to "Arms",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 195 | "state": "NOT_CONFIGURED", | Configuration field | Sets state to "NOT_CONFIGURED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 196 | "detail": "Arm state exists in core; not exposed over ROS 2" | Configuration field | Sets detail to "Arm state exists in core; not exposed over ROS 2". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 197 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 198 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 199 | "key": "gripper", | Configuration field | Sets key to "gripper",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 200 | "label": "Gripper", | Configuration field | Sets label to "Gripper",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 201 | "state": "UNAVAILABLE", | Configuration field | Sets state to "UNAVAILABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 202 | "detail": "Not exposed by ROS bridge" | Configuration field | Sets detail to "Not exposed by ROS bridge". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 203 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 204 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 205 | "key": "dexterous_hand", | Configuration field | Sets key to "dexterous_hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 206 | "label": "Dexterous hand", | Configuration field | Sets label to "Dexterous hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 207 | "state": "UNAVAILABLE", | Configuration field | Sets state to "UNAVAILABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 208 | "detail": "Not exposed by ROS bridge" | Configuration field | Sets detail to "Not exposed by ROS bridge". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 209 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 210 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 211 | "key": "perception", | Configuration field | Sets key to "perception",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 212 | "label": "Perception", | Configuration field | Sets label to "Perception",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 213 | "state": "NOT_CONFIGURED", | Configuration field | Sets state to "NOT_CONFIGURED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 214 | "detail": "Module not integrated yet" | Configuration field | Sets detail to "Module not integrated yet". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 215 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 216 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 217 | "key": "navigation", | Configuration field | Sets key to "navigation",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 218 | "label": "Navigation", | Configuration field | Sets label to "Navigation",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 219 | "state": "NOT_CONFIGURED", | Configuration field | Sets state to "NOT_CONFIGURED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 220 | "detail": "Module not integrated yet" | Configuration field | Sets detail to "Module not integrated yet". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 221 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 222 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 223 | "key": "voice", | Configuration field | Sets key to "voice",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 224 | "label": "Voice", | Configuration field | Sets label to "Voice",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 225 | "state": "NOT_CONFIGURED", | Configuration field | Sets state to "NOT_CONFIGURED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 226 | "detail": "Module not integrated yet" | Configuration field | Sets detail to "Module not integrated yet". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 227 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 228 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 229 | "key": "ai", | Configuration field | Sets key to "ai",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 230 | "label": "AI", | Configuration field | Sets label to "AI",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 231 | "state": "NOT_CONFIGURED", | Configuration field | Sets state to "NOT_CONFIGURED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 232 | "detail": "Module not integrated yet" | Configuration field | Sets detail to "Module not integrated yet". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 233 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 234 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 235 | "health": [ | Configuration field | Sets health to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 236 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 237 | "key": "robot", | Configuration field | Sets key to "robot",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 238 | "label": "Robot", | Configuration field | Sets label to "Robot",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 239 | "state": "MOCK", | Configuration field | Sets state to "MOCK",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 240 | "detail": "Simulated robot topics" | Configuration field | Sets detail to "Simulated robot topics". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 241 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 242 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 243 | "key": "ros", | Configuration field | Sets key to "ros",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 244 | "label": "ROS 2", | Configuration field | Sets label to "ROS 2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 245 | "state": "MOCK", | Configuration field | Sets state to "MOCK",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 246 | "detail": "Simulated topics" | Configuration field | Sets detail to "Simulated topics". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 247 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 248 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 249 | "key": "backend", | Configuration field | Sets key to "backend",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 250 | "label": "Backend", | Configuration field | Sets label to "Backend",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 251 | "state": "OK", | Configuration field | Sets state to "OK",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 252 | "detail": "Serving API" | Configuration field | Sets detail to "Serving API". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 253 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 254 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 255 | "key": "network", | Configuration field | Sets key to "network",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 256 | "label": "Network", | Configuration field | Sets label to "Network",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 257 | "state": "MOCK", | Configuration field | Sets state to "MOCK",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 258 | "detail": "Simulated" | Configuration field | Sets detail to "Simulated". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 259 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 260 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 261 | "key": "sensors", | Configuration field | Sets key to "sensors",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 262 | "label": "Sensors", | Configuration field | Sets label to "Sensors",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 263 | "state": "MOCK", | Configuration field | Sets state to "MOCK",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 264 | "detail": "Simulated IMU and joints" | Configuration field | Sets detail to "Simulated IMU and joints". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 265 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 266 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 267 | "key": "perception", | Configuration field | Sets key to "perception",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 268 | "label": "Perception", | Configuration field | Sets label to "Perception",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 269 | "state": "NOT_CONFIGURED", | Configuration field | Sets state to "NOT_CONFIGURED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 270 | "detail": "Not integrated yet" | Configuration field | Sets detail to "Not integrated yet". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 271 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 272 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 273 | "key": "navigation", | Configuration field | Sets key to "navigation",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 274 | "label": "Navigation", | Configuration field | Sets label to "Navigation",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 275 | "state": "NOT_CONFIGURED", | Configuration field | Sets state to "NOT_CONFIGURED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 276 | "detail": "Not integrated yet" | Configuration field | Sets detail to "Not integrated yet". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 277 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 278 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 279 | "key": "ai", | Configuration field | Sets key to "ai",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 280 | "label": "AI", | Configuration field | Sets label to "AI",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 281 | "state": "NOT_CONFIGURED", | Configuration field | Sets state to "NOT_CONFIGURED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 282 | "detail": "Not integrated yet" | Configuration field | Sets detail to "Not integrated yet". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 283 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 284 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 285 | "alerts": [ | Configuration field | Sets alerts to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 286 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 287 | "severity": "INFO", | Configuration field | Sets severity to "INFO",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 288 | "subsystem": "dashboard", | Configuration field | Sets subsystem to "dashboard",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 289 | "message": "Mock mode: all robot data is simulated" | Configuration field | Sets message to "Mock mode: all robot data is simulated". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 290 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 291 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 292 | "limits": { | Configuration field | Sets limits to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 293 | "vx_max": 2.0, | Configuration field | Sets vx_max to 2.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 294 | "vy_max": 0.5, | Configuration field | Sets vy_max to 0.5,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 295 | "vyaw_max": 1.0 | Configuration field | Sets vyaw_max to 1.0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 296 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 297 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-b5aad10e77e374"></a>

#### 10.680 Booster_T2/dashboard/frontend/src/test/fixtures/snapshot_ros_no_data.json

- Package and format — · json · test/development. 284 lines.
- Role snapshot ros no data — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```json
    1  {
    2    "robot_id": "booster_t2",
    3    "schema_version": 2,
    4    "source": "ROS",
    5    "server_time": 1790966953370.3406,
    6    "backend": {
    7      "version": "0.1.0",
    8      "uptime_s": 0.0,
    9      "mode": "ROS"
   10    },
   11    "connections": {
   12      "backend_ros": {
   13        "state": "DISCONNECTED",
   14        "detail": "No booster_t2_ros_bridge publishers found"
   15      },
   16      "ros_robot": {
   17        "state": "DISCONNECTED",
   18        "detail": "No data on /low_state: robot not reachable on this network?"
   19      }
   20    },
   21    "robot": {
   22      "link": {
   23        "state": "DISCONNECTED",
   24        "detail": "No data on /low_state: robot not reachable on this network?"
   25      },
   26      "sdk": "UNKNOWN",
   27      "sdk_detail": "No robot state received",
   28      "application_state": "UNKNOWN",
   29      "robot_mode": null,
   30      "execution": "UNAVAILABLE",
   31      "uptime_s": null
   32    },
   33    "bridge": {
   34      "initialized": null,
   35      "execution_enabled": null,
   36      "application_state": "UNKNOWN",
   37      "backend_name": null,
   38      "operation_count": null,
   39      "error": null,
   40      "freshness": {
   41        "received": false,
   42        "last_update": null,
   43        "age_ms": null,
   44        "stale": true,
   45        "stale_after_ms": 2000
   46      }
   47    },
   48    "teleop": {
   49      "state": "UNAVAILABLE",
   50      "valid": null,
   51      "deadman": null,
   52      "execute_requested": null,
   53      "watchdog_ok": null,
   54      "limits_ok": null,
   55      "finite": null,
   56      "stop_required": null,
   57      "dry_run_only": null,
   58      "command": null,
   59      "reason": null,
   60      "error": null,
   61      "freshness": {
   62        "received": false,
   63        "last_update": null,
   64        "age_ms": null,
   65        "stale": true,
   66        "stale_after_ms": 1000
   67      }
   68    },
   69    "robot_state": {
   70      "link": {
   71        "state": "DISCONNECTED",
   72        "detail": "No data on /low_state: robot not reachable on this network?"
   73      },
   74      "mode": null,
   75      "mode_code": null,
   76      "body_control": null,
   77      "body_control_code": null,
   78      "actions": [],
   79      "fall_state": null,
   80      "recovery_available": null,
   81      "imu": null,
   82      "odometry": null,
   83      "motors": null,
   84      "topics": [
   85        {
   86          "key": "low_state",
   87          "topic": "/low_state",
   88          "rate_hz": null,
   89          "error": null,
   90          "freshness": {
   91            "received": false,
   92            "last_update": null,
   93            "age_ms": null,
   94            "stale": true,
   95            "stale_after_ms": 1000
   96          }
   97        },
   98        {
   99          "key": "robot_states",
  100          "topic": "/robot_states",
  101          "rate_hz": null,
  102          "error": null,
  103          "freshness": {
  104            "received": false,
  105            "last_update": null,
  106            "age_ms": null,
  107            "stale": true,
  108            "stale_after_ms": 3000
  109          }
  110        },
  111        {
  112          "key": "odometer",
  113          "topic": "/odometer_state",
  114          "rate_hz": null,
  115          "error": null,
  116          "freshness": {
  117            "received": false,
  118            "last_update": null,
  119            "age_ms": null,
  120            "stale": true,
  121            "stale_after_ms": 1000
  122          }
  123        },
  124        {
  125          "key": "fall_down",
  126          "topic": "/fall_down",
  127          "rate_hz": null,
  128          "error": null,
  129          "freshness": {
  130            "received": false,
  131            "last_update": null,
  132            "age_ms": null,
  133            "stale": true,
  134            "stale_after_ms": 0
  135          }
  136        }
  137      ]
  138    },
  139    "capabilities": [
  140      {
  141        "key": "locomotion",
  142        "label": "Locomotion",
  143        "state": "UNAVAILABLE",
  144        "detail": "No capability data received"
  145      },
  146      {
  147        "key": "posture",
  148        "label": "Posture",
  149        "state": "UNAVAILABLE",
  150        "detail": "No capability data received"
  151      },
  152      {
  153        "key": "builtin_action",
  154        "label": "Built-in actions",
  155        "state": "UNAVAILABLE",
  156        "detail": "No capability data received"
  157      },
  158      {
  159        "key": "head",
  160        "label": "Head",
  161        "state": "UNAVAILABLE",
  162        "detail": "No capability data received"
  163      },
  164      {
  165        "key": "arms",
  166        "label": "Arms",
  167        "state": "NOT_CONFIGURED",
  168        "detail": "Arm state exists in core; not exposed over ROS 2"
  169      },
  170      {
  171        "key": "gripper",
  172        "label": "Gripper",
  173        "state": "UNAVAILABLE",
  174        "detail": "No capability data received"
  175      },
  176      {
  177        "key": "dexterous_hand",
  178        "label": "Dexterous hand",
  179        "state": "UNAVAILABLE",
  180        "detail": "No capability data received"
  181      },
  182      {
  183        "key": "perception",
  184        "label": "Perception",
  185        "state": "NOT_CONFIGURED",
  186        "detail": "Module not integrated yet"
  187      },
  188      {
  189        "key": "navigation",
  190        "label": "Navigation",
  191        "state": "NOT_CONFIGURED",
  192        "detail": "Module not integrated yet"
  193      },
  194      {
  195        "key": "voice",
  196        "label": "Voice",
  197        "state": "NOT_CONFIGURED",
  198        "detail": "Module not integrated yet"
  199      },
  200      {
  201        "key": "ai",
  202        "label": "AI",
  203        "state": "NOT_CONFIGURED",
  204        "detail": "Module not integrated yet"
  205      }
  206    ],
  207    "health": [
  208      {
  209        "key": "robot",
  210        "label": "Robot",
  211        "state": "OFFLINE",
  212        "detail": "No data on /low_state: robot not reachable on this network?"
  213      },
  214      {
  215        "key": "ros",
  216        "label": "ROS 2",
  217        "state": "OFFLINE",
  218        "detail": "No booster_t2_ros_bridge publishers found"
  219      },
  220      {
  221        "key": "backend",
  222        "label": "Backend",
  223        "state": "OK",
  224        "detail": "Serving API"
  225      },
  226      {
  227        "key": "network",
  228        "label": "Network",
  229        "state": "OFFLINE",
  230        "detail": "No robot DDS traffic on this network"
  231      },
  232      {
  233        "key": "sensors",
  234        "label": "Sensors",
  235        "state": "OFFLINE",
  236        "detail": "No /low_state"
  237      },
  238      {
  239        "key": "perception",
  240        "label": "Perception",
  241        "state": "NOT_CONFIGURED",
  242        "detail": "Not integrated yet"
  243      },
  244      {
  245        "key": "navigation",
  246        "label": "Navigation",
  247        "state": "NOT_CONFIGURED",
  248        "detail": "Not integrated yet"
  249      },
  250      {
  251        "key": "ai",
  252        "label": "AI",
  253        "state": "NOT_CONFIGURED",
  254        "detail": "Not integrated yet"
  255      }
  256    ],
  257    "alerts": [
  258      {
  259        "severity": "WARN",
  260        "subsystem": "ros",
  261        "message": "No booster_t2_ros_bridge publishers found"
  262      },
  263      {
  264        "severity": "WARN",
  265        "subsystem": "ros",
  266        "message": "No bridge status received"
  267      },
  268      {
  269        "severity": "WARN",
  270        "subsystem": "ros",
  271        "message": "No teleop status received"
  272      },
  273      {
  274        "severity": "WARN",
  275        "subsystem": "robot",
  276        "message": "No data on /low_state: robot not reachable on this network?"
  277      }
  278    ],
  279    "limits": {
  280      "vx_max": 2.0,
  281      "vy_max": 0.5,
  282      "vyaw_max": 1.0
  283    }
  284  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 2 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3 | "schema_version": 2, | Configuration field | Sets schema_version to 2,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 4 | "source": "ROS", | Configuration field | Sets source to "ROS",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 5 | "server_time": 1790966953370.3406, | Configuration field | Sets server_time to 1790966953370.3406,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 6 | "backend": { | Configuration field | Sets backend to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 7 | "version": "0.1.0", | Configuration field | Sets version to "0.1.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 8 | "uptime_s": 0.0, | Configuration field | Sets uptime_s to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 9 | "mode": "ROS" | Configuration field | Sets mode to "ROS". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 10 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | "connections": { | Configuration field | Sets connections to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 12 | "backend_ros": { | Configuration field | Sets backend_ros to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 13 | "state": "DISCONNECTED", | Configuration field | Sets state to "DISCONNECTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 14 | "detail": "No booster_t2_ros_bridge publishers found" | Configuration field | Sets detail to "No booster_t2_ros_bridge publishers found". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 15 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 16 | "ros_robot": { | Configuration field | Sets ros_robot to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 17 | "state": "DISCONNECTED", | Configuration field | Sets state to "DISCONNECTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 18 | "detail": "No data on /low_state: robot not reachable on this network?" | Configuration field | Sets detail to "No data on /low_state: robot not reachable on this network?". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 19 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 | "robot": { | Configuration field | Sets robot to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 22 | "link": { | Configuration field | Sets link to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 23 | "state": "DISCONNECTED", | Configuration field | Sets state to "DISCONNECTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 24 | "detail": "No data on /low_state: robot not reachable on this network?" | Configuration field | Sets detail to "No data on /low_state: robot not reachable on this network?". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 25 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 26 | "sdk": "UNKNOWN", | Configuration field | Sets sdk to "UNKNOWN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 27 | "sdk_detail": "No robot state received", | Configuration field | Sets sdk_detail to "No robot state received",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 28 | "application_state": "UNKNOWN", | Configuration field | Sets application_state to "UNKNOWN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 29 | "robot_mode": null, | Configuration field | Sets robot_mode to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 30 | "execution": "UNAVAILABLE", | Configuration field | Sets execution to "UNAVAILABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 31 | "uptime_s": null | Configuration field | Sets uptime_s to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 32 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 33 | "bridge": { | Configuration field | Sets bridge to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 34 | "initialized": null, | Configuration field | Sets initialized to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 35 | "execution_enabled": null, | Configuration field | Sets execution_enabled to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 36 | "application_state": "UNKNOWN", | Configuration field | Sets application_state to "UNKNOWN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 37 | "backend_name": null, | Configuration field | Sets backend_name to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 38 | "operation_count": null, | Configuration field | Sets operation_count to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 39 | "error": null, | Configuration field | Sets error to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 40 | "freshness": { | Configuration field | Sets freshness to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 41 | "received": false, | Configuration field | Sets received to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 42 | "last_update": null, | Configuration field | Sets last_update to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 43 | "age_ms": null, | Configuration field | Sets age_ms to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 44 | "stale": true, | Configuration field | Sets stale to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 45 | "stale_after_ms": 2000 | Configuration field | Sets stale_after_ms to 2000. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 46 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 47 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 48 | "teleop": { | Configuration field | Sets teleop to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 49 | "state": "UNAVAILABLE", | Configuration field | Sets state to "UNAVAILABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 50 | "valid": null, | Configuration field | Sets valid to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 51 | "deadman": null, | Configuration field | Sets deadman to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 52 | "execute_requested": null, | Configuration field | Sets execute_requested to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 53 | "watchdog_ok": null, | Configuration field | Sets watchdog_ok to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 54 | "limits_ok": null, | Configuration field | Sets limits_ok to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 55 | "finite": null, | Configuration field | Sets finite to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 56 | "stop_required": null, | Configuration field | Sets stop_required to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 57 | "dry_run_only": null, | Configuration field | Sets dry_run_only to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 58 | "command": null, | Configuration field | Sets command to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 59 | "reason": null, | Configuration field | Sets reason to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 60 | "error": null, | Configuration field | Sets error to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 61 | "freshness": { | Configuration field | Sets freshness to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 62 | "received": false, | Configuration field | Sets received to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 63 | "last_update": null, | Configuration field | Sets last_update to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 64 | "age_ms": null, | Configuration field | Sets age_ms to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 65 | "stale": true, | Configuration field | Sets stale to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 66 | "stale_after_ms": 1000 | Configuration field | Sets stale_after_ms to 1000. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 67 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 68 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 69 | "robot_state": { | Configuration field | Sets robot_state to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 70 | "link": { | Configuration field | Sets link to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 71 | "state": "DISCONNECTED", | Configuration field | Sets state to "DISCONNECTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 72 | "detail": "No data on /low_state: robot not reachable on this network?" | Configuration field | Sets detail to "No data on /low_state: robot not reachable on this network?". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 73 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 74 | "mode": null, | Configuration field | Sets mode to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 75 | "mode_code": null, | Configuration field | Sets mode_code to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 76 | "body_control": null, | Configuration field | Sets body_control to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 77 | "body_control_code": null, | Configuration field | Sets body_control_code to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 78 | "actions": [], | Configuration field | Sets actions to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 79 | "fall_state": null, | Configuration field | Sets fall_state to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 80 | "recovery_available": null, | Configuration field | Sets recovery_available to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 81 | "imu": null, | Configuration field | Sets imu to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 82 | "odometry": null, | Configuration field | Sets odometry to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 83 | "motors": null, | Configuration field | Sets motors to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 84 | "topics": [ | Configuration field | Sets topics to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 85 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 86 | "key": "low_state", | Configuration field | Sets key to "low_state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 87 | "topic": "/low_state", | Configuration field | Sets topic to "/low_state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 88 | "rate_hz": null, | Configuration field | Sets rate_hz to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 89 | "error": null, | Configuration field | Sets error to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 90 | "freshness": { | Configuration field | Sets freshness to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 91 | "received": false, | Configuration field | Sets received to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 92 | "last_update": null, | Configuration field | Sets last_update to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 93 | "age_ms": null, | Configuration field | Sets age_ms to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 94 | "stale": true, | Configuration field | Sets stale to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 95 | "stale_after_ms": 1000 | Configuration field | Sets stale_after_ms to 1000. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 96 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 97 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 98 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 99 | "key": "robot_states", | Configuration field | Sets key to "robot_states",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 100 | "topic": "/robot_states", | Configuration field | Sets topic to "/robot_states",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 101 | "rate_hz": null, | Configuration field | Sets rate_hz to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 102 | "error": null, | Configuration field | Sets error to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 103 | "freshness": { | Configuration field | Sets freshness to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 104 | "received": false, | Configuration field | Sets received to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 105 | "last_update": null, | Configuration field | Sets last_update to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 106 | "age_ms": null, | Configuration field | Sets age_ms to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 107 | "stale": true, | Configuration field | Sets stale to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 108 | "stale_after_ms": 3000 | Configuration field | Sets stale_after_ms to 3000. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 109 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 110 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 111 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 112 | "key": "odometer", | Configuration field | Sets key to "odometer",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 113 | "topic": "/odometer_state", | Configuration field | Sets topic to "/odometer_state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 114 | "rate_hz": null, | Configuration field | Sets rate_hz to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 115 | "error": null, | Configuration field | Sets error to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 116 | "freshness": { | Configuration field | Sets freshness to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 117 | "received": false, | Configuration field | Sets received to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 118 | "last_update": null, | Configuration field | Sets last_update to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 119 | "age_ms": null, | Configuration field | Sets age_ms to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 120 | "stale": true, | Configuration field | Sets stale to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 121 | "stale_after_ms": 1000 | Configuration field | Sets stale_after_ms to 1000. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 122 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 123 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 124 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 125 | "key": "fall_down", | Configuration field | Sets key to "fall_down",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 126 | "topic": "/fall_down", | Configuration field | Sets topic to "/fall_down",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 127 | "rate_hz": null, | Configuration field | Sets rate_hz to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 128 | "error": null, | Configuration field | Sets error to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 129 | "freshness": { | Configuration field | Sets freshness to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 130 | "received": false, | Configuration field | Sets received to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 131 | "last_update": null, | Configuration field | Sets last_update to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 132 | "age_ms": null, | Configuration field | Sets age_ms to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 133 | "stale": true, | Configuration field | Sets stale to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 134 | "stale_after_ms": 0 | Configuration field | Sets stale_after_ms to 0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 135 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 136 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 137 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 138 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 139 | "capabilities": [ | Configuration field | Sets capabilities to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 140 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 141 | "key": "locomotion", | Configuration field | Sets key to "locomotion",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 142 | "label": "Locomotion", | Configuration field | Sets label to "Locomotion",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 143 | "state": "UNAVAILABLE", | Configuration field | Sets state to "UNAVAILABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 144 | "detail": "No capability data received" | Configuration field | Sets detail to "No capability data received". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 145 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 146 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 147 | "key": "posture", | Configuration field | Sets key to "posture",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 148 | "label": "Posture", | Configuration field | Sets label to "Posture",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 149 | "state": "UNAVAILABLE", | Configuration field | Sets state to "UNAVAILABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 150 | "detail": "No capability data received" | Configuration field | Sets detail to "No capability data received". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 151 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 152 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 153 | "key": "builtin_action", | Configuration field | Sets key to "builtin_action",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 154 | "label": "Built-in actions", | Configuration field | Sets label to "Built-in actions",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 155 | "state": "UNAVAILABLE", | Configuration field | Sets state to "UNAVAILABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 156 | "detail": "No capability data received" | Configuration field | Sets detail to "No capability data received". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 157 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 158 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 159 | "key": "head", | Configuration field | Sets key to "head",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 160 | "label": "Head", | Configuration field | Sets label to "Head",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 161 | "state": "UNAVAILABLE", | Configuration field | Sets state to "UNAVAILABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 162 | "detail": "No capability data received" | Configuration field | Sets detail to "No capability data received". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 163 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 164 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 165 | "key": "arms", | Configuration field | Sets key to "arms",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 166 | "label": "Arms", | Configuration field | Sets label to "Arms",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 167 | "state": "NOT_CONFIGURED", | Configuration field | Sets state to "NOT_CONFIGURED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 168 | "detail": "Arm state exists in core; not exposed over ROS 2" | Configuration field | Sets detail to "Arm state exists in core; not exposed over ROS 2". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 169 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 170 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 171 | "key": "gripper", | Configuration field | Sets key to "gripper",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 172 | "label": "Gripper", | Configuration field | Sets label to "Gripper",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 173 | "state": "UNAVAILABLE", | Configuration field | Sets state to "UNAVAILABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 174 | "detail": "No capability data received" | Configuration field | Sets detail to "No capability data received". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 175 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 176 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 177 | "key": "dexterous_hand", | Configuration field | Sets key to "dexterous_hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 178 | "label": "Dexterous hand", | Configuration field | Sets label to "Dexterous hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 179 | "state": "UNAVAILABLE", | Configuration field | Sets state to "UNAVAILABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 180 | "detail": "No capability data received" | Configuration field | Sets detail to "No capability data received". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 181 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 182 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 183 | "key": "perception", | Configuration field | Sets key to "perception",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 184 | "label": "Perception", | Configuration field | Sets label to "Perception",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 185 | "state": "NOT_CONFIGURED", | Configuration field | Sets state to "NOT_CONFIGURED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 186 | "detail": "Module not integrated yet" | Configuration field | Sets detail to "Module not integrated yet". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 187 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 188 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 189 | "key": "navigation", | Configuration field | Sets key to "navigation",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 190 | "label": "Navigation", | Configuration field | Sets label to "Navigation",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 191 | "state": "NOT_CONFIGURED", | Configuration field | Sets state to "NOT_CONFIGURED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 192 | "detail": "Module not integrated yet" | Configuration field | Sets detail to "Module not integrated yet". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 193 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 194 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 195 | "key": "voice", | Configuration field | Sets key to "voice",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 196 | "label": "Voice", | Configuration field | Sets label to "Voice",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 197 | "state": "NOT_CONFIGURED", | Configuration field | Sets state to "NOT_CONFIGURED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 198 | "detail": "Module not integrated yet" | Configuration field | Sets detail to "Module not integrated yet". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 199 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 200 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 201 | "key": "ai", | Configuration field | Sets key to "ai",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 202 | "label": "AI", | Configuration field | Sets label to "AI",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 203 | "state": "NOT_CONFIGURED", | Configuration field | Sets state to "NOT_CONFIGURED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 204 | "detail": "Module not integrated yet" | Configuration field | Sets detail to "Module not integrated yet". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 205 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 206 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 207 | "health": [ | Configuration field | Sets health to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 208 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 209 | "key": "robot", | Configuration field | Sets key to "robot",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 210 | "label": "Robot", | Configuration field | Sets label to "Robot",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 211 | "state": "OFFLINE", | Configuration field | Sets state to "OFFLINE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 212 | "detail": "No data on /low_state: robot not reachable on this network?" | Configuration field | Sets detail to "No data on /low_state: robot not reachable on this network?". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 213 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 214 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 215 | "key": "ros", | Configuration field | Sets key to "ros",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 216 | "label": "ROS 2", | Configuration field | Sets label to "ROS 2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 217 | "state": "OFFLINE", | Configuration field | Sets state to "OFFLINE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 218 | "detail": "No booster_t2_ros_bridge publishers found" | Configuration field | Sets detail to "No booster_t2_ros_bridge publishers found". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 219 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 220 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 221 | "key": "backend", | Configuration field | Sets key to "backend",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 222 | "label": "Backend", | Configuration field | Sets label to "Backend",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 223 | "state": "OK", | Configuration field | Sets state to "OK",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 224 | "detail": "Serving API" | Configuration field | Sets detail to "Serving API". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 225 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 226 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 227 | "key": "network", | Configuration field | Sets key to "network",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 228 | "label": "Network", | Configuration field | Sets label to "Network",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 229 | "state": "OFFLINE", | Configuration field | Sets state to "OFFLINE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 230 | "detail": "No robot DDS traffic on this network" | Configuration field | Sets detail to "No robot DDS traffic on this network". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 231 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 232 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 233 | "key": "sensors", | Configuration field | Sets key to "sensors",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 234 | "label": "Sensors", | Configuration field | Sets label to "Sensors",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 235 | "state": "OFFLINE", | Configuration field | Sets state to "OFFLINE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 236 | "detail": "No /low_state" | Configuration field | Sets detail to "No /low_state". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 237 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 238 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 239 | "key": "perception", | Configuration field | Sets key to "perception",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 240 | "label": "Perception", | Configuration field | Sets label to "Perception",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 241 | "state": "NOT_CONFIGURED", | Configuration field | Sets state to "NOT_CONFIGURED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 242 | "detail": "Not integrated yet" | Configuration field | Sets detail to "Not integrated yet". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 243 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 244 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 245 | "key": "navigation", | Configuration field | Sets key to "navigation",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 246 | "label": "Navigation", | Configuration field | Sets label to "Navigation",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 247 | "state": "NOT_CONFIGURED", | Configuration field | Sets state to "NOT_CONFIGURED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 248 | "detail": "Not integrated yet" | Configuration field | Sets detail to "Not integrated yet". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 249 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 250 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 251 | "key": "ai", | Configuration field | Sets key to "ai",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 252 | "label": "AI", | Configuration field | Sets label to "AI",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 253 | "state": "NOT_CONFIGURED", | Configuration field | Sets state to "NOT_CONFIGURED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 254 | "detail": "Not integrated yet" | Configuration field | Sets detail to "Not integrated yet". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 255 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 256 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 257 | "alerts": [ | Configuration field | Sets alerts to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 258 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 259 | "severity": "WARN", | Configuration field | Sets severity to "WARN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 260 | "subsystem": "ros", | Configuration field | Sets subsystem to "ros",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 261 | "message": "No booster_t2_ros_bridge publishers found" | Configuration field | Sets message to "No booster_t2_ros_bridge publishers found". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 262 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 263 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 264 | "severity": "WARN", | Configuration field | Sets severity to "WARN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 265 | "subsystem": "ros", | Configuration field | Sets subsystem to "ros",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 266 | "message": "No bridge status received" | Configuration field | Sets message to "No bridge status received". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 267 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 268 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 269 | "severity": "WARN", | Configuration field | Sets severity to "WARN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 270 | "subsystem": "ros", | Configuration field | Sets subsystem to "ros",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 271 | "message": "No teleop status received" | Configuration field | Sets message to "No teleop status received". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 272 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 273 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 274 | "severity": "WARN", | Configuration field | Sets severity to "WARN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 275 | "subsystem": "robot", | Configuration field | Sets subsystem to "robot",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 276 | "message": "No data on /low_state: robot not reachable on this network?" | Configuration field | Sets message to "No data on /low_state: robot not reachable on this network?". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 277 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 278 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 279 | "limits": { | Configuration field | Sets limits to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 280 | "vx_max": 2.0, | Configuration field | Sets vx_max to 2.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 281 | "vy_max": 0.5, | Configuration field | Sets vy_max to 0.5,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 282 | "vyaw_max": 1.0 | Configuration field | Sets vyaw_max to 1.0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 283 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 284 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-5b1c2b0372c667"></a>

#### 10.681 Booster_T2/dashboard/frontend/src/test/fixtures/snapshot_ros_robot.json

- Package and format — · json · test/development. 298 lines.
- Role snapshot ros robot — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```json
    1  {
    2    "robot_id": "booster_t2",
    3    "schema_version": 2,
    4    "source": "ROS",
    5    "server_time": 1790966953381.613,
    6    "backend": {
    7      "version": "0.1.0",
    8      "uptime_s": 0.0,
    9      "mode": "ROS"
   10    },
   11    "connections": {
   12      "backend_ros": {
   13        "state": "CONNECTED",
   14        "detail": "test"
   15      },
   16      "ros_robot": {
   17        "state": "CONNECTED",
   18        "detail": "Receiving /low_state at 498 Hz"
   19      }
   20    },
   21    "robot": {
   22      "link": {
   23        "state": "CONNECTED",
   24        "detail": "Receiving /low_state at 498 Hz"
   25      },
   26      "sdk": "OK",
   27      "sdk_detail": "Robot SDK publishing state on DDS",
   28      "application_state": "UNKNOWN",
   29      "robot_mode": "WALKING",
   30      "execution": "UNAVAILABLE",
   31      "uptime_s": null
   32    },
   33    "bridge": {
   34      "initialized": null,
   35      "execution_enabled": null,
   36      "application_state": "UNKNOWN",
   37      "backend_name": null,
   38      "operation_count": null,
   39      "error": null,
   40      "freshness": {
   41        "received": false,
   42        "last_update": null,
   43        "age_ms": null,
   44        "stale": true,
   45        "stale_after_ms": 2000
   46      }
   47    },
   48    "teleop": {
   49      "state": "UNAVAILABLE",
   50      "valid": null,
   51      "deadman": null,
   52      "execute_requested": null,
   53      "watchdog_ok": null,
   54      "limits_ok": null,
   55      "finite": null,
   56      "stop_required": null,
   57      "dry_run_only": null,
   58      "command": null,
   59      "reason": null,
   60      "error": null,
   61      "freshness": {
   62        "received": false,
   63        "last_update": null,
   64        "age_ms": null,
   65        "stale": true,
   66        "stale_after_ms": 1000
   67      }
   68    },
   69    "robot_state": {
   70      "link": {
   71        "state": "CONNECTED",
   72        "detail": "Receiving /low_state at 498 Hz"
   73      },
   74      "mode": "WALKING",
   75      "mode_code": 2,
   76      "body_control": "HUMANLIKE_GAIT",
   77      "body_control_code": 3,
   78      "actions": [],
   79      "fall_state": "IS_READY",
   80      "recovery_available": false,
   81      "imu": {
   82        "roll": 0.1,
   83        "pitch": -0.2,
   84        "yaw": null,
   85        "gyro": [
   86          0.0,
   87          0.0,
   88          0.0
   89        ],
   90        "acc": [
   91          0.0,
   92          0.0,
   93          9.8
   94        ]
   95      },
   96      "odometry": {
   97        "x": 0.5,
   98        "y": 0.1,
   99        "theta": 0.2
  100      },
  101      "motors": {
  102        "count": 3,
  103        "max_temp_c": 45.0,
  104        "mean_temp_c": 42.0,
  105        "hottest_index": 1,
  106        "lost_total": 3
  107      },
  108      "topics": [
  109        {
  110          "key": "low_state",
  111          "topic": "/low_state",
  112          "rate_hz": 498.0,
  113          "error": null,
  114          "freshness": {
  115            "received": true,
  116            "last_update": 1790966953377.9573,
  117            "age_ms": 3,
  118            "stale": false,
  119            "stale_after_ms": 1000
  120          }
  121        },
  122        {
  123          "key": "robot_states",
  124          "topic": "/robot_states",
  125          "rate_hz": null,
  126          "error": null,
  127          "freshness": {
  128            "received": true,
  129            "last_update": 1790966953377.9688,
  130            "age_ms": 3,
  131            "stale": false,
  132            "stale_after_ms": 3000
  133          }
  134        },
  135        {
  136          "key": "odometer",
  137          "topic": "/odometer_state",
  138          "rate_hz": null,
  139          "error": null,
  140          "freshness": {
  141            "received": true,
  142            "last_update": 1790966953377.975,
  143            "age_ms": 3,
  144            "stale": false,
  145            "stale_after_ms": 1000
  146          }
  147        },
  148        {
  149          "key": "fall_down",
  150          "topic": "/fall_down",
  151          "rate_hz": null,
  152          "error": null,
  153          "freshness": {
  154            "received": true,
  155            "last_update": 1790966953377.9797,
  156            "age_ms": 3,
  157            "stale": false,
  158            "stale_after_ms": 0
  159          }
  160        }
  161      ]
  162    },
  163    "capabilities": [
  164      {
  165        "key": "locomotion",
  166        "label": "Locomotion",
  167        "state": "UNAVAILABLE",
  168        "detail": "No capability data received"
  169      },
  170      {
  171        "key": "posture",
  172        "label": "Posture",
  173        "state": "UNAVAILABLE",
  174        "detail": "No capability data received"
  175      },
  176      {
  177        "key": "builtin_action",
  178        "label": "Built-in actions",
  179        "state": "UNAVAILABLE",
  180        "detail": "No capability data received"
  181      },
  182      {
  183        "key": "head",
  184        "label": "Head",
  185        "state": "UNAVAILABLE",
  186        "detail": "No capability data received"
  187      },
  188      {
  189        "key": "arms",
  190        "label": "Arms",
  191        "state": "NOT_CONFIGURED",
  192        "detail": "Arm state exists in core; not exposed over ROS 2"
  193      },
  194      {
  195        "key": "gripper",
  196        "label": "Gripper",
  197        "state": "UNAVAILABLE",
  198        "detail": "No capability data received"
  199      },
  200      {
  201        "key": "dexterous_hand",
  202        "label": "Dexterous hand",
  203        "state": "UNAVAILABLE",
  204        "detail": "No capability data received"
  205      },
  206      {
  207        "key": "perception",
  208        "label": "Perception",
  209        "state": "NOT_CONFIGURED",
  210        "detail": "Module not integrated yet"
  211      },
  212      {
  213        "key": "navigation",
  214        "label": "Navigation",
  215        "state": "NOT_CONFIGURED",
  216        "detail": "Module not integrated yet"
  217      },
  218      {
  219        "key": "voice",
  220        "label": "Voice",
  221        "state": "NOT_CONFIGURED",
  222        "detail": "Module not integrated yet"
  223      },
  224      {
  225        "key": "ai",
  226        "label": "AI",
  227        "state": "NOT_CONFIGURED",
  228        "detail": "Module not integrated yet"
  229      }
  230    ],
  231    "health": [
  232      {
  233        "key": "robot",
  234        "label": "Robot",
  235        "state": "OK",
  236        "detail": "Receiving /low_state at 498 Hz"
  237      },
  238      {
  239        "key": "ros",
  240        "label": "ROS 2",
  241        "state": "DEGRADED",
  242        "detail": "bridge: no data; teleop: no data"
  243      },
  244      {
  245        "key": "backend",
  246        "label": "Backend",
  247        "state": "OK",
  248        "detail": "Serving API"
  249      },
  250      {
  251        "key": "network",
  252        "label": "Network",
  253        "state": "OK",
  254        "detail": "Robot DDS traffic received"
  255      },
  256      {
  257        "key": "sensors",
  258        "label": "Sensors",
  259        "state": "OK",
  260        "detail": "IMU + 3 joints via /low_state"
  261      },
  262      {
  263        "key": "perception",
  264        "label": "Perception",
  265        "state": "NOT_CONFIGURED",
  266        "detail": "Not integrated yet"
  267      },
  268      {
  269        "key": "navigation",
  270        "label": "Navigation",
  271        "state": "NOT_CONFIGURED",
  272        "detail": "Not integrated yet"
  273      },
  274      {
  275        "key": "ai",
  276        "label": "AI",
  277        "state": "NOT_CONFIGURED",
  278        "detail": "Not integrated yet"
  279      }
  280    ],
  281    "alerts": [
  282      {
  283        "severity": "WARN",
  284        "subsystem": "ros",
  285        "message": "No bridge status received"
  286      },
  287      {
  288        "severity": "WARN",
  289        "subsystem": "ros",
  290        "message": "No teleop status received"
  291      }
  292    ],
  293    "limits": {
  294      "vx_max": 2.0,
  295      "vy_max": 0.5,
  296      "vyaw_max": 1.0
  297    }
  298  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 2 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3 | "schema_version": 2, | Configuration field | Sets schema_version to 2,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 4 | "source": "ROS", | Configuration field | Sets source to "ROS",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 5 | "server_time": 1790966953381.613, | Configuration field | Sets server_time to 1790966953381.613,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 6 | "backend": { | Configuration field | Sets backend to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 7 | "version": "0.1.0", | Configuration field | Sets version to "0.1.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 8 | "uptime_s": 0.0, | Configuration field | Sets uptime_s to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 9 | "mode": "ROS" | Configuration field | Sets mode to "ROS". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 10 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | "connections": { | Configuration field | Sets connections to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 12 | "backend_ros": { | Configuration field | Sets backend_ros to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 13 | "state": "CONNECTED", | Configuration field | Sets state to "CONNECTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 14 | "detail": "test" | Configuration field | Sets detail to "test". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 15 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 16 | "ros_robot": { | Configuration field | Sets ros_robot to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 17 | "state": "CONNECTED", | Configuration field | Sets state to "CONNECTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 18 | "detail": "Receiving /low_state at 498 Hz" | Configuration field | Sets detail to "Receiving /low_state at 498 Hz". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 19 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 | "robot": { | Configuration field | Sets robot to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 22 | "link": { | Configuration field | Sets link to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 23 | "state": "CONNECTED", | Configuration field | Sets state to "CONNECTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 24 | "detail": "Receiving /low_state at 498 Hz" | Configuration field | Sets detail to "Receiving /low_state at 498 Hz". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 25 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 26 | "sdk": "OK", | Configuration field | Sets sdk to "OK",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 27 | "sdk_detail": "Robot SDK publishing state on DDS", | Configuration field | Sets sdk_detail to "Robot SDK publishing state on DDS",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 28 | "application_state": "UNKNOWN", | Configuration field | Sets application_state to "UNKNOWN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 29 | "robot_mode": "WALKING", | Configuration field | Sets robot_mode to "WALKING",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 30 | "execution": "UNAVAILABLE", | Configuration field | Sets execution to "UNAVAILABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 31 | "uptime_s": null | Configuration field | Sets uptime_s to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 32 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 33 | "bridge": { | Configuration field | Sets bridge to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 34 | "initialized": null, | Configuration field | Sets initialized to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 35 | "execution_enabled": null, | Configuration field | Sets execution_enabled to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 36 | "application_state": "UNKNOWN", | Configuration field | Sets application_state to "UNKNOWN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 37 | "backend_name": null, | Configuration field | Sets backend_name to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 38 | "operation_count": null, | Configuration field | Sets operation_count to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 39 | "error": null, | Configuration field | Sets error to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 40 | "freshness": { | Configuration field | Sets freshness to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 41 | "received": false, | Configuration field | Sets received to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 42 | "last_update": null, | Configuration field | Sets last_update to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 43 | "age_ms": null, | Configuration field | Sets age_ms to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 44 | "stale": true, | Configuration field | Sets stale to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 45 | "stale_after_ms": 2000 | Configuration field | Sets stale_after_ms to 2000. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 46 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 47 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 48 | "teleop": { | Configuration field | Sets teleop to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 49 | "state": "UNAVAILABLE", | Configuration field | Sets state to "UNAVAILABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 50 | "valid": null, | Configuration field | Sets valid to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 51 | "deadman": null, | Configuration field | Sets deadman to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 52 | "execute_requested": null, | Configuration field | Sets execute_requested to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 53 | "watchdog_ok": null, | Configuration field | Sets watchdog_ok to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 54 | "limits_ok": null, | Configuration field | Sets limits_ok to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 55 | "finite": null, | Configuration field | Sets finite to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 56 | "stop_required": null, | Configuration field | Sets stop_required to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 57 | "dry_run_only": null, | Configuration field | Sets dry_run_only to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 58 | "command": null, | Configuration field | Sets command to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 59 | "reason": null, | Configuration field | Sets reason to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 60 | "error": null, | Configuration field | Sets error to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 61 | "freshness": { | Configuration field | Sets freshness to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 62 | "received": false, | Configuration field | Sets received to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 63 | "last_update": null, | Configuration field | Sets last_update to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 64 | "age_ms": null, | Configuration field | Sets age_ms to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 65 | "stale": true, | Configuration field | Sets stale to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 66 | "stale_after_ms": 1000 | Configuration field | Sets stale_after_ms to 1000. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 67 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 68 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 69 | "robot_state": { | Configuration field | Sets robot_state to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 70 | "link": { | Configuration field | Sets link to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 71 | "state": "CONNECTED", | Configuration field | Sets state to "CONNECTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 72 | "detail": "Receiving /low_state at 498 Hz" | Configuration field | Sets detail to "Receiving /low_state at 498 Hz". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 73 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 74 | "mode": "WALKING", | Configuration field | Sets mode to "WALKING",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 75 | "mode_code": 2, | Configuration field | Sets mode_code to 2,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 76 | "body_control": "HUMANLIKE_GAIT", | Configuration field | Sets body_control to "HUMANLIKE_GAIT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 77 | "body_control_code": 3, | Configuration field | Sets body_control_code to 3,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 78 | "actions": [], | Configuration field | Sets actions to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 79 | "fall_state": "IS_READY", | Configuration field | Sets fall_state to "IS_READY",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 80 | "recovery_available": false, | Configuration field | Sets recovery_available to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 81 | "imu": { | Configuration field | Sets imu to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 82 | "roll": 0.1, | Configuration field | Sets roll to 0.1,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 83 | "pitch": -0.2, | Configuration field | Sets pitch to -0.2,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 84 | "yaw": null, | Configuration field | Sets yaw to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 85 | "gyro": [ | Configuration field | Sets gyro to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 86 | 0.0, | Statement / continuation | Contributes 0.0, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 87 | 0.0, | Statement / continuation | Contributes 0.0, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 | 0.0 | Statement / continuation | Contributes 0.0 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 89 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 90 | "acc": [ | Configuration field | Sets acc to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 91 | 0.0, | Statement / continuation | Contributes 0.0, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 92 | 0.0, | Statement / continuation | Contributes 0.0, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 93 | 9.8 | Statement / continuation | Contributes 9.8 to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 94 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 95 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 96 | "odometry": { | Configuration field | Sets odometry to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 97 | "x": 0.5, | Configuration field | Sets x to 0.5,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 98 | "y": 0.1, | Configuration field | Sets y to 0.1,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 99 | "theta": 0.2 | Configuration field | Sets theta to 0.2. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 100 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 101 | "motors": { | Configuration field | Sets motors to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 102 | "count": 3, | Configuration field | Sets count to 3,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 103 | "max_temp_c": 45.0, | Configuration field | Sets max_temp_c to 45.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 104 | "mean_temp_c": 42.0, | Configuration field | Sets mean_temp_c to 42.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 105 | "hottest_index": 1, | Configuration field | Sets hottest_index to 1,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 106 | "lost_total": 3 | Configuration field | Sets lost_total to 3. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 107 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 108 | "topics": [ | Configuration field | Sets topics to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 109 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 110 | "key": "low_state", | Configuration field | Sets key to "low_state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 111 | "topic": "/low_state", | Configuration field | Sets topic to "/low_state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 112 | "rate_hz": 498.0, | Configuration field | Sets rate_hz to 498.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 113 | "error": null, | Configuration field | Sets error to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 114 | "freshness": { | Configuration field | Sets freshness to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 115 | "received": true, | Configuration field | Sets received to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 116 | "last_update": 1790966953377.9573, | Configuration field | Sets last_update to 1790966953377.9573,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 117 | "age_ms": 3, | Configuration field | Sets age_ms to 3,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 118 | "stale": false, | Configuration field | Sets stale to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 119 | "stale_after_ms": 1000 | Configuration field | Sets stale_after_ms to 1000. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 120 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 121 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 122 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 123 | "key": "robot_states", | Configuration field | Sets key to "robot_states",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 124 | "topic": "/robot_states", | Configuration field | Sets topic to "/robot_states",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 125 | "rate_hz": null, | Configuration field | Sets rate_hz to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 126 | "error": null, | Configuration field | Sets error to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 127 | "freshness": { | Configuration field | Sets freshness to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 128 | "received": true, | Configuration field | Sets received to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 129 | "last_update": 1790966953377.9688, | Configuration field | Sets last_update to 1790966953377.9688,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 130 | "age_ms": 3, | Configuration field | Sets age_ms to 3,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 131 | "stale": false, | Configuration field | Sets stale to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 132 | "stale_after_ms": 3000 | Configuration field | Sets stale_after_ms to 3000. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 133 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 134 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 135 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 136 | "key": "odometer", | Configuration field | Sets key to "odometer",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 137 | "topic": "/odometer_state", | Configuration field | Sets topic to "/odometer_state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 138 | "rate_hz": null, | Configuration field | Sets rate_hz to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 139 | "error": null, | Configuration field | Sets error to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 140 | "freshness": { | Configuration field | Sets freshness to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 141 | "received": true, | Configuration field | Sets received to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 142 | "last_update": 1790966953377.975, | Configuration field | Sets last_update to 1790966953377.975,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 143 | "age_ms": 3, | Configuration field | Sets age_ms to 3,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 144 | "stale": false, | Configuration field | Sets stale to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 145 | "stale_after_ms": 1000 | Configuration field | Sets stale_after_ms to 1000. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 146 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 147 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 148 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 149 | "key": "fall_down", | Configuration field | Sets key to "fall_down",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 150 | "topic": "/fall_down", | Configuration field | Sets topic to "/fall_down",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 151 | "rate_hz": null, | Configuration field | Sets rate_hz to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 152 | "error": null, | Configuration field | Sets error to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 153 | "freshness": { | Configuration field | Sets freshness to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 154 | "received": true, | Configuration field | Sets received to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 155 | "last_update": 1790966953377.9797, | Configuration field | Sets last_update to 1790966953377.9797,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 156 | "age_ms": 3, | Configuration field | Sets age_ms to 3,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 157 | "stale": false, | Configuration field | Sets stale to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 158 | "stale_after_ms": 0 | Configuration field | Sets stale_after_ms to 0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 159 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 160 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 161 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 162 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 163 | "capabilities": [ | Configuration field | Sets capabilities to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 164 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 165 | "key": "locomotion", | Configuration field | Sets key to "locomotion",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 166 | "label": "Locomotion", | Configuration field | Sets label to "Locomotion",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 167 | "state": "UNAVAILABLE", | Configuration field | Sets state to "UNAVAILABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 168 | "detail": "No capability data received" | Configuration field | Sets detail to "No capability data received". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 169 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 170 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 171 | "key": "posture", | Configuration field | Sets key to "posture",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 172 | "label": "Posture", | Configuration field | Sets label to "Posture",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 173 | "state": "UNAVAILABLE", | Configuration field | Sets state to "UNAVAILABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 174 | "detail": "No capability data received" | Configuration field | Sets detail to "No capability data received". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 175 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 176 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 177 | "key": "builtin_action", | Configuration field | Sets key to "builtin_action",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 178 | "label": "Built-in actions", | Configuration field | Sets label to "Built-in actions",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 179 | "state": "UNAVAILABLE", | Configuration field | Sets state to "UNAVAILABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 180 | "detail": "No capability data received" | Configuration field | Sets detail to "No capability data received". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 181 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 182 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 183 | "key": "head", | Configuration field | Sets key to "head",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 184 | "label": "Head", | Configuration field | Sets label to "Head",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 185 | "state": "UNAVAILABLE", | Configuration field | Sets state to "UNAVAILABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 186 | "detail": "No capability data received" | Configuration field | Sets detail to "No capability data received". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 187 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 188 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 189 | "key": "arms", | Configuration field | Sets key to "arms",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 190 | "label": "Arms", | Configuration field | Sets label to "Arms",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 191 | "state": "NOT_CONFIGURED", | Configuration field | Sets state to "NOT_CONFIGURED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 192 | "detail": "Arm state exists in core; not exposed over ROS 2" | Configuration field | Sets detail to "Arm state exists in core; not exposed over ROS 2". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 193 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 194 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 195 | "key": "gripper", | Configuration field | Sets key to "gripper",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 196 | "label": "Gripper", | Configuration field | Sets label to "Gripper",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 197 | "state": "UNAVAILABLE", | Configuration field | Sets state to "UNAVAILABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 198 | "detail": "No capability data received" | Configuration field | Sets detail to "No capability data received". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 199 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 200 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 201 | "key": "dexterous_hand", | Configuration field | Sets key to "dexterous_hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 202 | "label": "Dexterous hand", | Configuration field | Sets label to "Dexterous hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 203 | "state": "UNAVAILABLE", | Configuration field | Sets state to "UNAVAILABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 204 | "detail": "No capability data received" | Configuration field | Sets detail to "No capability data received". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 205 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 206 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 207 | "key": "perception", | Configuration field | Sets key to "perception",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 208 | "label": "Perception", | Configuration field | Sets label to "Perception",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 209 | "state": "NOT_CONFIGURED", | Configuration field | Sets state to "NOT_CONFIGURED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 210 | "detail": "Module not integrated yet" | Configuration field | Sets detail to "Module not integrated yet". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 211 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 212 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 213 | "key": "navigation", | Configuration field | Sets key to "navigation",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 214 | "label": "Navigation", | Configuration field | Sets label to "Navigation",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 215 | "state": "NOT_CONFIGURED", | Configuration field | Sets state to "NOT_CONFIGURED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 216 | "detail": "Module not integrated yet" | Configuration field | Sets detail to "Module not integrated yet". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 217 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 218 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 219 | "key": "voice", | Configuration field | Sets key to "voice",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 220 | "label": "Voice", | Configuration field | Sets label to "Voice",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 221 | "state": "NOT_CONFIGURED", | Configuration field | Sets state to "NOT_CONFIGURED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 222 | "detail": "Module not integrated yet" | Configuration field | Sets detail to "Module not integrated yet". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 223 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 224 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 225 | "key": "ai", | Configuration field | Sets key to "ai",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 226 | "label": "AI", | Configuration field | Sets label to "AI",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 227 | "state": "NOT_CONFIGURED", | Configuration field | Sets state to "NOT_CONFIGURED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 228 | "detail": "Module not integrated yet" | Configuration field | Sets detail to "Module not integrated yet". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 229 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 230 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 231 | "health": [ | Configuration field | Sets health to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 232 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 233 | "key": "robot", | Configuration field | Sets key to "robot",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 234 | "label": "Robot", | Configuration field | Sets label to "Robot",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 235 | "state": "OK", | Configuration field | Sets state to "OK",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 236 | "detail": "Receiving /low_state at 498 Hz" | Configuration field | Sets detail to "Receiving /low_state at 498 Hz". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 237 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 238 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 239 | "key": "ros", | Configuration field | Sets key to "ros",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 240 | "label": "ROS 2", | Configuration field | Sets label to "ROS 2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 241 | "state": "DEGRADED", | Configuration field | Sets state to "DEGRADED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 242 | "detail": "bridge: no data; teleop: no data" | Configuration field | Sets detail to "bridge: no data; teleop: no data". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 243 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 244 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 245 | "key": "backend", | Configuration field | Sets key to "backend",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 246 | "label": "Backend", | Configuration field | Sets label to "Backend",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 247 | "state": "OK", | Configuration field | Sets state to "OK",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 248 | "detail": "Serving API" | Configuration field | Sets detail to "Serving API". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 249 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 250 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 251 | "key": "network", | Configuration field | Sets key to "network",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 252 | "label": "Network", | Configuration field | Sets label to "Network",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 253 | "state": "OK", | Configuration field | Sets state to "OK",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 254 | "detail": "Robot DDS traffic received" | Configuration field | Sets detail to "Robot DDS traffic received". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 255 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 256 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 257 | "key": "sensors", | Configuration field | Sets key to "sensors",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 258 | "label": "Sensors", | Configuration field | Sets label to "Sensors",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 259 | "state": "OK", | Configuration field | Sets state to "OK",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 260 | "detail": "IMU + 3 joints via /low_state" | Configuration field | Sets detail to "IMU + 3 joints via /low_state". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 261 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 262 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 263 | "key": "perception", | Configuration field | Sets key to "perception",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 264 | "label": "Perception", | Configuration field | Sets label to "Perception",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 265 | "state": "NOT_CONFIGURED", | Configuration field | Sets state to "NOT_CONFIGURED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 266 | "detail": "Not integrated yet" | Configuration field | Sets detail to "Not integrated yet". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 267 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 268 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 269 | "key": "navigation", | Configuration field | Sets key to "navigation",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 270 | "label": "Navigation", | Configuration field | Sets label to "Navigation",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 271 | "state": "NOT_CONFIGURED", | Configuration field | Sets state to "NOT_CONFIGURED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 272 | "detail": "Not integrated yet" | Configuration field | Sets detail to "Not integrated yet". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 273 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 274 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 275 | "key": "ai", | Configuration field | Sets key to "ai",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 276 | "label": "AI", | Configuration field | Sets label to "AI",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 277 | "state": "NOT_CONFIGURED", | Configuration field | Sets state to "NOT_CONFIGURED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 278 | "detail": "Not integrated yet" | Configuration field | Sets detail to "Not integrated yet". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 279 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 280 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 281 | "alerts": [ | Configuration field | Sets alerts to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 282 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 283 | "severity": "WARN", | Configuration field | Sets severity to "WARN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 284 | "subsystem": "ros", | Configuration field | Sets subsystem to "ros",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 285 | "message": "No bridge status received" | Configuration field | Sets message to "No bridge status received". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 286 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 287 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 288 | "severity": "WARN", | Configuration field | Sets severity to "WARN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 289 | "subsystem": "ros", | Configuration field | Sets subsystem to "ros",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 290 | "message": "No teleop status received" | Configuration field | Sets message to "No teleop status received". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 291 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 292 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 293 | "limits": { | Configuration field | Sets limits to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 294 | "vx_max": 2.0, | Configuration field | Sets vx_max to 2.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 295 | "vy_max": 0.5, | Configuration field | Sets vy_max to 0.5,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 296 | "vyaw_max": 1.0 | Configuration field | Sets vyaw_max to 1.0. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 297 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 298 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-dc3978a7224775"></a>

#### 10.682 Booster_T2/dashboard/frontend/src/test/healthFixtures.ts

- Package and format — · typescript · test/development. 65 lines.
- Role healthFixtures — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```typescript
    1  /**
    2   * Health variants for page tests, derived from the backend's real
    3   * /api/health body (health_mock.json, mock mode). Each variant changes only
    4   * the fields it is about.
    5   */
    6  import healthJson from "@/test/fixtures/health_mock.json";
    7  import type { HealthResponse } from "@/types/api";
    8  import type { CommandKind, CommandPermission, RobotHealthSnapshot, RobotIssue, RobotRuntimeSnapshot } from "@/types/health";
    9  
   10  export const HEALTH = healthJson as HealthResponse;
   11  
   12  type RobotPatch = Partial<Omit<RobotHealthSnapshot, "runtime">> & { runtime?: Partial<RobotRuntimeSnapshot> };
   13  
   14  export function robotEntry(robotId: string, patch: RobotPatch = {}): RobotHealthSnapshot {
   15    const base = structuredClone(HEALTH.robots.find((r) => r.robot_id === robotId)!);
   16    const { runtime, ...rest } = patch;
   17    return { ...base, ...rest, runtime: { ...base.runtime, ...runtime } };
   18  }
   19  
   20  /** A whole /api/health body with `active` selected and the given robot patched. */
   21  export function healthWith(active: string, patches: Record<string, RobotPatch> = {}): HealthResponse {
   22    return {
   23      ...structuredClone(HEALTH),
   24      active_robot_id: active as HealthResponse["active_robot_id"],
   25      robots: HEALTH.robots.map((r) => ({ ...robotEntry(r.robot_id, patches[r.robot_id]), selected: r.robot_id === active })),
   26    };
   27  }
   28  
   29  export const issue = (code: string, severity: RobotIssue["severity"], message: string, subsystem = "robot"): RobotIssue => ({
   30    code,
   31    severity,
   32    message,
   33    subsystem,
   34    retryable: false,
   35    timestamp: 0,
   36  });
   37  
   38  /** Booster in ROS mode (dry run), with its hops; telemetry as given. */
   39  export function boosterRos(runtime: Partial<RobotRuntimeSnapshot> = {}, patch: RobotPatch = {}): RobotPatch {
   40    return {
   41      ...patch,
   42      runtime: {
   43        data_source: "ROS",
   44        execution_mode: "DRY_RUN",
   45        transport_initialized: true,
   46        hops: [
   47          { key: "ros", label: "ROS 2", state: "CONNECTED", detail: "Bridge and teleop nodes found" },
   48          { key: "robot", label: "Robot", state: "CONNECTED", detail: "Robot topics live" },
   49        ],
   50        ...runtime,
   51      },
   52    };
   53  }
   54  
   55  /**
   56   * The backend's per-kind permissions (Stage 21) with ``kinds`` refused for ``reason``;
   57   * the others allowed. Tests state what the backend decided; the UI must follow it.
   58   */
   59  export function refused(kinds: CommandKind[], reason: string, message: string): CommandPermission[] {
   60    return (["movement", "stop", "software"] as const).map((kind) =>
   61      kinds.includes(kind)
   62        ? { kind, allowed: false, code: "RUNTIME_UNAVAILABLE", reason, message }
   63        : { kind, allowed: true, code: null, reason: null, message: null },
   64    );
   65  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | * Health variants for page tests, derived from the backend's real | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 3 | * /api/health body (health_mock.json, mock mode). Each variant changes only | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 4 | * the fields it is about. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 5 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 6 | import healthJson from "@/test/fixtures/health_mock.json"; | Statement / continuation | Contributes import healthJson from "@/test/fixtures/health_mock.json"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | import type { HealthResponse } from "@/types/api"; | Statement / continuation | Contributes import type { HealthResponse } from "@/types/api"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | import type { CommandKind, CommandPermission, RobotHealthSnapshot, RobotIssue, RobotRuntimeSnapshot } from "@/types/health"; | Statement / continuation | Contributes import type { CommandKind, CommandPermission, RobotHealthSnapshot, RobotIssue, RobotRuntimeSnapshot } from "@/types/health"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | export const HEALTH = healthJson as HealthResponse; | Assignment / declaration | Sets or initializes state with export const HEALTH = healthJson as HealthResponse;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | type RobotPatch = Partial&lt;Omit&lt;RobotHealthSnapshot, "runtime"&gt;&gt; & { runtime?: Partial&lt;RobotRuntimeSnapshot&gt; }; | Type, namespace or function declaration | Introduces type RobotPatch = Partial&lt;Omit&lt;RobotHealthSnapshot, "runtime"&gt;&gt; & { runtime?: Partial&lt;RobotRuntimeSnapshot&gt; };. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 13 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 14 | export function robotEntry(robotId: string, patch: RobotPatch = {}): RobotHealthSnapshot { | Type, namespace or function declaration | Introduces export function robotEntry(robotId: string, patch: RobotPatch = {}): RobotHealthSnapshot {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 15 | const base = structuredClone(HEALTH.robots.find((r) =&gt; r.robot_id === robotId)!); | Assignment / declaration | Sets or initializes state with const base = structuredClone(HEALTH.robots.find((r) =&gt; r.robot_id === robotId)!);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 16 | const { runtime, ...rest } = patch; | Assignment / declaration | Sets or initializes state with const { runtime, ...rest } = patch;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 17 | return { ...base, ...rest, runtime: { ...base.runtime, ...runtime } }; | Control transfer | Executes return { ...base, ...rest, runtime: { ...base.runtime, ...runtime } }; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 18 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | /** A whole /api/health body with `active` selected and the given robot patched. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 21 | export function healthWith(active: string, patches: Record&lt;string, RobotPatch&gt; = {}): HealthResponse { | Type, namespace or function declaration | Introduces export function healthWith(active: string, patches: Record&lt;string, RobotPatch&gt; = {}): HealthResponse {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 22 | return { | Control transfer | Executes return { to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 23 | ...structuredClone(HEALTH), | Call, signature or argument list | Uses ...structuredClone in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | ...structuredClone |
| 24 | active_robot_id: active as HealthResponse["active_robot_id"], | Statement / continuation | Contributes active_robot_id: active as HealthResponse["active_robot_id"], to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | robots: HEALTH.robots.map((r) =&gt; ({ ...robotEntry(r.robot_id, patches[r.robot_id]), selected: r.robot_id === active })), | Call, signature or argument list | Uses HEALTH.robots.map in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | HEALTH.robots.map |
| 26 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 27 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | export const issue = (code: string, severity: RobotIssue["severity"], message: string, subsystem = "robot"): RobotIssue =&gt; ({ | Assignment / declaration | Sets or initializes state with export const issue = (code: string, severity: RobotIssue["severity"], message: string, subsystem = "robot"): RobotIssue =&gt; ({. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 30 | code, | Statement / continuation | Contributes code, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | severity, | Statement / continuation | Contributes severity, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | message, | Statement / continuation | Contributes message, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | subsystem, | Statement / continuation | Contributes subsystem, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | retryable: false, | Statement / continuation | Contributes retryable: false, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | timestamp: 0, | Statement / continuation | Contributes timestamp: 0, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 38 | /** Booster in ROS mode (dry run), with its hops; telemetry as given. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 39 | export function boosterRos(runtime: Partial&lt;RobotRuntimeSnapshot&gt; = {}, patch: RobotPatch = {}): RobotPatch { | Type, namespace or function declaration | Introduces export function boosterRos(runtime: Partial&lt;RobotRuntimeSnapshot&gt; = {}, patch: RobotPatch = {}): RobotPatch {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 40 | return { | Control transfer | Executes return { to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 41 | ...patch, | Statement / continuation | Contributes ...patch, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | runtime: { | Statement / continuation | Contributes runtime: { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | data_source: "ROS", | Statement / continuation | Contributes data_source: "ROS", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | execution_mode: "DRY_RUN", | Statement / continuation | Contributes execution_mode: "DRY_RUN", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | transport_initialized: true, | Statement / continuation | Contributes transport_initialized: true, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | hops: [ | Statement / continuation | Contributes hops: [ to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | { key: "ros", label: "ROS 2", state: "CONNECTED", detail: "Bridge and teleop nodes found" }, | Statement / continuation | Contributes { key: "ros", label: "ROS 2", state: "CONNECTED", detail: "Bridge and teleop nodes found" }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | { key: "robot", label: "Robot", state: "CONNECTED", detail: "Robot topics live" }, | Statement / continuation | Contributes { key: "robot", label: "Robot", state: "CONNECTED", detail: "Robot topics live" }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 50 | ...runtime, | Statement / continuation | Contributes ...runtime, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 52 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 53 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 56 | * The backend's per-kind permissions (Stage 21) with ``kinds`` refused for ``reason``; | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 57 | * the others allowed. Tests state what the backend decided; the UI must follow it. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 58 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 59 | export function refused(kinds: CommandKind[], reason: string, message: string): CommandPermission[] { | Type, namespace or function declaration | Introduces export function refused(kinds: CommandKind[], reason: string, message: string): CommandPermission[] {. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 60 | return (["movement", "stop", "software"] as const).map((kind) =&gt; | Control transfer | Executes return (["movement", "stop", "software"] as const).map((kind) =&gt; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 61 | kinds.includes(kind) | Call, signature or argument list | Uses kinds.includes in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | kinds.includes |
| 62 | ? { kind, allowed: false, code: "RUNTIME_UNAVAILABLE", reason, message } | Statement / continuation | Contributes ? { kind, allowed: false, code: "RUNTIME_UNAVAILABLE", reason, message } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 | : { kind, allowed: true, code: null, reason: null, message: null }, | Statement / continuation | Contributes : { kind, allowed: true, code: null, reason: null, message: null }, to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | ); | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 65 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-79235ef9a1f809"></a>

#### 10.683 Booster_T2/dashboard/frontend/src/test/setup.ts

- Package and format — · typescript · test/development. 30 lines.
- Role setup — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```typescript
    1  /**
    2   * Vitest setup. Page tests render with react-dom/server; during server
    3   * rendering Zustand reads the store's *initial* state. Point the server
    4   * snapshot at the current state so tests can set state before rendering.
    5   */
    6  import { beforeEach, vi } from "vitest";
    7  import type { StateCreator } from "zustand";
    8  
    9  vi.mock("zustand", async (importOriginal) => {
   10    const z = await importOriginal<typeof import("zustand")>();
   11    const impl = (createState: StateCreator<object>) => {
   12      const api = z.createStore(createState);
   13      api.getInitialState = api.getState;
   14      const hook = (selector: (s: unknown) => unknown) => z.useStore(api, selector as never);
   15      return Object.assign(hook, api);
   16    };
   17    return { ...z, create: (createState?: StateCreator<object>) => (createState ? impl(createState) : impl) };
   18  });
   19  
   20  /**
   21   * Robot registry as the app has it after start-up: Booster T2 active
   22   * (fixture = the backend's real /api/robots body). Robot-scoped data only
   23   * renders for the active robot (Stage 05), so tests start from this state;
   24   * tests about selection or identity override it.
   25   */
   26  beforeEach(async () => {
   27    const [{ useRobotStore }, robots] = await Promise.all([import("@/stores/robotStore"), import("@/test/fixtures/robots.json")]);
   28    const list = robots.default as import("@/types/robots").RobotDescriptor[];
   29    useRobotStore.setState({ robots: list, active: list[0] ?? null, status: "ready", error: null, pending: null, selectError: null });
   30  });
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | * Vitest setup. Page tests render with react-dom/server; during server | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 3 | * rendering Zustand reads the store's *initial* state. Point the server | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 4 | * snapshot at the current state so tests can set state before rendering. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 5 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 6 | import { beforeEach, vi } from "vitest"; | Statement / continuation | Contributes import { beforeEach, vi } from "vitest"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | import type { StateCreator } from "zustand"; | Statement / continuation | Contributes import type { StateCreator } from "zustand"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | vi.mock("zustand", async (importOriginal) =&gt; { | Call, signature or argument list | Uses vi.mock in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | vi.mock |
| 10 | const z = await importOriginal&lt;typeof import("zustand")&gt;(); | Assignment / declaration | Sets or initializes state with const z = await importOriginal&lt;typeof import("zustand")&gt;();. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 11 | const impl = (createState: StateCreator&lt;object&gt;) =&gt; { | Assignment / declaration | Sets or initializes state with const impl = (createState: StateCreator&lt;object&gt;) =&gt; {. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 12 | const api = z.createStore(createState); | Assignment / declaration | Sets or initializes state with const api = z.createStore(createState);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 13 | api.getInitialState = api.getState; | Assignment / declaration | Sets or initializes state with api.getInitialState = api.getState;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 14 | const hook = (selector: (s: unknown) =&gt; unknown) =&gt; z.useStore(api, selector as never); | Assignment / declaration | Sets or initializes state with const hook = (selector: (s: unknown) =&gt; unknown) =&gt; z.useStore(api, selector as never);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 15 | return Object.assign(hook, api); | Control transfer | Executes return Object.assign(hook, api); to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 16 | }; | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 17 | return { ...z, create: (createState?: StateCreator&lt;object&gt;) =&gt; (createState ? impl(createState) : impl) }; | Control transfer | Executes return { ...z, create: (createState?: StateCreator&lt;object&gt;) =&gt; (createState ? impl(createState) : impl) }; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 18 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 20 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 21 | * Robot registry as the app has it after start-up: Booster T2 active | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 22 | * (fixture = the backend's real /api/robots body). Robot-scoped data only | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 23 | * renders for the active robot (Stage 05), so tests start from this state; | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 24 | * tests about selection or identity override it. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 25 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 26 | beforeEach(async () =&gt; { | Call, signature or argument list | Uses beforeEach in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | beforeEach |
| 27 | const [{ useRobotStore }, robots] = await Promise.all([import("@/stores/robotStore"), import("@/test/fixtures/robots.json")]); | Assignment / declaration | Sets or initializes state with const [{ useRobotStore }, robots] = await Promise.all([import("@/stores/robotStore"), import("@/test/fixtures/robots.json")]);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 28 | const list = robots.default as import("@/types/robots").RobotDescriptor[]; | Assignment / declaration | Sets or initializes state with const list = robots.default as import("@/types/robots").RobotDescriptor[];. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 29 | useRobotStore.setState({ robots: list, active: list[0] ?? null, status: "ready", error: null, pending: null, selectError: null }); | Call, signature or argument list | Uses useRobotStore.setState in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | useRobotStore.setState |
| 30 | }); | Statement / continuation | Contributes }); to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-44eacfb7339b6c"></a>

#### 10.684 Booster_T2/dashboard/frontend/src/types/ai.ts

- Package and format — · typescript · browser / Node.js build. 26 lines.
- Role ai — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```typescript
    1  /** Mirror of dashboard/backend/app/models/ai.py. */
    2  import type { RobotId } from "./robots";
    3  import type { DataSource } from "./api";
    4  
    5  export interface SubtitleEntry {
    6    seq: number;
    7    text: string;
    8    from_robot: boolean;
    9    language: string;
   10    round_id: number;
   11    definite: boolean;
   12    first_wall_ms: number;
   13    last_wall_ms: number;
   14  }
   15  
   16  export interface AiState {
   17    /** Robot whose AI service produced the conversation. */
   18    robot_id: RobotId;
   19    source: DataSource;
   20    subtitle_topic: string;
   21    messages: number;
   22    last_message_age_s: number | null;
   23    entries: SubtitleEntry[];
   24    control_available: boolean;
   25    control_detail: string;
   26  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | /** Mirror of dashboard/backend/app/models/ai.py. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | import type { RobotId } from "./robots"; | Statement / continuation | Contributes import type { RobotId } from "./robots"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 3 | import type { DataSource } from "./api"; | Statement / continuation | Contributes import type { DataSource } from "./api"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | export interface SubtitleEntry { | Statement / continuation | Contributes export interface SubtitleEntry { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | seq: number; | Statement / continuation | Contributes seq: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | text: string; | Statement / continuation | Contributes text: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | from_robot: boolean; | Statement / continuation | Contributes from_robot: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | language: string; | Statement / continuation | Contributes language: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | round_id: number; | Statement / continuation | Contributes round_id: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | definite: boolean; | Statement / continuation | Contributes definite: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | first_wall_ms: number; | Statement / continuation | Contributes first_wall_ms: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | last_wall_ms: number; | Statement / continuation | Contributes last_wall_ms: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | export interface AiState { | Statement / continuation | Contributes export interface AiState { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | /** Robot whose AI service produced the conversation. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 18 | robot_id: RobotId; | Statement / continuation | Contributes robot_id: RobotId; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | source: DataSource; | Statement / continuation | Contributes source: DataSource; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | subtitle_topic: string; | Statement / continuation | Contributes subtitle_topic: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | messages: number; | Statement / continuation | Contributes messages: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | last_message_age_s: number \| null; | Statement / continuation | Contributes last_message_age_s: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | entries: SubtitleEntry[]; | Statement / continuation | Contributes entries: SubtitleEntry[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | control_available: boolean; | Statement / continuation | Contributes control_available: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | control_detail: string; | Statement / continuation | Contributes control_detail: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-79d3e93fbfec35"></a>

#### 10.685 Booster_T2/dashboard/frontend/src/types/aiTasks.ts

- Package and format — · typescript · browser / Node.js build. 106 lines.
- Role aiTasks — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```typescript
    1  /**
    2   * Robot-neutral AI context and task orchestration (Stage 28). Mirror of
    3   * dashboard/backend/app/models/ai_tasks.py. The AI layer proposes; every
    4   * command step runs through the robot's common services and their guards.
    5   */
    6  import type { MotionMode } from "./motions";
    7  import type { Pose } from "./navigation";
    8  import type { CapabilitySupport, RobotId } from "./robots";
    9  
   10  export type ActionDomain = "motion" | "manipulation" | "navigation";
   11  
   12  export interface ContextAction {
   13    domain: ActionDomain;
   14    action_id: string;
   15    label: string;
   16    modes: MotionMode[];
   17    protected: boolean;
   18    hazard: string | null;
   19  }
   20  
   21  export interface ContextSection {
   22    key: string;
   23    state: string;
   24    available: boolean;
   25    detail: string;
   26  }
   27  
   28  export interface AiContext {
   29    robot_id: RobotId;
   30    server_time: number;
   31    name: string;
   32    selected: boolean;
   33    capabilities: Record<string, CapabilitySupport>;
   34    health: ContextSection;
   35    software_commands_allowed: boolean;
   36    software_commands_reason: string | null;
   37    software_commands_code: string | null;
   38    movement_commands_allowed: boolean;
   39    simulation_available: boolean;
   40    simulation_detail: string;
   41    sections: ContextSection[];
   42    actions: ContextAction[];
   43    physical_execution_allowed: boolean;
   44    physical_reasons: string[];
   45    issues: string[];
   46    current_task: string | null;
   47  }
   48  
   49  export type TaskStatus = "PROPOSED" | "VALIDATED" | "READY" | "RUNNING" | "WAITING" | "COMPLETED" | "FAILED" | "REJECTED" | "CANCELLED";
   50  export const TERMINAL_TASK_STATES: readonly TaskStatus[] = ["COMPLETED", "FAILED", "REJECTED", "CANCELLED"];
   51  export type StepKind = "inspect_state" | "motion" | "manipulation" | "navigate" | "wait" | "report";
   52  export const COMMAND_STEP_KINDS: readonly StepKind[] = ["motion", "manipulation", "navigate"];
   53  export type StepStatus = "PENDING" | "VALID" | "BLOCKED" | "RUNNING" | "DONE" | "FAILED" | "SKIPPED" | "CANCELLED";
   54  export type AiReason =
   55    | "unsupported_capability"
   56    | "stale_context"
   57    | "runtime_unavailable"
   58    | "action_protected"
   59    | "physical_execution_disabled"
   60    | "invalid_plan"
   61    | "robot_switched"
   62    | "task_conflict"
   63    | "mode_not_offered"
   64    | "request_failed";
   65  
   66  export interface PlanStep {
   67    index: number;
   68    kind: StepKind;
   69    description: string;
   70    action_id: string | null;
   71    target: string | null;
   72    pose: Pose | null;
   73    closure: number | null;
   74    condition: string | null;
   75    status: StepStatus;
   76    reason: AiReason | null;
   77    detail: string;
   78    request_id: string | null;
   79    request_state: string | null;
   80  }
   81  
   82  export interface Task {
   83    task_id: string;
   84    /** The robot that owns the task; never changed by a selection switch. */
   85    robot_id: RobotId;
   86    intent: string;
   87    mode: MotionMode;
   88    status: TaskStatus;
   89    reason: AiReason | null;
   90    detail: string;
   91    planner: string;
   92    summary: string;
   93    steps: PlanStep[];
   94    current_step: number | null;
   95    created_at: number;
   96    updated_at: number;
   97    context_time: number;
   98  }
   99  
  100  export interface TaskList {
  101    robot_id: RobotId;
  102    server_time: number;
  103    planner: string;
  104    planner_detail: string;
  105    tasks: Task[];
  106  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | * Robot-neutral AI context and task orchestration (Stage 28). Mirror of | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 3 | * dashboard/backend/app/models/ai_tasks.py. The AI layer proposes; every | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 4 | * command step runs through the robot's common services and their guards. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 5 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 6 | import type { MotionMode } from "./motions"; | Statement / continuation | Contributes import type { MotionMode } from "./motions"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | import type { Pose } from "./navigation"; | Statement / continuation | Contributes import type { Pose } from "./navigation"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | import type { CapabilitySupport, RobotId } from "./robots"; | Statement / continuation | Contributes import type { CapabilitySupport, RobotId } from "./robots"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | export type ActionDomain = "motion" \| "manipulation" \| "navigation"; | Assignment / declaration | Sets or initializes state with export type ActionDomain = "motion" \| "manipulation" \| "navigation";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | export interface ContextAction { | Statement / continuation | Contributes export interface ContextAction { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | domain: ActionDomain; | Statement / continuation | Contributes domain: ActionDomain; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | action_id: string; | Statement / continuation | Contributes action_id: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | label: string; | Statement / continuation | Contributes label: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | modes: MotionMode[]; | Statement / continuation | Contributes modes: MotionMode[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | protected: boolean; | Statement / continuation | Contributes protected: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | hazard: string \| null; | Statement / continuation | Contributes hazard: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 21 | export interface ContextSection { | Statement / continuation | Contributes export interface ContextSection { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | key: string; | Statement / continuation | Contributes key: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | state: string; | Statement / continuation | Contributes state: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | available: boolean; | Statement / continuation | Contributes available: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | detail: string; | Statement / continuation | Contributes detail: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | export interface AiContext { | Statement / continuation | Contributes export interface AiContext { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | robot_id: RobotId; | Statement / continuation | Contributes robot_id: RobotId; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | server_time: number; | Statement / continuation | Contributes server_time: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | name: string; | Statement / continuation | Contributes name: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | selected: boolean; | Statement / continuation | Contributes selected: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | capabilities: Record&lt;string, CapabilitySupport&gt;; | Statement / continuation | Contributes capabilities: Record&lt;string, CapabilitySupport&gt;; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | health: ContextSection; | Statement / continuation | Contributes health: ContextSection; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | software_commands_allowed: boolean; | Statement / continuation | Contributes software_commands_allowed: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | software_commands_reason: string \| null; | Statement / continuation | Contributes software_commands_reason: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | software_commands_code: string \| null; | Statement / continuation | Contributes software_commands_code: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | movement_commands_allowed: boolean; | Statement / continuation | Contributes movement_commands_allowed: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | simulation_available: boolean; | Statement / continuation | Contributes simulation_available: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | simulation_detail: string; | Statement / continuation | Contributes simulation_detail: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | sections: ContextSection[]; | Statement / continuation | Contributes sections: ContextSection[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | actions: ContextAction[]; | Statement / continuation | Contributes actions: ContextAction[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | physical_execution_allowed: boolean; | Statement / continuation | Contributes physical_execution_allowed: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | physical_reasons: string[]; | Statement / continuation | Contributes physical_reasons: string[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | issues: string[]; | Statement / continuation | Contributes issues: string[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | current_task: string \| null; | Statement / continuation | Contributes current_task: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 48 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 49 | export type TaskStatus = "PROPOSED" \| "VALIDATED" \| "READY" \| "RUNNING" \| "WAITING" \| "COMPLETED" \| "FAILED" \| "REJECTED" \| "CANCELLED"; | Assignment / declaration | Sets or initializes state with export type TaskStatus = "PROPOSED" \| "VALIDATED" \| "READY" \| "RUNNING" \| "WAITING" \| "COMPLETED" \| "FAILED" \| "REJECTED" \| "CANCELLED";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 50 | export const TERMINAL_TASK_STATES: readonly TaskStatus[] = ["COMPLETED", "FAILED", "REJECTED", "CANCELLED"]; | Assignment / declaration | Sets or initializes state with export const TERMINAL_TASK_STATES: readonly TaskStatus[] = ["COMPLETED", "FAILED", "REJECTED", "CANCELLED"];. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 51 | export type StepKind = "inspect_state" \| "motion" \| "manipulation" \| "navigate" \| "wait" \| "report"; | Assignment / declaration | Sets or initializes state with export type StepKind = "inspect_state" \| "motion" \| "manipulation" \| "navigate" \| "wait" \| "report";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 52 | export const COMMAND_STEP_KINDS: readonly StepKind[] = ["motion", "manipulation", "navigate"]; | Assignment / declaration | Sets or initializes state with export const COMMAND_STEP_KINDS: readonly StepKind[] = ["motion", "manipulation", "navigate"];. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 53 | export type StepStatus = "PENDING" \| "VALID" \| "BLOCKED" \| "RUNNING" \| "DONE" \| "FAILED" \| "SKIPPED" \| "CANCELLED"; | Assignment / declaration | Sets or initializes state with export type StepStatus = "PENDING" \| "VALID" \| "BLOCKED" \| "RUNNING" \| "DONE" \| "FAILED" \| "SKIPPED" \| "CANCELLED";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 54 | export type AiReason = | Statement / continuation | Contributes export type AiReason = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | \| "unsupported_capability" | Statement / continuation | Contributes \| "unsupported_capability" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | \| "stale_context" | Statement / continuation | Contributes \| "stale_context" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | \| "runtime_unavailable" | Statement / continuation | Contributes \| "runtime_unavailable" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | \| "action_protected" | Statement / continuation | Contributes \| "action_protected" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | \| "physical_execution_disabled" | Statement / continuation | Contributes \| "physical_execution_disabled" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | \| "invalid_plan" | Statement / continuation | Contributes \| "invalid_plan" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | \| "robot_switched" | Statement / continuation | Contributes \| "robot_switched" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | \| "task_conflict" | Statement / continuation | Contributes \| "task_conflict" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 | \| "mode_not_offered" | Statement / continuation | Contributes \| "mode_not_offered" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | \| "request_failed"; | Statement / continuation | Contributes \| "request_failed"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | export interface PlanStep { | Statement / continuation | Contributes export interface PlanStep { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 | index: number; | Statement / continuation | Contributes index: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | kind: StepKind; | Statement / continuation | Contributes kind: StepKind; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | description: string; | Statement / continuation | Contributes description: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | action_id: string \| null; | Statement / continuation | Contributes action_id: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | target: string \| null; | Statement / continuation | Contributes target: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 | pose: Pose \| null; | Statement / continuation | Contributes pose: Pose \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 | closure: number \| null; | Statement / continuation | Contributes closure: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | condition: string \| null; | Statement / continuation | Contributes condition: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 | status: StepStatus; | Statement / continuation | Contributes status: StepStatus; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 76 | reason: AiReason \| null; | Statement / continuation | Contributes reason: AiReason \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 | detail: string; | Statement / continuation | Contributes detail: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 | request_id: string \| null; | Statement / continuation | Contributes request_id: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 79 | request_state: string \| null; | Statement / continuation | Contributes request_state: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 81 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 82 | export interface Task { | Statement / continuation | Contributes export interface Task { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 83 | task_id: string; | Statement / continuation | Contributes task_id: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 | /** The robot that owns the task; never changed by a selection switch. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 85 | robot_id: RobotId; | Statement / continuation | Contributes robot_id: RobotId; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 86 | intent: string; | Statement / continuation | Contributes intent: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 87 | mode: MotionMode; | Statement / continuation | Contributes mode: MotionMode; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 | status: TaskStatus; | Statement / continuation | Contributes status: TaskStatus; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 89 | reason: AiReason \| null; | Statement / continuation | Contributes reason: AiReason \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 90 | detail: string; | Statement / continuation | Contributes detail: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 91 | planner: string; | Statement / continuation | Contributes planner: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 92 | summary: string; | Statement / continuation | Contributes summary: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 93 | steps: PlanStep[]; | Statement / continuation | Contributes steps: PlanStep[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 94 | current_step: number \| null; | Statement / continuation | Contributes current_step: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 95 | created_at: number; | Statement / continuation | Contributes created_at: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 96 | updated_at: number; | Statement / continuation | Contributes updated_at: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 97 | context_time: number; | Statement / continuation | Contributes context_time: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 98 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 99 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 100 | export interface TaskList { | Statement / continuation | Contributes export interface TaskList { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 101 | robot_id: RobotId; | Statement / continuation | Contributes robot_id: RobotId; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 102 | server_time: number; | Statement / continuation | Contributes server_time: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 103 | planner: string; | Statement / continuation | Contributes planner: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 104 | planner_detail: string; | Statement / continuation | Contributes planner_detail: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 105 | tasks: Task[]; | Statement / continuation | Contributes tasks: Task[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 106 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-ea9a82122ba0c7"></a>

#### 10.686 Booster_T2/dashboard/frontend/src/types/api.ts

- Package and format — · typescript · browser / Node.js build. 383 lines.
- Role api — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```typescript
    1  /**
    2   * Frontend mirror of the backend's stable API models
    3   * (dashboard/backend/app/models). Keep in sync with SCHEMA_VERSION there.
    4   */
    5  
    6  // 2: robot-specific payloads carry the source robot_id (Stage 05).
    7  import type { CommandOutcome } from "./common";
    8  import type { BackendHealth, HealthLevel, RobotHealthSnapshot } from "./health";
    9  import type { RobotId } from "./robots";
   10  
   11  export const SCHEMA_VERSION = 2;
   12  
   13  export type DataSource = "MOCK" | "ROS";
   14  
   15  export type LinkState = "CONNECTED" | "DEGRADED" | "DISCONNECTED" | "UNKNOWN" | "MOCK" | "ERROR";
   16  
   17  export type SubsystemState =
   18    | "OK"
   19    | "DEGRADED"
   20    | "STALE"
   21    | "ERROR"
   22    | "OFFLINE"
   23    | "UNKNOWN"
   24    | "NOT_CONFIGURED"
   25    | "MOCK";
   26  
   27  export type CapabilityState =
   28    | "AVAILABLE"
   29    | "UNAVAILABLE"
   30    | "NOT_CONFIGURED"
   31    | "DRY_RUN"
   32    | "ACTIVE"
   33    | "STALE"
   34    | "ERROR"
   35    | "TEST_LATER";
   36  
   37  export type ApplicationState =
   38    | "STARTUP"
   39    | "IDLE"
   40    | "READY"
   41    | "ACTIVE"
   42    | "PAUSED"
   43    | "ERROR"
   44    | "SHUTDOWN"
   45    | "UNKNOWN";
   46  
   47  export type ExecutionState =
   48    | "DRY_RUN"
   49    | "EXEC_REQUESTED"
   50    | "EXECUTING"
   51    | "UNAVAILABLE"
   52    | "STALE"
   53    | "ERROR";
   54  
   55  export type TeleopState =
   56    | "IDLE"
   57    | "DRY_RUN"
   58    | "ACTIVE"
   59    | "STOP_REQUIRED"
   60    | "STALE"
   61    | "UNAVAILABLE"
   62    | "ERROR";
   63  
   64  export type Severity = "DEBUG" | "INFO" | "WARN" | "ERROR" | "CRITICAL";
   65  
   66  export interface Freshness {
   67    received: boolean;
   68    /** Epoch milliseconds (server wall clock). */
   69    last_update: number | null;
   70    /** Age at the time the snapshot was built. */
   71    age_ms: number | null;
   72    stale: boolean;
   73    stale_after_ms: number;
   74  }
   75  
   76  export interface Link {
   77    state: LinkState;
   78    detail: string;
   79  }
   80  
   81  export interface Connections {
   82    backend_ros: Link;
   83    ros_robot: Link;
   84  }
   85  
   86  export interface BackendInfo {
   87    version: string;
   88    uptime_s: number;
   89    mode: DataSource;
   90  }
   91  
   92  export interface Velocity {
   93    vx: number;
   94    vy: number;
   95    vyaw: number;
   96  }
   97  
   98  export interface BridgeStatus {
   99    initialized: boolean | null;
  100    execution_enabled: boolean | null;
  101    application_state: ApplicationState;
  102    backend_name: string | null;
  103    operation_count: number | null;
  104    error: string | null;
  105    freshness: Freshness;
  106  }
  107  
  108  export interface TeleopStatus {
  109    state: TeleopState;
  110    valid: boolean | null;
  111    deadman: boolean | null;
  112    execute_requested: boolean | null;
  113    watchdog_ok: boolean | null;
  114    limits_ok: boolean | null;
  115    finite: boolean | null;
  116    stop_required: boolean | null;
  117    dry_run_only: boolean | null;
  118    command: Velocity | null;
  119    reason: string | null;
  120    error: string | null;
  121    freshness: Freshness;
  122  }
  123  
  124  export interface CapabilityStatus {
  125    key: string;
  126    label: string;
  127    state: CapabilityState;
  128    detail: string;
  129  }
  130  
  131  export interface SystemHealth {
  132    key: string;
  133    label: string;
  134    state: SubsystemState;
  135    detail: string;
  136  }
  137  
  138  export interface RobotStatus {
  139    link: Link;
  140    sdk: SubsystemState;
  141    sdk_detail: string;
  142    application_state: ApplicationState;
  143    /** null = not published by the bridge yet. */
  144    robot_mode: string | null;
  145    execution: ExecutionState;
  146    uptime_s: number | null;
  147  }
  148  
  149  export interface ImuSummary {
  150    /** Radians, as published by the robot. */
  151    roll: number | null;
  152    pitch: number | null;
  153    yaw: number | null;
  154    gyro: (number | null)[];
  155    acc: (number | null)[];
  156  }
  157  
  158  export interface OdometrySummary {
  159    x: number | null;
  160    y: number | null;
  161    theta: number | null;
  162  }
  163  
  164  export interface MotorSummary {
  165    count: number;
  166    max_temp_c: number | null;
  167    mean_temp_c: number | null;
  168    hottest_index: number | null;
  169    lost_total: number | null;
  170  }
  171  
  172  /** One motor from /low_state (rad, rad/s, Nm, degrees C as published). */
  173  export interface JointState {
  174    index: number;
  175    /** From the SDK T2 joint table; null when the layout is not recognised. */
  176    name: string | null;
  177    q: number | null;
  178    dq: number | null;
  179    tau: number | null;
  180    temp_c: number | null;
  181    lost: number | null;
  182  }
  183  
  184  export type RobotTopicKey = "low_state" | "robot_states" | "odometer" | "fall_down";
  185  
  186  export interface RobotTopicStatus {
  187    key: RobotTopicKey;
  188    topic: string;
  189    rate_hz: number | null;
  190    error: string | null;
  191    /** stale_after_ms === 0 marks an event topic (never stale). */
  192    freshness: Freshness;
  193  }
  194  
  195  /** Robot state read directly from the robot's own ROS 2 topics. */
  196  export interface RobotLiveState {
  197    link: Link;
  198    mode: string | null;
  199    mode_code: number | null;
  200    body_control: string | null;
  201    body_control_code: number | null;
  202    actions: string[];
  203    fall_state: string | null;
  204    recovery_available: boolean | null;
  205    imu: ImuSummary | null;
  206    odometry: OdometrySummary | null;
  207    motors: MotorSummary | null;
  208    /** Absent in snapshots from older backends. */
  209    joints?: JointState[];
  210    joint_layout?: string | null;
  211    topics: RobotTopicStatus[];
  212  }
  213  
  214  export interface Alert {
  215    severity: Severity;
  216    subsystem: string;
  217    message: string;
  218  }
  219  
  220  export interface LocomotionLimits {
  221    vx_max: number;
  222    vy_max: number;
  223    vyaw_max: number;
  224  }
  225  
  226  export interface DashboardSnapshot {
  227    /** Robot that produced this snapshot (source identity, never the active selection). */
  228    robot_id: RobotId;
  229    schema_version: number;
  230    source: DataSource;
  231    server_time: number;
  232    backend: BackendInfo;
  233    connections: Connections;
  234    robot: RobotStatus;
  235    bridge: BridgeStatus;
  236    teleop: TeleopStatus;
  237    robot_state: RobotLiveState;
  238    capabilities: CapabilityStatus[];
  239    health: SystemHealth[];
  240    alerts: Alert[];
  241    limits: LocomotionLimits;
  242  }
  243  
  244  export type LogCategory =
  245    | "backend"
  246    | "runtime"
  247    | "connection"
  248    | "health"
  249    | "teleop"
  250    | "motion"
  251    | "manipulation"
  252    | "sensor"
  253    | "safety"
  254    | "perception"
  255    | "navigation"
  256    | "ai"
  257    | "replay"
  258    | "configuration"
  259    | "audit";
  260  
  261  /** One dashboard log / audit entry (Stage 30). The first five fields are the original model. */
  262  export interface LogEntry {
  263    seq: number;
  264    timestamp: number;
  265    severity: Severity;
  266    subsystem: string;
  267    /** Plain text (redacted server-side); always rendered as text, never markup. */
  268    message: string;
  269    /** The robot the entry is about; null = a global / backend entry (never the active robot by default). */
  270    robot_id?: RobotId | null;
  271    category?: LogCategory | null;
  272    code?: string | null;
  273    request_id?: string | null;
  274    task_id?: string | null;
  275    session_id?: string | null;
  276    execution_mode?: string | null;
  277    source?: string;
  278    details?: Record<string, unknown>;
  279  }
  280  
  281  /** A robot project's own audit records, normalized read-only (Stage 30). */
  282  export interface NativeAudit {
  283    robot_id: RobotId;
  284    available: boolean;
  285    detail: string;
  286    location: string;
  287    entries: LogEntry[];
  288    truncated: boolean;
  289  }
  290  
  291  /** GET /api/health: backend plus every robot's health (Stage 11). Global: no `robot_id`. */
  292  export interface HealthResponse {
  293    status: string;
  294    version: string;
  295    /** Legacy: data source and ROS link of the runtime owner's feed. */
  296    mode: DataSource;
  297    uptime_s: number;
  298    ros_link: LinkState;
  299    /** Unix epoch milliseconds. */
  300    server_time: number;
  301    backend: BackendHealth;
  302    active_robot_id: RobotId;
  303    runtime_owner_robot_id: RobotId | null;
  304    /** The active robot's health level (the top-bar level). */
  305    level: HealthLevel;
  306    robots: RobotHealthSnapshot[];
  307  }
  308  
  309  /** Teleop command outcome: forwarded to the teleop core (which decides). */
  310  export interface CommandResult extends CommandOutcome {
  311    forwarded: boolean;
  312    source: DataSource;
  313  }
  314  
  315  export interface SystemIdentity {
  316    robot_model: string;
  317    robot_variant: string;
  318    sdk: string;
  319    ros_distro: string;
  320    workstation: string;
  321  }
  322  
  323  export interface DashboardConfig {
  324    /**
  325     * Robot served by the configured feed. Scopes only the robot-specific fields
  326     * (identity, topics, robot_topics, limits, teleop_defaults, watchdog/lease,
  327     * stale thresholds, execution); the rest is global (Stage 05.03).
  328     */
  329    feed_robot_id: RobotId;
  330    version: string;
  331    identity: SystemIdentity;
  332    mode: DataSource;
  333    mock_scenario: string | null;
  334    telemetry_hz: number;
  335    ros_domain_id: number;
  336    ros_namespace: string;
  337    topics: Record<
  338      | "bridge_status"
  339      | "bridge_capabilities"
  340      | "teleop_status"
  341      | "teleop_cmd_vel"
  342      | "teleop_deadman"
  343      | "teleop_execute_enable",
  344      string
  345    >;
  346    limits: LocomotionLimits;
  347    teleop_defaults: Velocity;
  348    teleop_watchdog_ms: number;
  349    deadman_lease_ms: number;
  350    stale_thresholds_ms: Record<string, number>;
  351    log_buffer_size: number;
  352    robot_topics: Record<"low_state" | "robot_states" | "odometer" | "fall_down" | "ai_subtitle", string>;
  353    robot_summary_hz: number;
  354    network: { host: string; port: number; local_only: boolean; rmw_implementation: string | null };
  355    execution: { physical_execution_enabled: boolean; motion_execution_path: boolean; detail: string };
  356  }
  357  
  358  /** Future sensor pages; the backend does not publish sensors yet. */
  359  export interface SensorStatus {
  360    key: string;
  361    label: string;
  362    state: SubsystemState;
  363    rate_hz: number | null;
  364    freshness: Freshness;
  365    detail: string;
  366  }
  367  
  368  /** Frontend <-> backend WebSocket link, measured in the browser. */
  369  export type SocketState = "CONNECTING" | "CONNECTED" | "RECONNECTING" | "DISCONNECTED";
  370  
  371  export interface ConnectionStatus {
  372    socket: SocketState;
  373    /** Consecutive failed attempts since the last successful connection. */
  374    attempt: number;
  375    /** performance.now() timestamp of the next retry, if scheduled. */
  376    nextRetryAt: number | null;
  377    lastError: string | null;
  378  }
  379  
  380  export type TelemetryMessage =
  381    | { type: "hello"; data: { schema_version: number; source: DataSource; robot_id?: RobotId } }
  382    | { type: "snapshot"; data: DashboardSnapshot }
  383    | { type: "logs"; data: LogEntry[] };
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | * Frontend mirror of the backend's stable API models | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 3 | * (dashboard/backend/app/models). Keep in sync with SCHEMA_VERSION there. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 4 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 5 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 6 | // 2: robot-specific payloads carry the source robot_id (Stage 05). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 7 | import type { CommandOutcome } from "./common"; | Statement / continuation | Contributes import type { CommandOutcome } from "./common"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | import type { BackendHealth, HealthLevel, RobotHealthSnapshot } from "./health"; | Statement / continuation | Contributes import type { BackendHealth, HealthLevel, RobotHealthSnapshot } from "./health"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | import type { RobotId } from "./robots"; | Statement / continuation | Contributes import type { RobotId } from "./robots"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 11 | export const SCHEMA_VERSION = 2; | Assignment / declaration | Sets or initializes state with export const SCHEMA_VERSION = 2;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 12 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 13 | export type DataSource = "MOCK" \| "ROS"; | Assignment / declaration | Sets or initializes state with export type DataSource = "MOCK" \| "ROS";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 14 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 15 | export type LinkState = "CONNECTED" \| "DEGRADED" \| "DISCONNECTED" \| "UNKNOWN" \| "MOCK" \| "ERROR"; | Assignment / declaration | Sets or initializes state with export type LinkState = "CONNECTED" \| "DEGRADED" \| "DISCONNECTED" \| "UNKNOWN" \| "MOCK" \| "ERROR";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 16 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 17 | export type SubsystemState = | Statement / continuation | Contributes export type SubsystemState = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | \| "OK" | Statement / continuation | Contributes \| "OK" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | \| "DEGRADED" | Statement / continuation | Contributes \| "DEGRADED" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | \| "STALE" | Statement / continuation | Contributes \| "STALE" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | \| "ERROR" | Statement / continuation | Contributes \| "ERROR" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | \| "OFFLINE" | Statement / continuation | Contributes \| "OFFLINE" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | \| "UNKNOWN" | Statement / continuation | Contributes \| "UNKNOWN" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | \| "NOT_CONFIGURED" | Statement / continuation | Contributes \| "NOT_CONFIGURED" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | \| "MOCK"; | Statement / continuation | Contributes \| "MOCK"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 27 | export type CapabilityState = | Statement / continuation | Contributes export type CapabilityState = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | \| "AVAILABLE" | Statement / continuation | Contributes \| "AVAILABLE" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | \| "UNAVAILABLE" | Statement / continuation | Contributes \| "UNAVAILABLE" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | \| "NOT_CONFIGURED" | Statement / continuation | Contributes \| "NOT_CONFIGURED" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | \| "DRY_RUN" | Statement / continuation | Contributes \| "DRY_RUN" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | \| "ACTIVE" | Statement / continuation | Contributes \| "ACTIVE" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | \| "STALE" | Statement / continuation | Contributes \| "STALE" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | \| "ERROR" | Statement / continuation | Contributes \| "ERROR" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | \| "TEST_LATER"; | Statement / continuation | Contributes \| "TEST_LATER"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | export type ApplicationState = | Statement / continuation | Contributes export type ApplicationState = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | \| "STARTUP" | Statement / continuation | Contributes \| "STARTUP" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | \| "IDLE" | Statement / continuation | Contributes \| "IDLE" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | \| "READY" | Statement / continuation | Contributes \| "READY" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | \| "ACTIVE" | Statement / continuation | Contributes \| "ACTIVE" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | \| "PAUSED" | Statement / continuation | Contributes \| "PAUSED" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | \| "ERROR" | Statement / continuation | Contributes \| "ERROR" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | \| "SHUTDOWN" | Statement / continuation | Contributes \| "SHUTDOWN" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | \| "UNKNOWN"; | Statement / continuation | Contributes \| "UNKNOWN"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | export type ExecutionState = | Statement / continuation | Contributes export type ExecutionState = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | \| "DRY_RUN" | Statement / continuation | Contributes \| "DRY_RUN" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | \| "EXEC_REQUESTED" | Statement / continuation | Contributes \| "EXEC_REQUESTED" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | \| "EXECUTING" | Statement / continuation | Contributes \| "EXECUTING" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | \| "UNAVAILABLE" | Statement / continuation | Contributes \| "UNAVAILABLE" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | \| "STALE" | Statement / continuation | Contributes \| "STALE" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | \| "ERROR"; | Statement / continuation | Contributes \| "ERROR"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 55 | export type TeleopState = | Statement / continuation | Contributes export type TeleopState = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | \| "IDLE" | Statement / continuation | Contributes \| "IDLE" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | \| "DRY_RUN" | Statement / continuation | Contributes \| "DRY_RUN" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | \| "ACTIVE" | Statement / continuation | Contributes \| "ACTIVE" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | \| "STOP_REQUIRED" | Statement / continuation | Contributes \| "STOP_REQUIRED" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | \| "STALE" | Statement / continuation | Contributes \| "STALE" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | \| "UNAVAILABLE" | Statement / continuation | Contributes \| "UNAVAILABLE" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 62 | \| "ERROR"; | Statement / continuation | Contributes \| "ERROR"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 63 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 64 | export type Severity = "DEBUG" \| "INFO" \| "WARN" \| "ERROR" \| "CRITICAL"; | Assignment / declaration | Sets or initializes state with export type Severity = "DEBUG" \| "INFO" \| "WARN" \| "ERROR" \| "CRITICAL";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 65 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 66 | export interface Freshness { | Statement / continuation | Contributes export interface Freshness { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 | received: boolean; | Statement / continuation | Contributes received: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | /** Epoch milliseconds (server wall clock). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 69 | last_update: number \| null; | Statement / continuation | Contributes last_update: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | /** Age at the time the snapshot was built. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 71 | age_ms: number \| null; | Statement / continuation | Contributes age_ms: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 | stale: boolean; | Statement / continuation | Contributes stale: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 | stale_after_ms: number; | Statement / continuation | Contributes stale_after_ms: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 75 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 76 | export interface Link { | Statement / continuation | Contributes export interface Link { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 | state: LinkState; | Statement / continuation | Contributes state: LinkState; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 | detail: string; | Statement / continuation | Contributes detail: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 79 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 80 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 81 | export interface Connections { | Statement / continuation | Contributes export interface Connections { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 82 | backend_ros: Link; | Statement / continuation | Contributes backend_ros: Link; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 83 | ros_robot: Link; | Statement / continuation | Contributes ros_robot: Link; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 85 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 86 | export interface BackendInfo { | Statement / continuation | Contributes export interface BackendInfo { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 87 | version: string; | Statement / continuation | Contributes version: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 | uptime_s: number; | Statement / continuation | Contributes uptime_s: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 89 | mode: DataSource; | Statement / continuation | Contributes mode: DataSource; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 90 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 91 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 92 | export interface Velocity { | Statement / continuation | Contributes export interface Velocity { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 93 | vx: number; | Statement / continuation | Contributes vx: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 94 | vy: number; | Statement / continuation | Contributes vy: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 95 | vyaw: number; | Statement / continuation | Contributes vyaw: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 96 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 97 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 98 | export interface BridgeStatus { | Statement / continuation | Contributes export interface BridgeStatus { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 99 | initialized: boolean \| null; | Statement / continuation | Contributes initialized: boolean \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 100 | execution_enabled: boolean \| null; | Statement / continuation | Contributes execution_enabled: boolean \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 101 | application_state: ApplicationState; | Statement / continuation | Contributes application_state: ApplicationState; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 102 | backend_name: string \| null; | Statement / continuation | Contributes backend_name: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 103 | operation_count: number \| null; | Statement / continuation | Contributes operation_count: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 104 | error: string \| null; | Statement / continuation | Contributes error: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 105 | freshness: Freshness; | Statement / continuation | Contributes freshness: Freshness; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 106 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 107 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 108 | export interface TeleopStatus { | Statement / continuation | Contributes export interface TeleopStatus { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 109 | state: TeleopState; | Statement / continuation | Contributes state: TeleopState; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 110 | valid: boolean \| null; | Statement / continuation | Contributes valid: boolean \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 111 | deadman: boolean \| null; | Statement / continuation | Contributes deadman: boolean \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 112 | execute_requested: boolean \| null; | Statement / continuation | Contributes execute_requested: boolean \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 113 | watchdog_ok: boolean \| null; | Statement / continuation | Contributes watchdog_ok: boolean \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 114 | limits_ok: boolean \| null; | Statement / continuation | Contributes limits_ok: boolean \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 115 | finite: boolean \| null; | Statement / continuation | Contributes finite: boolean \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 116 | stop_required: boolean \| null; | Statement / continuation | Contributes stop_required: boolean \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 117 | dry_run_only: boolean \| null; | Statement / continuation | Contributes dry_run_only: boolean \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 118 | command: Velocity \| null; | Statement / continuation | Contributes command: Velocity \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 119 | reason: string \| null; | Statement / continuation | Contributes reason: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 120 | error: string \| null; | Statement / continuation | Contributes error: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 121 | freshness: Freshness; | Statement / continuation | Contributes freshness: Freshness; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 122 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 123 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 124 | export interface CapabilityStatus { | Statement / continuation | Contributes export interface CapabilityStatus { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 125 | key: string; | Statement / continuation | Contributes key: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 126 | label: string; | Statement / continuation | Contributes label: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 127 | state: CapabilityState; | Statement / continuation | Contributes state: CapabilityState; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 128 | detail: string; | Statement / continuation | Contributes detail: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 129 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 130 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 131 | export interface SystemHealth { | Statement / continuation | Contributes export interface SystemHealth { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 132 | key: string; | Statement / continuation | Contributes key: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 133 | label: string; | Statement / continuation | Contributes label: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 134 | state: SubsystemState; | Statement / continuation | Contributes state: SubsystemState; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 135 | detail: string; | Statement / continuation | Contributes detail: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 136 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 137 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 138 | export interface RobotStatus { | Statement / continuation | Contributes export interface RobotStatus { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 139 | link: Link; | Statement / continuation | Contributes link: Link; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 140 | sdk: SubsystemState; | Statement / continuation | Contributes sdk: SubsystemState; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 141 | sdk_detail: string; | Statement / continuation | Contributes sdk_detail: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 142 | application_state: ApplicationState; | Statement / continuation | Contributes application_state: ApplicationState; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 143 | /** null = not published by the bridge yet. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 144 | robot_mode: string \| null; | Statement / continuation | Contributes robot_mode: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 145 | execution: ExecutionState; | Statement / continuation | Contributes execution: ExecutionState; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 146 | uptime_s: number \| null; | Statement / continuation | Contributes uptime_s: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 147 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 148 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 149 | export interface ImuSummary { | Statement / continuation | Contributes export interface ImuSummary { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 150 | /** Radians, as published by the robot. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 151 | roll: number \| null; | Statement / continuation | Contributes roll: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 152 | pitch: number \| null; | Statement / continuation | Contributes pitch: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 153 | yaw: number \| null; | Statement / continuation | Contributes yaw: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 154 | gyro: (number \| null)[]; | Call, signature or argument list | Uses gyro: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | gyro: |
| 155 | acc: (number \| null)[]; | Call, signature or argument list | Uses acc: in this statement or declaration. | The body/call context determines whether this runs now or defines an interface. | acc: |
| 156 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 157 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 158 | export interface OdometrySummary { | Statement / continuation | Contributes export interface OdometrySummary { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 159 | x: number \| null; | Statement / continuation | Contributes x: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 160 | y: number \| null; | Statement / continuation | Contributes y: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 161 | theta: number \| null; | Statement / continuation | Contributes theta: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 162 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 163 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 164 | export interface MotorSummary { | Statement / continuation | Contributes export interface MotorSummary { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 165 | count: number; | Statement / continuation | Contributes count: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 166 | max_temp_c: number \| null; | Statement / continuation | Contributes max_temp_c: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 167 | mean_temp_c: number \| null; | Statement / continuation | Contributes mean_temp_c: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 168 | hottest_index: number \| null; | Statement / continuation | Contributes hottest_index: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 169 | lost_total: number \| null; | Statement / continuation | Contributes lost_total: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 170 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 171 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 172 | /** One motor from /low_state (rad, rad/s, Nm, degrees C as published). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 173 | export interface JointState { | Statement / continuation | Contributes export interface JointState { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 174 | index: number; | Statement / continuation | Contributes index: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 175 | /** From the SDK T2 joint table; null when the layout is not recognised. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 176 | name: string \| null; | Statement / continuation | Contributes name: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 177 | q: number \| null; | Statement / continuation | Contributes q: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 178 | dq: number \| null; | Statement / continuation | Contributes dq: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 179 | tau: number \| null; | Statement / continuation | Contributes tau: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 180 | temp_c: number \| null; | Statement / continuation | Contributes temp_c: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 181 | lost: number \| null; | Statement / continuation | Contributes lost: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 182 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 183 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 184 | export type RobotTopicKey = "low_state" \| "robot_states" \| "odometer" \| "fall_down"; | Assignment / declaration | Sets or initializes state with export type RobotTopicKey = "low_state" \| "robot_states" \| "odometer" \| "fall_down";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 185 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 186 | export interface RobotTopicStatus { | Statement / continuation | Contributes export interface RobotTopicStatus { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 187 | key: RobotTopicKey; | Statement / continuation | Contributes key: RobotTopicKey; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 188 | topic: string; | Statement / continuation | Contributes topic: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 189 | rate_hz: number \| null; | Statement / continuation | Contributes rate_hz: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 190 | error: string \| null; | Statement / continuation | Contributes error: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 191 | /** stale_after_ms === 0 marks an event topic (never stale). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 192 | freshness: Freshness; | Statement / continuation | Contributes freshness: Freshness; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 193 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 194 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 195 | /** Robot state read directly from the robot's own ROS 2 topics. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 196 | export interface RobotLiveState { | Statement / continuation | Contributes export interface RobotLiveState { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 197 | link: Link; | Statement / continuation | Contributes link: Link; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 198 | mode: string \| null; | Statement / continuation | Contributes mode: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 199 | mode_code: number \| null; | Statement / continuation | Contributes mode_code: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 200 | body_control: string \| null; | Statement / continuation | Contributes body_control: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 201 | body_control_code: number \| null; | Statement / continuation | Contributes body_control_code: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 202 | actions: string[]; | Statement / continuation | Contributes actions: string[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 203 | fall_state: string \| null; | Statement / continuation | Contributes fall_state: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 204 | recovery_available: boolean \| null; | Statement / continuation | Contributes recovery_available: boolean \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 205 | imu: ImuSummary \| null; | Statement / continuation | Contributes imu: ImuSummary \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 206 | odometry: OdometrySummary \| null; | Statement / continuation | Contributes odometry: OdometrySummary \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 207 | motors: MotorSummary \| null; | Statement / continuation | Contributes motors: MotorSummary \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 208 | /** Absent in snapshots from older backends. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 209 | joints?: JointState[]; | Statement / continuation | Contributes joints?: JointState[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 210 | joint_layout?: string \| null; | Statement / continuation | Contributes joint_layout?: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 211 | topics: RobotTopicStatus[]; | Statement / continuation | Contributes topics: RobotTopicStatus[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 212 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 213 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 214 | export interface Alert { | Statement / continuation | Contributes export interface Alert { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 215 | severity: Severity; | Statement / continuation | Contributes severity: Severity; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 216 | subsystem: string; | Statement / continuation | Contributes subsystem: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 217 | message: string; | Statement / continuation | Contributes message: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 218 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 219 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 220 | export interface LocomotionLimits { | Statement / continuation | Contributes export interface LocomotionLimits { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 221 | vx_max: number; | Statement / continuation | Contributes vx_max: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 222 | vy_max: number; | Statement / continuation | Contributes vy_max: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 223 | vyaw_max: number; | Statement / continuation | Contributes vyaw_max: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 224 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 225 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 226 | export interface DashboardSnapshot { | Statement / continuation | Contributes export interface DashboardSnapshot { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 227 | /** Robot that produced this snapshot (source identity, never the active selection). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 228 | robot_id: RobotId; | Statement / continuation | Contributes robot_id: RobotId; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 229 | schema_version: number; | Statement / continuation | Contributes schema_version: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 230 | source: DataSource; | Statement / continuation | Contributes source: DataSource; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 231 | server_time: number; | Statement / continuation | Contributes server_time: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 232 | backend: BackendInfo; | Statement / continuation | Contributes backend: BackendInfo; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 233 | connections: Connections; | Statement / continuation | Contributes connections: Connections; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 234 | robot: RobotStatus; | Statement / continuation | Contributes robot: RobotStatus; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 235 | bridge: BridgeStatus; | Statement / continuation | Contributes bridge: BridgeStatus; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 236 | teleop: TeleopStatus; | Statement / continuation | Contributes teleop: TeleopStatus; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 237 | robot_state: RobotLiveState; | Statement / continuation | Contributes robot_state: RobotLiveState; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 238 | capabilities: CapabilityStatus[]; | Statement / continuation | Contributes capabilities: CapabilityStatus[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 239 | health: SystemHealth[]; | Statement / continuation | Contributes health: SystemHealth[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 240 | alerts: Alert[]; | Statement / continuation | Contributes alerts: Alert[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 241 | limits: LocomotionLimits; | Statement / continuation | Contributes limits: LocomotionLimits; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 242 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 243 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 244 | export type LogCategory = | Statement / continuation | Contributes export type LogCategory = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 245 | \| "backend" | Statement / continuation | Contributes \| "backend" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 246 | \| "runtime" | Statement / continuation | Contributes \| "runtime" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 247 | \| "connection" | Statement / continuation | Contributes \| "connection" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 248 | \| "health" | Statement / continuation | Contributes \| "health" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 249 | \| "teleop" | Statement / continuation | Contributes \| "teleop" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 250 | \| "motion" | Statement / continuation | Contributes \| "motion" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 251 | \| "manipulation" | Statement / continuation | Contributes \| "manipulation" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 252 | \| "sensor" | Statement / continuation | Contributes \| "sensor" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 253 | \| "safety" | Statement / continuation | Contributes \| "safety" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 254 | \| "perception" | Statement / continuation | Contributes \| "perception" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 255 | \| "navigation" | Statement / continuation | Contributes \| "navigation" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 256 | \| "ai" | Statement / continuation | Contributes \| "ai" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 257 | \| "replay" | Statement / continuation | Contributes \| "replay" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 258 | \| "configuration" | Statement / continuation | Contributes \| "configuration" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 259 | \| "audit"; | Statement / continuation | Contributes \| "audit"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 260 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 261 | /** One dashboard log / audit entry (Stage 30). The first five fields are the original model. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 262 | export interface LogEntry { | Statement / continuation | Contributes export interface LogEntry { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 263 | seq: number; | Statement / continuation | Contributes seq: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 264 | timestamp: number; | Statement / continuation | Contributes timestamp: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 265 | severity: Severity; | Statement / continuation | Contributes severity: Severity; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 266 | subsystem: string; | Statement / continuation | Contributes subsystem: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 267 | /** Plain text (redacted server-side); always rendered as text, never markup. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 268 | message: string; | Statement / continuation | Contributes message: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 269 | /** The robot the entry is about; null = a global / backend entry (never the active robot by default). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 270 | robot_id?: RobotId \| null; | Statement / continuation | Contributes robot_id?: RobotId \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 271 | category?: LogCategory \| null; | Statement / continuation | Contributes category?: LogCategory \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 272 | code?: string \| null; | Statement / continuation | Contributes code?: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 273 | request_id?: string \| null; | Statement / continuation | Contributes request_id?: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 274 | task_id?: string \| null; | Statement / continuation | Contributes task_id?: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 275 | session_id?: string \| null; | Statement / continuation | Contributes session_id?: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 276 | execution_mode?: string \| null; | Statement / continuation | Contributes execution_mode?: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 277 | source?: string; | Statement / continuation | Contributes source?: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 278 | details?: Record&lt;string, unknown&gt;; | Statement / continuation | Contributes details?: Record&lt;string, unknown&gt;; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 279 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 280 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 281 | /** A robot project's own audit records, normalized read-only (Stage 30). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 282 | export interface NativeAudit { | Statement / continuation | Contributes export interface NativeAudit { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 283 | robot_id: RobotId; | Statement / continuation | Contributes robot_id: RobotId; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 284 | available: boolean; | Statement / continuation | Contributes available: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 285 | detail: string; | Statement / continuation | Contributes detail: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 286 | location: string; | Statement / continuation | Contributes location: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 287 | entries: LogEntry[]; | Statement / continuation | Contributes entries: LogEntry[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 288 | truncated: boolean; | Statement / continuation | Contributes truncated: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 289 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 290 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 291 | /** GET /api/health: backend plus every robot's health (Stage 11). Global: no `robot_id`. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 292 | export interface HealthResponse { | Statement / continuation | Contributes export interface HealthResponse { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 293 | status: string; | Statement / continuation | Contributes status: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 294 | version: string; | Statement / continuation | Contributes version: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 295 | /** Legacy: data source and ROS link of the runtime owner's feed. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 296 | mode: DataSource; | Statement / continuation | Contributes mode: DataSource; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 297 | uptime_s: number; | Statement / continuation | Contributes uptime_s: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 298 | ros_link: LinkState; | Statement / continuation | Contributes ros_link: LinkState; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 299 | /** Unix epoch milliseconds. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 300 | server_time: number; | Statement / continuation | Contributes server_time: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 301 | backend: BackendHealth; | Statement / continuation | Contributes backend: BackendHealth; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 302 | active_robot_id: RobotId; | Statement / continuation | Contributes active_robot_id: RobotId; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 303 | runtime_owner_robot_id: RobotId \| null; | Statement / continuation | Contributes runtime_owner_robot_id: RobotId \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 304 | /** The active robot's health level (the top-bar level). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 305 | level: HealthLevel; | Statement / continuation | Contributes level: HealthLevel; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 306 | robots: RobotHealthSnapshot[]; | Statement / continuation | Contributes robots: RobotHealthSnapshot[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 307 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 308 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 309 | /** Teleop command outcome: forwarded to the teleop core (which decides). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 310 | export interface CommandResult extends CommandOutcome { | Statement / continuation | Contributes export interface CommandResult extends CommandOutcome { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 311 | forwarded: boolean; | Statement / continuation | Contributes forwarded: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 312 | source: DataSource; | Statement / continuation | Contributes source: DataSource; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 313 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 314 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 315 | export interface SystemIdentity { | Statement / continuation | Contributes export interface SystemIdentity { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 316 | robot_model: string; | Statement / continuation | Contributes robot_model: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 317 | robot_variant: string; | Statement / continuation | Contributes robot_variant: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 318 | sdk: string; | Statement / continuation | Contributes sdk: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 319 | ros_distro: string; | Statement / continuation | Contributes ros_distro: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 320 | workstation: string; | Statement / continuation | Contributes workstation: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 321 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 322 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 323 | export interface DashboardConfig { | Statement / continuation | Contributes export interface DashboardConfig { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 324 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 325 | * Robot served by the configured feed. Scopes only the robot-specific fields | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 326 | * (identity, topics, robot_topics, limits, teleop_defaults, watchdog/lease, | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 327 | * stale thresholds, execution); the rest is global (Stage 05.03). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 328 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 329 | feed_robot_id: RobotId; | Statement / continuation | Contributes feed_robot_id: RobotId; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 330 | version: string; | Statement / continuation | Contributes version: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 331 | identity: SystemIdentity; | Statement / continuation | Contributes identity: SystemIdentity; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 332 | mode: DataSource; | Statement / continuation | Contributes mode: DataSource; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 333 | mock_scenario: string \| null; | Statement / continuation | Contributes mock_scenario: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 334 | telemetry_hz: number; | Statement / continuation | Contributes telemetry_hz: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 335 | ros_domain_id: number; | Statement / continuation | Contributes ros_domain_id: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 336 | ros_namespace: string; | Statement / continuation | Contributes ros_namespace: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 337 | topics: Record&lt; | Statement / continuation | Contributes topics: Record&lt; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 338 | \| "bridge_status" | Statement / continuation | Contributes \| "bridge_status" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 339 | \| "bridge_capabilities" | Statement / continuation | Contributes \| "bridge_capabilities" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 340 | \| "teleop_status" | Statement / continuation | Contributes \| "teleop_status" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 341 | \| "teleop_cmd_vel" | Statement / continuation | Contributes \| "teleop_cmd_vel" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 342 | \| "teleop_deadman" | Statement / continuation | Contributes \| "teleop_deadman" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 343 | \| "teleop_execute_enable", | Statement / continuation | Contributes \| "teleop_execute_enable", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 344 | string | Statement / continuation | Contributes string to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 345 | &gt;; | Statement / continuation | Contributes &gt;; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 346 | limits: LocomotionLimits; | Statement / continuation | Contributes limits: LocomotionLimits; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 347 | teleop_defaults: Velocity; | Statement / continuation | Contributes teleop_defaults: Velocity; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 348 | teleop_watchdog_ms: number; | Statement / continuation | Contributes teleop_watchdog_ms: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 349 | deadman_lease_ms: number; | Statement / continuation | Contributes deadman_lease_ms: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 350 | stale_thresholds_ms: Record&lt;string, number&gt;; | Statement / continuation | Contributes stale_thresholds_ms: Record&lt;string, number&gt;; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 351 | log_buffer_size: number; | Statement / continuation | Contributes log_buffer_size: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 352 | robot_topics: Record&lt;"low_state" \| "robot_states" \| "odometer" \| "fall_down" \| "ai_subtitle", string&gt;; | Statement / continuation | Contributes robot_topics: Record&lt;"low_state" \| "robot_states" \| "odometer" \| "fall_down" \| "ai_subtitle", string&gt;; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 353 | robot_summary_hz: number; | Statement / continuation | Contributes robot_summary_hz: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 354 | network: { host: string; port: number; local_only: boolean; rmw_implementation: string \| null }; | Statement / continuation | Contributes network: { host: string; port: number; local_only: boolean; rmw_implementation: string \| null }; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 355 | execution: { physical_execution_enabled: boolean; motion_execution_path: boolean; detail: string }; | Statement / continuation | Contributes execution: { physical_execution_enabled: boolean; motion_execution_path: boolean; detail: string }; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 356 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 357 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 358 | /** Future sensor pages; the backend does not publish sensors yet. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 359 | export interface SensorStatus { | Statement / continuation | Contributes export interface SensorStatus { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 360 | key: string; | Statement / continuation | Contributes key: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 361 | label: string; | Statement / continuation | Contributes label: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 362 | state: SubsystemState; | Statement / continuation | Contributes state: SubsystemState; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 363 | rate_hz: number \| null; | Statement / continuation | Contributes rate_hz: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 364 | freshness: Freshness; | Statement / continuation | Contributes freshness: Freshness; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 365 | detail: string; | Statement / continuation | Contributes detail: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 366 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 367 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 368 | /** Frontend &lt;-&gt; backend WebSocket link, measured in the browser. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 369 | export type SocketState = "CONNECTING" \| "CONNECTED" \| "RECONNECTING" \| "DISCONNECTED"; | Assignment / declaration | Sets or initializes state with export type SocketState = "CONNECTING" \| "CONNECTED" \| "RECONNECTING" \| "DISCONNECTED";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 370 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 371 | export interface ConnectionStatus { | Statement / continuation | Contributes export interface ConnectionStatus { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 372 | socket: SocketState; | Statement / continuation | Contributes socket: SocketState; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 373 | /** Consecutive failed attempts since the last successful connection. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 374 | attempt: number; | Statement / continuation | Contributes attempt: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 375 | /** performance.now() timestamp of the next retry, if scheduled. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 376 | nextRetryAt: number \| null; | Statement / continuation | Contributes nextRetryAt: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 377 | lastError: string \| null; | Statement / continuation | Contributes lastError: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 378 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 379 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 380 | export type TelemetryMessage = | Statement / continuation | Contributes export type TelemetryMessage = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 381 | \| { type: "hello"; data: { schema_version: number; source: DataSource; robot_id?: RobotId } } | Statement / continuation | Contributes \| { type: "hello"; data: { schema_version: number; source: DataSource; robot_id?: RobotId } } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 382 | \| { type: "snapshot"; data: DashboardSnapshot } | Statement / continuation | Contributes \| { type: "snapshot"; data: DashboardSnapshot } to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 383 | \| { type: "logs"; data: LogEntry[] }; | Statement / continuation | Contributes \| { type: "logs"; data: LogEntry[] }; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |

<a id="f-bdeade97c5b061"></a>

#### 10.687 Booster_T2/dashboard/frontend/src/types/audio.ts

- Package and format — · typescript · browser / Node.js build. 28 lines.
- Role audio — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```typescript
    1  /**
    2   * A robot's microphone (backend app/models/audio.py): `GET /api/robots/{robot_id}/audio`.
    3   * `monitor=true` holds a capture session on the robot's audio service (it closes a
    4   * few seconds after the last monitored read); without it nothing is opened.
    5   */
    6  import type { RobotId } from "./robots";
    7  
    8  export type AudioStreamState = "IDLE" | "CONNECTING" | "LIVE" | "STALE" | "UNAVAILABLE" | "ERROR";
    9  
   10  export interface AudioStatus {
   11    robot_id: RobotId;
   12    available: boolean;
   13    state: AudioStreamState;
   14    detail: string;
   15    service: string;
   16    topic: string | null;
   17    session_id: number | null;
   18    sample_rate: number | null;
   19    channels: number | null;
   20    frames: number;
   21    fps: number | null;
   22    age_ms: number | null;
   23    /** Level of the last ~200 ms in dBFS (-120 = digital silence); null without frames. */
   24    level_dbfs: number | null;
   25    peak_dbfs: number | null;
   26    /** Endless 16-bit WAV of the live stream (opening it holds the session); null when unavailable. */
   27    stream_url: string | null;
   28  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | * A robot's microphone (backend app/models/audio.py): `GET /api/robots/{robot_id}/audio`. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 3 | * `monitor=true` holds a capture session on the robot's audio service (it closes a | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 4 | * few seconds after the last monitored read); without it nothing is opened. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 5 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 6 | import type { RobotId } from "./robots"; | Statement / continuation | Contributes import type { RobotId } from "./robots"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 8 | export type AudioStreamState = "IDLE" \| "CONNECTING" \| "LIVE" \| "STALE" \| "UNAVAILABLE" \| "ERROR"; | Assignment / declaration | Sets or initializes state with export type AudioStreamState = "IDLE" \| "CONNECTING" \| "LIVE" \| "STALE" \| "UNAVAILABLE" \| "ERROR";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 9 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 10 | export interface AudioStatus { | Statement / continuation | Contributes export interface AudioStatus { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | robot_id: RobotId; | Statement / continuation | Contributes robot_id: RobotId; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | available: boolean; | Statement / continuation | Contributes available: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | state: AudioStreamState; | Statement / continuation | Contributes state: AudioStreamState; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | detail: string; | Statement / continuation | Contributes detail: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | service: string; | Statement / continuation | Contributes service: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | topic: string \| null; | Statement / continuation | Contributes topic: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | session_id: number \| null; | Statement / continuation | Contributes session_id: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | sample_rate: number \| null; | Statement / continuation | Contributes sample_rate: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | channels: number \| null; | Statement / continuation | Contributes channels: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | frames: number; | Statement / continuation | Contributes frames: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | fps: number \| null; | Statement / continuation | Contributes fps: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | age_ms: number \| null; | Statement / continuation | Contributes age_ms: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | /** Level of the last ~200 ms in dBFS (-120 = digital silence); null without frames. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 24 | level_dbfs: number \| null; | Statement / continuation | Contributes level_dbfs: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | peak_dbfs: number \| null; | Statement / continuation | Contributes peak_dbfs: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | /** Endless 16-bit WAV of the live stream (opening it holds the session); null when unavailable. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 27 | stream_url: string \| null; | Statement / continuation | Contributes stream_url: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-6dafc449f8345d"></a>

#### 10.688 Booster_T2/dashboard/frontend/src/types/cameras.ts

- Package and format — · typescript · browser / Node.js build. 35 lines.
- Role cameras — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```typescript
    1  /** A robot's camera streams (Teleop camera panels), from `GET /api/robots/{robot_id}/cameras`. */
    2  
    3  export type CameraStreamState = "LIVE" | "STALE" | "WAITING" | "ERROR";
    4  
    5  export interface CameraStream {
    6    key: string;
    7    label: string;
    8    kind: "color" | "depth" | string;
    9    topic: string;
   10    /** The camera this stream belongs to (from the topic path), e.g. "head". */
   11    camera: string;
   12    camera_label: string;
   13    position: "head" | "waist" | "other" | string;
   14    state: CameraStreamState;
   15    detail: string;
   16    fps: number | null;
   17    age_ms: number | null;
   18    width: number | null;
   19    height: number | null;
   20    encoding: string | null;
   21    /** COMPRESSED: JPEG / PNG shown over MJPEG; RAW: pixel bytes drawn on a canvas; null before the first frame. */
   22    media: "COMPRESSED" | "RAW" | null;
   23    /** Latest frame as the robot sent it (RAW: layout in the X-Image-* headers). */
   24    frame_url: string;
   25    /** MJPEG stream of a COMPRESSED stream; null for RAW. */
   26    stream_url: string | null;
   27  }
   28  
   29  export interface CameraList {
   30    robot_id: string;
   31    /** Whether this robot's camera images reach the dashboard at all. */
   32    available: boolean;
   33    detail: string;
   34    cameras: CameraStream[];
   35  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | /** A robot's camera streams (Teleop camera panels), from `GET /api/robots/{robot_id}/cameras`. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 3 | export type CameraStreamState = "LIVE" \| "STALE" \| "WAITING" \| "ERROR"; | Assignment / declaration | Sets or initializes state with export type CameraStreamState = "LIVE" \| "STALE" \| "WAITING" \| "ERROR";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 4 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 5 | export interface CameraStream { | Statement / continuation | Contributes export interface CameraStream { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 6 | key: string; | Statement / continuation | Contributes key: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 7 | label: string; | Statement / continuation | Contributes label: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | kind: "color" \| "depth" \| string; | Statement / continuation | Contributes kind: "color" \| "depth" \| string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | topic: string; | Statement / continuation | Contributes topic: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | /** The camera this stream belongs to (from the topic path), e.g. "head". */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 11 | camera: string; | Statement / continuation | Contributes camera: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | camera_label: string; | Statement / continuation | Contributes camera_label: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | position: "head" \| "waist" \| "other" \| string; | Statement / continuation | Contributes position: "head" \| "waist" \| "other" \| string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | state: CameraStreamState; | Statement / continuation | Contributes state: CameraStreamState; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | detail: string; | Statement / continuation | Contributes detail: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | fps: number \| null; | Statement / continuation | Contributes fps: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | age_ms: number \| null; | Statement / continuation | Contributes age_ms: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | width: number \| null; | Statement / continuation | Contributes width: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | height: number \| null; | Statement / continuation | Contributes height: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | encoding: string \| null; | Statement / continuation | Contributes encoding: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | /** COMPRESSED: JPEG / PNG shown over MJPEG; RAW: pixel bytes drawn on a canvas; null before the first frame. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 22 | media: "COMPRESSED" \| "RAW" \| null; | Statement / continuation | Contributes media: "COMPRESSED" \| "RAW" \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | /** Latest frame as the robot sent it (RAW: layout in the X-Image-* headers). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 24 | frame_url: string; | Statement / continuation | Contributes frame_url: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | /** MJPEG stream of a COMPRESSED stream; null for RAW. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 26 | stream_url: string \| null; | Statement / continuation | Contributes stream_url: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | export interface CameraList { | Statement / continuation | Contributes export interface CameraList { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | robot_id: string; | Statement / continuation | Contributes robot_id: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | /** Whether this robot's camera images reach the dashboard at all. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 32 | available: boolean; | Statement / continuation | Contributes available: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | detail: string; | Statement / continuation | Contributes detail: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | cameras: CameraStream[]; | Statement / continuation | Contributes cameras: CameraStream[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-6c51fc64ab91b8"></a>

#### 10.689 Booster_T2/dashboard/frontend/src/types/common.ts

- Package and format — · typescript · browser / Node.js build. 52 lines.
- Role common — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```typescript
    1  /**
    2   * Mirror of dashboard/backend/app/models/common.py (Stage 06 common API contract).
    3   *
    4   * Errors: every failed /api request returns `{ detail: ApiErrorBody }`.
    5   * Time: wall-clock timestamps are Unix epoch milliseconds.
    6   */
    7  import type { RobotId } from "./robots";
    8  
    9  export type ErrorCode =
   10    | "INVALID_REQUEST"
   11    | "EXPLICIT_ROBOT_REQUIRED"
   12    | "NOT_FOUND"
   13    | "METHOD_NOT_ALLOWED"
   14    | "HTTP_ERROR"
   15    | "LOCAL_ONLY"
   16    | "ROBOT_NOT_FOUND"
   17    | "ROBOT_INTEGRATION_PENDING"
   18    | "ROBOT_UNAVAILABLE"
   19    | "CAPABILITY_UNSUPPORTED"
   20    | "CAPABILITY_UNAVAILABLE"
   21    | "COMMAND_DISABLED"
   22    | "COMMAND_REJECTED"
   23    | "ROBOT_COMMAND_TARGET_MISMATCH"
   24    | "RUNTIME_UNAVAILABLE"
   25    | "MOTION_CONFLICT"
   26    | "REQUEST_ID_CONFLICT"
   27    | "REVISION_CONFLICT";
   28  
   29  export interface ApiErrorBody {
   30    code: ErrorCode;
   31    /** Human-readable reason, shown to the operator. */
   32    message: string;
   33    /** Robot the error is about, when there is one. */
   34    robot_id: RobotId | null;
   35    retryable: boolean;
   36    details: Record<string, unknown> | null;
   37  }
   38  
   39  /** What happens to an accepted command (MOCK: mock feed; DRY_RUN: validated, never executed). */
   40  export type ExecutionMode = "MOCK" | "DRY_RUN" | "PHYSICAL";
   41  
   42  /** Common result of a robot command that passed the backend checks. */
   43  export interface CommandOutcome {
   44    /** Robot that owns the command path that handled the request. */
   45    robot_id: RobotId;
   46    command: string;
   47    accepted: boolean;
   48    execution_mode: ExecutionMode;
   49    /** Client correlation id, echoed from the request. */
   50    request_id: string | null;
   51    message: string;
   52  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | * Mirror of dashboard/backend/app/models/common.py (Stage 06 common API contract). | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 3 | * | Statement / continuation | Contributes * to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 4 | * Errors: every failed /api request returns `{ detail: ApiErrorBody }`. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 5 | * Time: wall-clock timestamps are Unix epoch milliseconds. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 6 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 7 | import type { RobotId } from "./robots"; | Statement / continuation | Contributes import type { RobotId } from "./robots"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | export type ErrorCode = | Statement / continuation | Contributes export type ErrorCode = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | \| "INVALID_REQUEST" | Statement / continuation | Contributes \| "INVALID_REQUEST" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | \| "EXPLICIT_ROBOT_REQUIRED" | Statement / continuation | Contributes \| "EXPLICIT_ROBOT_REQUIRED" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | \| "NOT_FOUND" | Statement / continuation | Contributes \| "NOT_FOUND" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | \| "METHOD_NOT_ALLOWED" | Statement / continuation | Contributes \| "METHOD_NOT_ALLOWED" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | \| "HTTP_ERROR" | Statement / continuation | Contributes \| "HTTP_ERROR" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | \| "LOCAL_ONLY" | Statement / continuation | Contributes \| "LOCAL_ONLY" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | \| "ROBOT_NOT_FOUND" | Statement / continuation | Contributes \| "ROBOT_NOT_FOUND" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | \| "ROBOT_INTEGRATION_PENDING" | Statement / continuation | Contributes \| "ROBOT_INTEGRATION_PENDING" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | \| "ROBOT_UNAVAILABLE" | Statement / continuation | Contributes \| "ROBOT_UNAVAILABLE" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | \| "CAPABILITY_UNSUPPORTED" | Statement / continuation | Contributes \| "CAPABILITY_UNSUPPORTED" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | \| "CAPABILITY_UNAVAILABLE" | Statement / continuation | Contributes \| "CAPABILITY_UNAVAILABLE" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | \| "COMMAND_DISABLED" | Statement / continuation | Contributes \| "COMMAND_DISABLED" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | \| "COMMAND_REJECTED" | Statement / continuation | Contributes \| "COMMAND_REJECTED" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | \| "ROBOT_COMMAND_TARGET_MISMATCH" | Statement / continuation | Contributes \| "ROBOT_COMMAND_TARGET_MISMATCH" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | \| "RUNTIME_UNAVAILABLE" | Statement / continuation | Contributes \| "RUNTIME_UNAVAILABLE" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | \| "MOTION_CONFLICT" | Statement / continuation | Contributes \| "MOTION_CONFLICT" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | \| "REQUEST_ID_CONFLICT" | Statement / continuation | Contributes \| "REQUEST_ID_CONFLICT" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | \| "REVISION_CONFLICT"; | Statement / continuation | Contributes \| "REVISION_CONFLICT"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 29 | export interface ApiErrorBody { | Statement / continuation | Contributes export interface ApiErrorBody { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | code: ErrorCode; | Statement / continuation | Contributes code: ErrorCode; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | /** Human-readable reason, shown to the operator. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 32 | message: string; | Statement / continuation | Contributes message: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | /** Robot the error is about, when there is one. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 34 | robot_id: RobotId \| null; | Statement / continuation | Contributes robot_id: RobotId \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | retryable: boolean; | Statement / continuation | Contributes retryable: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | details: Record&lt;string, unknown&gt; \| null; | Statement / continuation | Contributes details: Record&lt;string, unknown&gt; \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 38 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 39 | /** What happens to an accepted command (MOCK: mock feed; DRY_RUN: validated, never executed). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 40 | export type ExecutionMode = "MOCK" \| "DRY_RUN" \| "PHYSICAL"; | Assignment / declaration | Sets or initializes state with export type ExecutionMode = "MOCK" \| "DRY_RUN" \| "PHYSICAL";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 41 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 42 | /** Common result of a robot command that passed the backend checks. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 43 | export interface CommandOutcome { | Statement / continuation | Contributes export interface CommandOutcome { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | /** Robot that owns the command path that handled the request. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 45 | robot_id: RobotId; | Statement / continuation | Contributes robot_id: RobotId; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 46 | command: string; | Statement / continuation | Contributes command: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 47 | accepted: boolean; | Statement / continuation | Contributes accepted: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | execution_mode: ExecutionMode; | Statement / continuation | Contributes execution_mode: ExecutionMode; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | /** Client correlation id, echoed from the request. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 50 | request_id: string \| null; | Statement / continuation | Contributes request_id: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | message: string; | Statement / continuation | Contributes message: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-a73586c94bef0a"></a>

#### 10.690 Booster_T2/dashboard/frontend/src/types/config.ts

- Package and format — · typescript · browser / Node.js build. 101 lines.
- Role config — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```typescript
    1  /** Robot-neutral configuration (Stage 31). Mirror of dashboard/backend/app/models/config.py. */
    2  import type { RobotId } from "./robots";
    3  
    4  export type ConfigDomain = "dashboard" | "common" | "booster_t2" | "unitree_r1" | "protected";
    5  export type FieldType = "int" | "float" | "bool" | "str" | "enum" | "path";
    6  export type ValueSource = "default" | "environment" | "persisted" | "runtime" | "code";
    7  export type ConfigValue = string | number | boolean | null;
    8  
    9  export interface ConfigField {
   10    key: string;
   11    domain: ConfigDomain;
   12    robot_id: RobotId | null;
   13    label: string;
   14    description: string;
   15    type: FieldType;
   16    effective_value: ConfigValue;
   17    configured_value: ConfigValue;
   18    default_value: ConfigValue;
   19    source: ValueSource;
   20    units: string | null;
   21    editable: boolean;
   22    restart_required: boolean;
   23    pending_restart: boolean;
   24    persistable: boolean;
   25    sensitive: boolean;
   26    env: string | null;
   27    enum_values: string[] | null;
   28    minimum: number | null;
   29    maximum: number | null;
   30    pattern: string | null;
   31    read_only_reason: string;
   32  }
   33  
   34  export interface ConfigSection {
   35    domain: ConfigDomain;
   36    robot_id: RobotId | null;
   37    label: string;
   38    fields: ConfigField[];
   39  }
   40  
   41  export interface ConfigIssue {
   42    severity: "info" | "warning" | "error";
   43    code: string;
   44    message: string;
   45  }
   46  
   47  export interface PersistenceInfo {
   48    enabled: boolean;
   49    location: string;
   50    loaded: boolean;
   51    detail: string;
   52  }
   53  
   54  export interface ConfigView {
   55    schema_version: number;
   56    revision: number;
   57    sections: ConfigSection[];
   58    issues: ConfigIssue[];
   59    persistence: PersistenceInfo;
   60    browser_local: string[];
   61  }
   62  
   63  export interface RejectedValue {
   64    key: string;
   65    reason: "unknown" | "protected" | "read_only" | "invalid" | "environment_owned";
   66    detail: string;
   67  }
   68  
   69  export interface ConfigChangeResult {
   70    revision: number;
   71    applied: string[];
   72    pending_restart: string[];
   73    environment_overridden: string[];
   74    view: ConfigView;
   75  }
   76  
   77  /** Stage 32: persisted settings that are safe to move (no secret, runtime fact or safety state). */
   78  export interface ConfigExport {
   79    schema_version: number;
   80    revision: number;
   81    exported_at: string;
   82    values: Record<string, Record<string, ConfigValue>>;
   83  }
   84  
   85  export interface ImportChange {
   86    key: string;
   87    current: ConfigValue;
   88    new: ConfigValue;
   89    restart_required: boolean;
   90    environment_overridden: boolean;
   91  }
   92  
   93  /** What an import would do; a preview changes nothing. */
   94  export interface ConfigImportPreview {
   95    schema_version: number;
   96    migrated_from: number | null;
   97    changes: ImportChange[];
   98    unchanged: string[];
   99    rejected: RejectedValue[];
  100    can_apply: boolean;
  101  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | /** Robot-neutral configuration (Stage 31). Mirror of dashboard/backend/app/models/config.py. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | import type { RobotId } from "./robots"; | Statement / continuation | Contributes import type { RobotId } from "./robots"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 3 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 4 | export type ConfigDomain = "dashboard" \| "common" \| "booster_t2" \| "unitree_r1" \| "protected"; | Assignment / declaration | Sets or initializes state with export type ConfigDomain = "dashboard" \| "common" \| "booster_t2" \| "unitree_r1" \| "protected";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 5 | export type FieldType = "int" \| "float" \| "bool" \| "str" \| "enum" \| "path"; | Assignment / declaration | Sets or initializes state with export type FieldType = "int" \| "float" \| "bool" \| "str" \| "enum" \| "path";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 6 | export type ValueSource = "default" \| "environment" \| "persisted" \| "runtime" \| "code"; | Assignment / declaration | Sets or initializes state with export type ValueSource = "default" \| "environment" \| "persisted" \| "runtime" \| "code";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 7 | export type ConfigValue = string \| number \| boolean \| null; | Assignment / declaration | Sets or initializes state with export type ConfigValue = string \| number \| boolean \| null;. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 8 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 9 | export interface ConfigField { | Statement / continuation | Contributes export interface ConfigField { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | key: string; | Statement / continuation | Contributes key: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | domain: ConfigDomain; | Statement / continuation | Contributes domain: ConfigDomain; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | robot_id: RobotId \| null; | Statement / continuation | Contributes robot_id: RobotId \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 13 | label: string; | Statement / continuation | Contributes label: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | description: string; | Statement / continuation | Contributes description: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | type: FieldType; | Statement / continuation | Contributes type: FieldType; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | effective_value: ConfigValue; | Statement / continuation | Contributes effective_value: ConfigValue; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | configured_value: ConfigValue; | Statement / continuation | Contributes configured_value: ConfigValue; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | default_value: ConfigValue; | Statement / continuation | Contributes default_value: ConfigValue; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | source: ValueSource; | Statement / continuation | Contributes source: ValueSource; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | units: string \| null; | Statement / continuation | Contributes units: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | editable: boolean; | Statement / continuation | Contributes editable: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | restart_required: boolean; | Statement / continuation | Contributes restart_required: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | pending_restart: boolean; | Statement / continuation | Contributes pending_restart: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | persistable: boolean; | Statement / continuation | Contributes persistable: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | sensitive: boolean; | Statement / continuation | Contributes sensitive: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | env: string \| null; | Statement / continuation | Contributes env: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 27 | enum_values: string[] \| null; | Statement / continuation | Contributes enum_values: string[] \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 28 | minimum: number \| null; | Statement / continuation | Contributes minimum: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | maximum: number \| null; | Statement / continuation | Contributes maximum: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | pattern: string \| null; | Statement / continuation | Contributes pattern: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | read_only_reason: string; | Statement / continuation | Contributes read_only_reason: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 33 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 34 | export interface ConfigSection { | Statement / continuation | Contributes export interface ConfigSection { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | domain: ConfigDomain; | Statement / continuation | Contributes domain: ConfigDomain; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 36 | robot_id: RobotId \| null; | Statement / continuation | Contributes robot_id: RobotId \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 37 | label: string; | Statement / continuation | Contributes label: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | fields: ConfigField[]; | Statement / continuation | Contributes fields: ConfigField[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 40 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 41 | export interface ConfigIssue { | Statement / continuation | Contributes export interface ConfigIssue { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | severity: "info" \| "warning" \| "error"; | Statement / continuation | Contributes severity: "info" \| "warning" \| "error"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | code: string; | Statement / continuation | Contributes code: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 44 | message: string; | Statement / continuation | Contributes message: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | export interface PersistenceInfo { | Statement / continuation | Contributes export interface PersistenceInfo { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 48 | enabled: boolean; | Statement / continuation | Contributes enabled: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 49 | location: string; | Statement / continuation | Contributes location: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 50 | loaded: boolean; | Statement / continuation | Contributes loaded: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 51 | detail: string; | Statement / continuation | Contributes detail: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 53 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 54 | export interface ConfigView { | Statement / continuation | Contributes export interface ConfigView { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | schema_version: number; | Statement / continuation | Contributes schema_version: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 56 | revision: number; | Statement / continuation | Contributes revision: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | sections: ConfigSection[]; | Statement / continuation | Contributes sections: ConfigSection[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | issues: ConfigIssue[]; | Statement / continuation | Contributes issues: ConfigIssue[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 59 | persistence: PersistenceInfo; | Statement / continuation | Contributes persistence: PersistenceInfo; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 60 | browser_local: string[]; | Statement / continuation | Contributes browser_local: string[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 61 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 62 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 63 | export interface RejectedValue { | Statement / continuation | Contributes export interface RejectedValue { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 64 | key: string; | Statement / continuation | Contributes key: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 65 | reason: "unknown" \| "protected" \| "read_only" \| "invalid" \| "environment_owned"; | Statement / continuation | Contributes reason: "unknown" \| "protected" \| "read_only" \| "invalid" \| "environment_owned"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 66 | detail: string; | Statement / continuation | Contributes detail: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 67 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 68 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 69 | export interface ConfigChangeResult { | Statement / continuation | Contributes export interface ConfigChangeResult { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | revision: number; | Statement / continuation | Contributes revision: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | applied: string[]; | Statement / continuation | Contributes applied: string[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 | pending_restart: string[]; | Statement / continuation | Contributes pending_restart: string[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 | environment_overridden: string[]; | Statement / continuation | Contributes environment_overridden: string[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | view: ConfigView; | Statement / continuation | Contributes view: ConfigView; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 76 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 77 | /** Stage 32: persisted settings that are safe to move (no secret, runtime fact or safety state). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 78 | export interface ConfigExport { | Statement / continuation | Contributes export interface ConfigExport { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 79 | schema_version: number; | Statement / continuation | Contributes schema_version: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 | revision: number; | Statement / continuation | Contributes revision: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 81 | exported_at: string; | Statement / continuation | Contributes exported_at: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 82 | values: Record&lt;string, Record&lt;string, ConfigValue&gt;&gt;; | Statement / continuation | Contributes values: Record&lt;string, Record&lt;string, ConfigValue&gt;&gt;; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 83 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 84 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 85 | export interface ImportChange { | Statement / continuation | Contributes export interface ImportChange { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 86 | key: string; | Statement / continuation | Contributes key: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 87 | current: ConfigValue; | Statement / continuation | Contributes current: ConfigValue; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 | new: ConfigValue; | Statement / continuation | Contributes new: ConfigValue; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 89 | restart_required: boolean; | Statement / continuation | Contributes restart_required: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 90 | environment_overridden: boolean; | Statement / continuation | Contributes environment_overridden: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 91 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 92 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 93 | /** What an import would do; a preview changes nothing. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 94 | export interface ConfigImportPreview { | Statement / continuation | Contributes export interface ConfigImportPreview { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 95 | schema_version: number; | Statement / continuation | Contributes schema_version: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 96 | migrated_from: number \| null; | Statement / continuation | Contributes migrated_from: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 97 | changes: ImportChange[]; | Statement / continuation | Contributes changes: ImportChange[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 98 | unchanged: string[]; | Statement / continuation | Contributes unchanged: string[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 99 | rejected: RejectedValue[]; | Statement / continuation | Contributes rejected: RejectedValue[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 100 | can_apply: boolean; | Statement / continuation | Contributes can_apply: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 101 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-2e1a1410cc67cd"></a>

#### 10.691 Booster_T2/dashboard/frontend/src/types/faces.ts

- Package and format — · typescript · browser / Node.js build. 35 lines.
- Role faces — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```typescript
    1  /**
    2   * Known people of face recognition (backend app/models/faces.py): `/api/faces`.
    3   * Unknown faces are saved as "Person N" while Face Names runs on the Perception
    4   * page; the Face Recognition tab renames, merges and deletes them.
    5   */
    6  
    7  export interface FaceSample {
    8    id: number;
    9    /** "auto" (saved while Face Names ran) or "photo" (imported from the faces folder). */
   10    source: string;
   11    created_at: number;
   12    /** JPEG of the aligned face crop. */
   13    url: string;
   14  }
   15  
   16  export interface KnownPerson {
   17    id: number;
   18    name: string;
   19    /** Still the automatic "Person N" name. */
   20    auto: boolean;
   21    created_at: number;
   22    updated_at: number;
   23    last_seen: number | null;
   24    seen_count: number;
   25    samples: FaceSample[];
   26  }
   27  
   28  export interface KnownPeople {
   29    people: KnownPerson[];
   30    /** Unknown faces are saved as new people while Face Names runs. */
   31    auto_save: boolean;
   32    total_samples: number;
   33    faces_dir: string;
   34    database: string;
   35  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | * Known people of face recognition (backend app/models/faces.py): `/api/faces`. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 3 | * Unknown faces are saved as "Person N" while Face Names runs on the Perception | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 4 | * page; the Face Recognition tab renames, merges and deletes them. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 5 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 6 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 7 | export interface FaceSample { | Statement / continuation | Contributes export interface FaceSample { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | id: number; | Statement / continuation | Contributes id: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | /** "auto" (saved while Face Names ran) or "photo" (imported from the faces folder). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 10 | source: string; | Statement / continuation | Contributes source: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 | created_at: number; | Statement / continuation | Contributes created_at: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 12 | /** JPEG of the aligned face crop. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 13 | url: string; | Statement / continuation | Contributes url: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 15 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 16 | export interface KnownPerson { | Statement / continuation | Contributes export interface KnownPerson { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | id: number; | Statement / continuation | Contributes id: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | name: string; | Statement / continuation | Contributes name: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | /** Still the automatic "Person N" name. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 20 | auto: boolean; | Statement / continuation | Contributes auto: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | created_at: number; | Statement / continuation | Contributes created_at: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 | updated_at: number; | Statement / continuation | Contributes updated_at: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 23 | last_seen: number \| null; | Statement / continuation | Contributes last_seen: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 24 | seen_count: number; | Statement / continuation | Contributes seen_count: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 25 | samples: FaceSample[]; | Statement / continuation | Contributes samples: FaceSample[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 26 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | export interface KnownPeople { | Statement / continuation | Contributes export interface KnownPeople { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | people: KnownPerson[]; | Statement / continuation | Contributes people: KnownPerson[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | /** Unknown faces are saved as new people while Face Names runs. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 31 | auto_save: boolean; | Statement / continuation | Contributes auto_save: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | total_samples: number; | Statement / continuation | Contributes total_samples: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | faces_dir: string; | Statement / continuation | Contributes faces_dir: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 34 | database: string; | Statement / continuation | Contributes database: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-dbc368c3557470"></a>

#### 10.692 Booster_T2/dashboard/frontend/src/types/health.ts

- Package and format — · typescript · browser / Node.js build. 127 lines.
- Role health — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Frontend import, tooling or test.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```typescript
    1  /**
    2   * Mirror of backend app/models/runtime.py (Stage 10) and app/models/health.py
    3   * (Stage 11). Runtime state, connection state and health level are separate
    4   * vocabularies; see docs/stage10_runtime_connection_manager.md and
    5   * docs/stage11_global_health_status.md.
    6   */
    7  import type { DataSource, Freshness, Severity } from "./api";
    8  import type { ErrorCode, ExecutionMode } from "./common";
    9  import type { CapabilityKey, CapabilitySupport, RobotId, RobotIntegrationState } from "./robots";
   10  import type { ConnectionState } from "./uiStates";
   11  
   12  /** Lifecycle of a robot's runtime in the backend process (Stage 10). */
   13  export type RuntimeState =
   14    | "UNLOADED"
   15    | "LOADING"
   16    | "LOADED"
   17    | "STARTING"
   18    | "RUNNING"
   19    | "STOPPING"
   20    | "UNAVAILABLE"
   21    | "FAILED";
   22  
   23  export type HealthLevel = "HEALTHY" | "DEGRADED" | "UNHEALTHY" | "UNKNOWN";
   24  
   25  /** The one word the shell shows for a robot (Stage 11). */
   26  export type RobotSummaryState = ConnectionState | "INTEGRATION_PENDING" | "UNAVAILABLE";
   27  
   28  export interface ConnectionHop {
   29    key: string;
   30    label: string;
   31    state: ConnectionState;
   32    detail: string;
   33    /** Commands travel this hop (Stage 21); only command-path hops decide movement permission. */
   34    command_path?: boolean;
   35  }
   36  
   37  export interface RobotIssue {
   38    code: string;
   39    severity: Severity;
   40    message: string;
   41    subsystem: string;
   42    retryable: boolean;
   43    /** Unix epoch milliseconds when observed. */
   44    timestamp: number;
   45  }
   46  
   47  /** GET /api/robots/{robot_id}/runtime. */
   48  /** "movement" (teleop motion, physical motions), "stop" (teleop STOP), "software" (dry run, simulation). */
   49  export type CommandKind = "movement" | "stop" | "software";
   50  
   51  export interface CommandPermission {
   52    kind: CommandKind;
   53    allowed: boolean;
   54    code: ErrorCode | null;
   55    /** Structured reason: robot_offline, telemetry_stale, connecting, runtime_failed, switching, ... */
   56    reason: string | null;
   57    message: string | null;
   58  }
   59  
   60  /** The backend's permission for one command kind (Stage 21); falls back to `commands_enabled` for movement. */
   61  export function commandPermission(runtime: RobotRuntimeSnapshot, kind: CommandKind): { allowed: boolean; reason: string | null; message: string | null } {
   62    const p = runtime.command_permissions?.find((x) => x.kind === kind);
   63    if (p) return { allowed: p.allowed, reason: p.reason, message: p.message };
   64    return { allowed: runtime.commands_enabled, reason: null, message: runtime.command_block_reason };
   65  }
   66  
   67  export interface RobotRuntimeSnapshot {
   68    robot_id: RobotId;
   69    server_time: number;
   70    selected: boolean;
   71    runtime_owner: boolean;
   72    adapter_attached: boolean;
   73    runtime_state: RuntimeState;
   74    runtime_loaded: boolean;
   75    /** null: not applicable (mock feed) or unknown. */
   76    transport_initialized: boolean | null;
   77    state_reception_started: boolean | null;
   78    connection_state: ConnectionState;
   79    hops: ConnectionHop[];
   80    telemetry: Freshness | null;
   81    commands_enabled: boolean;
   82    command_block_code: ErrorCode | null;
   83    command_block_reason: string | null;
   84    /** Stage 21: whether each kind of command is accepted now, from the one backend command policy. */
   85    command_permissions?: CommandPermission[];
   86    physical_commands_enabled: boolean;
   87    data_source: DataSource | null;
   88    execution_mode: ExecutionMode | null;
   89    releasable: boolean;
   90    release_detail: string | null;
   91    detail: string;
   92    last_transition: number | null;
   93    error: string | null;
   94  }
   95  
   96  export interface CapabilityHealth {
   97    key: CapabilityKey;
   98    support: CapabilitySupport;
   99    /** Whether the backend path serves it now; null for areas without a path. */
  100    available: boolean | null;
  101    detail: string;
  102  }
  103  
  104  /** GET /api/robots/{robot_id}/health. */
  105  export interface RobotHealthSnapshot {
  106    robot_id: RobotId;
  107    server_time: number;
  108    name: string;
  109    integration_state: RobotIntegrationState;
  110    selectable: boolean;
  111    selected: boolean;
  112    status: RobotSummaryState;
  113    level: HealthLevel;
  114    detail: string;
  115    runtime: RobotRuntimeSnapshot;
  116    capabilities: CapabilityHealth[];
  117    /** Most severe first. */
  118    issues: RobotIssue[];
  119    extensions: Record<string, unknown>;
  120  }
  121  
  122  export interface BackendHealth {
  123    level: HealthLevel;
  124    version: string;
  125    uptime_s: number;
  126    detail: string;
  127  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | /** | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 2 | * Mirror of backend app/models/runtime.py (Stage 10) and app/models/health.py | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 3 | * (Stage 11). Runtime state, connection state and health level are separate | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 4 | * vocabularies; see docs/stage10_runtime_connection_manager.md and | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 5 | * docs/stage11_global_health_status.md. | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 6 | */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 7 | import type { DataSource, Freshness, Severity } from "./api"; | Statement / continuation | Contributes import type { DataSource, Freshness, Severity } from "./api"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 8 | import type { ErrorCode, ExecutionMode } from "./common"; | Statement / continuation | Contributes import type { ErrorCode, ExecutionMode } from "./common"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 9 | import type { CapabilityKey, CapabilitySupport, RobotId, RobotIntegrationState } from "./robots"; | Statement / continuation | Contributes import type { CapabilityKey, CapabilitySupport, RobotId, RobotIntegrationState } from "./robots"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 10 | import type { ConnectionState } from "./uiStates"; | Statement / continuation | Contributes import type { ConnectionState } from "./uiStates"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 11 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 12 | /** Lifecycle of a robot's runtime in the backend process (Stage 10). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 13 | export type RuntimeState = | Statement / continuation | Contributes export type RuntimeState = to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 14 | \| "UNLOADED" | Statement / continuation | Contributes \| "UNLOADED" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 15 | \| "LOADING" | Statement / continuation | Contributes \| "LOADING" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 16 | \| "LOADED" | Statement / continuation | Contributes \| "LOADED" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 17 | \| "STARTING" | Statement / continuation | Contributes \| "STARTING" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 18 | \| "RUNNING" | Statement / continuation | Contributes \| "RUNNING" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 19 | \| "STOPPING" | Statement / continuation | Contributes \| "STOPPING" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 20 | \| "UNAVAILABLE" | Statement / continuation | Contributes \| "UNAVAILABLE" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 21 | \| "FAILED"; | Statement / continuation | Contributes \| "FAILED"; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 22 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 23 | export type HealthLevel = "HEALTHY" \| "DEGRADED" \| "UNHEALTHY" \| "UNKNOWN"; | Assignment / declaration | Sets or initializes state with export type HealthLevel = "HEALTHY" \| "DEGRADED" \| "UNHEALTHY" \| "UNKNOWN";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 24 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 25 | /** The one word the shell shows for a robot (Stage 11). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 26 | export type RobotSummaryState = ConnectionState \| "INTEGRATION_PENDING" \| "UNAVAILABLE"; | Assignment / declaration | Sets or initializes state with export type RobotSummaryState = ConnectionState \| "INTEGRATION_PENDING" \| "UNAVAILABLE";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 27 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 28 | export interface ConnectionHop { | Statement / continuation | Contributes export interface ConnectionHop { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 29 | key: string; | Statement / continuation | Contributes key: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 30 | label: string; | Statement / continuation | Contributes label: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 31 | state: ConnectionState; | Statement / continuation | Contributes state: ConnectionState; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 32 | detail: string; | Statement / continuation | Contributes detail: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 33 | /** Commands travel this hop (Stage 21); only command-path hops decide movement permission. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 34 | command_path?: boolean; | Statement / continuation | Contributes command_path?: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 35 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 36 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 37 | export interface RobotIssue { | Statement / continuation | Contributes export interface RobotIssue { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 38 | code: string; | Statement / continuation | Contributes code: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 39 | severity: Severity; | Statement / continuation | Contributes severity: Severity; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 40 | message: string; | Statement / continuation | Contributes message: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 41 | subsystem: string; | Statement / continuation | Contributes subsystem: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 42 | retryable: boolean; | Statement / continuation | Contributes retryable: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 43 | /** Unix epoch milliseconds when observed. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 44 | timestamp: number; | Statement / continuation | Contributes timestamp: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 45 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 46 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 47 | /** GET /api/robots/{robot_id}/runtime. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 48 | /** "movement" (teleop motion, physical motions), "stop" (teleop STOP), "software" (dry run, simulation). */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 49 | export type CommandKind = "movement" \| "stop" \| "software"; | Assignment / declaration | Sets or initializes state with export type CommandKind = "movement" \| "stop" \| "software";. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 50 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 51 | export interface CommandPermission { | Statement / continuation | Contributes export interface CommandPermission { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 52 | kind: CommandKind; | Statement / continuation | Contributes kind: CommandKind; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 53 | allowed: boolean; | Statement / continuation | Contributes allowed: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 54 | code: ErrorCode \| null; | Statement / continuation | Contributes code: ErrorCode \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 55 | /** Structured reason: robot_offline, telemetry_stale, connecting, runtime_failed, switching, ... */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 56 | reason: string \| null; | Statement / continuation | Contributes reason: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 57 | message: string \| null; | Statement / continuation | Contributes message: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 58 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 59 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 60 | /** The backend's permission for one command kind (Stage 21); falls back to `commands_enabled` for movement. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 61 | export function commandPermission(runtime: RobotRuntimeSnapshot, kind: CommandKind): { allowed: boolean; reason: string \| null; message: string \| null } { | Type, namespace or function declaration | Introduces export function commandPermission(runtime: RobotRuntimeSnapshot, kind: CommandKind): { allowed: boolean; reason: string \| null; message: string …. | Controls symbol resolution, value shape or exported behavior. | Declaration and callers |
| 62 | const p = runtime.command_permissions?.find((x) =&gt; x.kind === kind); | Assignment / declaration | Sets or initializes state with const p = runtime.command_permissions?.find((x) =&gt; x.kind === kind);. | Evaluated when the enclosing implementation reaches it. | Referenced values |
| 63 | if (p) return { allowed: p.allowed, reason: p.reason, message: p.message }; | Branch, loop or handler | Controls the following block with if (p) return { allowed: p.allowed, reason: p.reason, message: p.message };. | Can change which calls and state updates execute. | Enclosing implementation |
| 64 | return { allowed: runtime.commands_enabled, reason: null, message: runtime.command_block_reason }; | Control transfer | Executes return { allowed: runtime.commands_enabled, reason: null, message: runtime.command_block_reason }; to return, throw or change iteration. | Returns control to the caller or enclosing handler/loop. | Caller or handler |
| 65 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 66 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 67 | export interface RobotRuntimeSnapshot { | Statement / continuation | Contributes export interface RobotRuntimeSnapshot { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 68 | robot_id: RobotId; | Statement / continuation | Contributes robot_id: RobotId; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 69 | server_time: number; | Statement / continuation | Contributes server_time: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 70 | selected: boolean; | Statement / continuation | Contributes selected: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 71 | runtime_owner: boolean; | Statement / continuation | Contributes runtime_owner: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 72 | adapter_attached: boolean; | Statement / continuation | Contributes adapter_attached: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 73 | runtime_state: RuntimeState; | Statement / continuation | Contributes runtime_state: RuntimeState; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 74 | runtime_loaded: boolean; | Statement / continuation | Contributes runtime_loaded: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 75 | /** null: not applicable (mock feed) or unknown. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 76 | transport_initialized: boolean \| null; | Statement / continuation | Contributes transport_initialized: boolean \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 77 | state_reception_started: boolean \| null; | Statement / continuation | Contributes state_reception_started: boolean \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 78 | connection_state: ConnectionState; | Statement / continuation | Contributes connection_state: ConnectionState; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 79 | hops: ConnectionHop[]; | Statement / continuation | Contributes hops: ConnectionHop[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 80 | telemetry: Freshness \| null; | Statement / continuation | Contributes telemetry: Freshness \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 81 | commands_enabled: boolean; | Statement / continuation | Contributes commands_enabled: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 82 | command_block_code: ErrorCode \| null; | Statement / continuation | Contributes command_block_code: ErrorCode \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 83 | command_block_reason: string \| null; | Statement / continuation | Contributes command_block_reason: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 84 | /** Stage 21: whether each kind of command is accepted now, from the one backend command policy. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 85 | command_permissions?: CommandPermission[]; | Statement / continuation | Contributes command_permissions?: CommandPermission[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 86 | physical_commands_enabled: boolean; | Statement / continuation | Contributes physical_commands_enabled: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 87 | data_source: DataSource \| null; | Statement / continuation | Contributes data_source: DataSource \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 88 | execution_mode: ExecutionMode \| null; | Statement / continuation | Contributes execution_mode: ExecutionMode \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 89 | releasable: boolean; | Statement / continuation | Contributes releasable: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 90 | release_detail: string \| null; | Statement / continuation | Contributes release_detail: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 91 | detail: string; | Statement / continuation | Contributes detail: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 92 | last_transition: number \| null; | Statement / continuation | Contributes last_transition: number \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 93 | error: string \| null; | Statement / continuation | Contributes error: string \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 94 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 95 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 96 | export interface CapabilityHealth { | Statement / continuation | Contributes export interface CapabilityHealth { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 97 | key: CapabilityKey; | Statement / continuation | Contributes key: CapabilityKey; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 98 | support: CapabilitySupport; | Statement / continuation | Contributes support: CapabilitySupport; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 99 | /** Whether the backend path serves it now; null for areas without a path. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 100 | available: boolean \| null; | Statement / continuation | Contributes available: boolean \| null; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 101 | detail: string; | Statement / continuation | Contributes detail: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 102 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 103 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 104 | /** GET /api/robots/{robot_id}/health. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 105 | export interface RobotHealthSnapshot { | Statement / continuation | Contributes export interface RobotHealthSnapshot { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 106 | robot_id: RobotId; | Statement / continuation | Contributes robot_id: RobotId; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 107 | server_time: number; | Statement / continuation | Contributes server_time: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 108 | name: string; | Statement / continuation | Contributes name: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 109 | integration_state: RobotIntegrationState; | Statement / continuation | Contributes integration_state: RobotIntegrationState; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 110 | selectable: boolean; | Statement / continuation | Contributes selectable: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 111 | selected: boolean; | Statement / continuation | Contributes selected: boolean; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 112 | status: RobotSummaryState; | Statement / continuation | Contributes status: RobotSummaryState; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 113 | level: HealthLevel; | Statement / continuation | Contributes level: HealthLevel; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 114 | detail: string; | Statement / continuation | Contributes detail: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 115 | runtime: RobotRuntimeSnapshot; | Statement / continuation | Contributes runtime: RobotRuntimeSnapshot; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 116 | capabilities: CapabilityHealth[]; | Statement / continuation | Contributes capabilities: CapabilityHealth[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 117 | /** Most severe first. */ | Comment | Documents the adjacent code or configuration. | Ignored by the language runtime. | Enclosing block |
| 118 | issues: RobotIssue[]; | Statement / continuation | Contributes issues: RobotIssue[]; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 119 | extensions: Record&lt;string, unknown&gt;; | Statement / continuation | Contributes extensions: Record&lt;string, unknown&gt;; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 120 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 121 |  | Blank line | Separates sections for readability. | No runtime effect. | — |
| 122 | export interface BackendHealth { | Statement / continuation | Contributes export interface BackendHealth { to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 123 | level: HealthLevel; | Statement / continuation | Contributes level: HealthLevel; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 124 | version: string; | Statement / continuation | Contributes version: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 125 | uptime_s: number; | Statement / continuation | Contributes uptime_s: number; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 126 | detail: string; | Statement / continuation | Contributes detail: string; to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 127 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

