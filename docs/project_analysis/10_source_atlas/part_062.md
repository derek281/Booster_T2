# Source atlas · Part 62

[Complete project analysis](../../../BOOSTER_T2_COMPLETE_PROJECT_ANALYSIS.md) · [Section 10 index](../10_source_atlas.md) · [Previous part](part_061.md) · [Next part](part_063.md)

<a id="f-c7e9b470df8c20"></a>

#### 10.647 Booster_T2/dashboard/frontend/src/test/fixtures/config_schema_pending.json

- Package and format — · json · test/development. 2167 lines.
- Role config schema pending — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```json
    1  {
    2    "schema_version": 1,
    3    "revision": 1,
    4    "sections": [
    5      {
    6        "domain": "dashboard",
    7        "robot_id": null,
    8        "label": "Dashboard",
    9        "fields": [
   10          {
   11            "key": "dashboard.version",
   12            "domain": "dashboard",
   13            "robot_id": null,
   14            "label": "Dashboard version",
   15            "description": "",
   16            "type": "str",
   17            "effective_value": "0.1.0",
   18            "configured_value": null,
   19            "default_value": "0.1.0",
   20            "source": "code",
   21            "units": null,
   22            "editable": false,
   23            "restart_required": false,
   24            "pending_restart": false,
   25            "persistable": false,
   26            "sensitive": false,
   27            "env": null,
   28            "enum_values": null,
   29            "minimum": null,
   30            "maximum": null,
   31            "pattern": null,
   32            "read_only_reason": "A fact of the installed code"
   33          },
   34          {
   35            "key": "dashboard.host",
   36            "domain": "dashboard",
   37            "robot_id": null,
   38            "label": "Listen address",
   39            "description": "",
   40            "type": "str",
   41            "effective_value": "127.0.0.1",
   42            "configured_value": null,
   43            "default_value": "127.0.0.1",
   44            "source": "code",
   45            "units": null,
   46            "editable": false,
   47            "restart_required": false,
   48            "pending_restart": false,
   49            "persistable": false,
   50            "sensitive": false,
   51            "env": null,
   52            "enum_values": null,
   53            "minimum": null,
   54            "maximum": null,
   55            "pattern": null,
   56            "read_only_reason": "The dashboard binds loopback only, by design"
   57          },
   58          {
   59            "key": "dashboard.port",
   60            "domain": "dashboard",
   61            "robot_id": null,
   62            "label": "Listen port",
   63            "description": "",
   64            "type": "int",
   65            "effective_value": 8000,
   66            "configured_value": null,
   67            "default_value": 8000,
   68            "source": "default",
   69            "units": null,
   70            "editable": false,
   71            "restart_required": false,
   72            "pending_restart": false,
   73            "persistable": false,
   74            "sensitive": false,
   75            "env": "DASHBOARD_PORT",
   76            "enum_values": null,
   77            "minimum": null,
   78            "maximum": null,
   79            "pattern": null,
   80            "read_only_reason": "Chosen by the start script (DASHBOARD_PORT)"
   81          },
   82          {
   83            "key": "dashboard.mock_mode",
   84            "domain": "dashboard",
   85            "robot_id": null,
   86            "label": "Mock mode",
   87            "description": "Simulated robot data instead of ROS 2 (labelled MOCK everywhere)",
   88            "type": "bool",
   89            "effective_value": false,
   90            "configured_value": null,
   91            "default_value": true,
   92            "source": "default",
   93            "units": null,
   94            "editable": true,
   95            "restart_required": true,
   96            "pending_restart": false,
   97            "persistable": true,
   98            "sensitive": false,
   99            "env": "DASHBOARD_MOCK_MODE",
  100            "enum_values": null,
  101            "minimum": null,
  102            "maximum": null,
  103            "pattern": null,
  104            "read_only_reason": ""
  105          },
  106          {
  107            "key": "dashboard.mock_scenario",
  108            "domain": "dashboard",
  109            "robot_id": null,
  110            "label": "Mock scenario",
  111            "description": "",
  112            "type": "enum",
  113            "effective_value": "demo",
  114            "configured_value": null,
  115            "default_value": "demo",
  116            "source": "default",
  117            "units": null,
  118            "editable": true,
  119            "restart_required": true,
  120            "pending_restart": false,
  121            "persistable": true,
  122            "sensitive": false,
  123            "env": "DASHBOARD_MOCK_SCENARIO",
  124            "enum_values": [
  125              "demo",
  126              "idle"
  127            ],
  128            "minimum": null,
  129            "maximum": null,
  130            "pattern": null,
  131            "read_only_reason": ""
  132          },
  133          {
  134            "key": "dashboard.telemetry_hz",
  135            "domain": "dashboard",
  136            "robot_id": null,
  137            "label": "Telemetry rate",
  138            "description": "WebSocket snapshot rate (applied live)",
  139            "type": "float",
  140            "effective_value": 5.0,
  141            "configured_value": null,
  142            "default_value": 5.0,
  143            "source": "environment",
  144            "units": "Hz",
  145            "editable": true,
  146            "restart_required": false,
  147            "pending_restart": false,
  148            "persistable": true,
  149            "sensitive": false,
  150            "env": "DASHBOARD_TELEMETRY_HZ",
  151            "enum_values": null,
  152            "minimum": 0.5,
  153            "maximum": 20.0,
  154            "pattern": null,
  155            "read_only_reason": "Overridden by DASHBOARD_TELEMETRY_HZ (environment); a configured value takes effect only without it"
  156          },
  157          {
  158            "key": "dashboard.log_buffer_size",
  159            "domain": "dashboard",
  160            "robot_id": null,
  161            "label": "Log buffer",
  162            "description": "In-memory log entries kept (lost on restart)",
  163            "type": "int",
  164            "effective_value": 2000,
  165            "configured_value": null,
  166            "default_value": 2000,
  167            "source": "default",
  168            "units": "entries",
  169            "editable": true,
  170            "restart_required": true,
  171            "pending_restart": false,
  172            "persistable": true,
  173            "sensitive": false,
  174            "env": "DASHBOARD_LOG_BUFFER",
  175            "enum_values": null,
  176            "minimum": 100.0,
  177            "maximum": 100000.0,
  178            "pattern": null,
  179            "read_only_reason": ""
  180          },
  181          {
  182            "key": "dashboard.data_dir",
  183            "domain": "dashboard",
  184            "robot_id": null,
  185            "label": "Data directory",
  186            "description": "Dashboard-owned replay and configuration files",
  187            "type": "path",
  188            "effective_value": "",
  189            "configured_value": null,
  190            "default_value": "",
  191            "source": "default",
  192            "units": null,
  193            "editable": false,
  194            "restart_required": false,
  195            "pending_restart": false,
  196            "persistable": false,
  197            "sensitive": false,
  198            "env": "DASHBOARD_DATA_DIR",
  199            "enum_values": null,
  200            "minimum": null,
  201            "maximum": null,
  202            "pattern": null,
  203            "read_only_reason": "Where configuration is persisted: environment only"
  204          }
  205        ]
  206      },
  207      {
  208        "domain": "common",
  209        "robot_id": null,
  210        "label": "Common policy",
  211        "fields": [
  212          {
  213            "key": "common.local_only",
  214            "domain": "common",
  215            "robot_id": null,
  216            "label": "Local only",
  217            "description": "",
  218            "type": "bool",
  219            "effective_value": true,
  220            "configured_value": null,
  221            "default_value": true,
  222            "source": "code",
  223            "units": null,
  224            "editable": false,
  225            "restart_required": false,
  226            "pending_restart": false,
  227            "persistable": false,
  228            "sensitive": false,
  229            "env": null,
  230            "enum_values": null,
  231            "minimum": null,
  232            "maximum": null,
  233            "pattern": null,
  234            "read_only_reason": "The dashboard binds loopback only, by design"
  235          },
  236          {
  237            "key": "common.log_query_limit",
  238            "domain": "common",
  239            "robot_id": null,
  240            "label": "Log query limit",
  241            "description": "",
  242            "type": "int",
  243            "effective_value": 2000,
  244            "configured_value": null,
  245            "default_value": 2000,
  246            "source": "code",
  247            "units": "entries",
  248            "editable": false,
  249            "restart_required": false,
  250            "pending_restart": false,
  251            "persistable": false,
  252            "sensitive": false,
  253            "env": null,
  254            "enum_values": null,
  255            "minimum": null,
  256            "maximum": null,
  257            "pattern": null,
  258            "read_only_reason": "A bound of the log API"
  259          },
  260          {
  261            "key": "common.replay_import_limit",
  262            "domain": "common",
  263            "robot_id": null,
  264            "label": "Replay import limit",
  265            "description": "",
  266            "type": "int",
  267            "effective_value": 8388608,
  268            "configured_value": null,
  269            "default_value": 8388608,
  270            "source": "code",
  271            "units": "bytes",
  272            "editable": false,
  273            "restart_required": false,
  274            "pending_restart": false,
  275            "persistable": false,
  276            "sensitive": false,
  277            "env": null,
  278            "enum_values": null,
  279            "minimum": null,
  280            "maximum": null,
  281            "pattern": null,
  282            "read_only_reason": "A bound of the replay import"
  283          },
  284          {
  285            "key": "common.ai_planner",
  286            "domain": "common",
  287            "robot_id": null,
  288            "label": "AI planner",
  289            "description": "",
  290            "type": "str",
  291            "effective_value": "mock",
  292            "configured_value": null,
  293            "default_value": "mock",
  294            "source": "code",
  295            "units": null,
  296            "editable": false,
  297            "restart_required": false,
  298            "pending_restart": false,
  299            "persistable": false,
  300            "sensitive": false,
  301            "env": null,
  302            "enum_values": null,
  303            "minimum": null,
  304            "maximum": null,
  305            "pattern": null,
  306            "read_only_reason": "No language-model planner is integrated (deterministic mock only)"
  307          },
  308          {
  309            "key": "common.command_target",
  310            "domain": "common",
  311            "robot_id": null,
  312            "label": "Command target",
  313            "description": "",
  314            "type": "str",
  315            "effective_value": "explicit robot id",
  316            "configured_value": null,
  317            "default_value": "explicit robot id",
  318            "source": "code",
  319            "units": null,
  320            "editable": false,
  321            "restart_required": false,
  322            "pending_restart": false,
  323            "persistable": false,
  324            "sensitive": false,
  325            "env": null,
  326            "enum_values": null,
  327            "minimum": null,
  328            "maximum": null,
  329            "pattern": null,
  330            "read_only_reason": "Commands always name their robot; 'active' is for reads only"
  331          }
  332        ]
  333      },
  334      {
  335        "domain": "booster_t2",
  336        "robot_id": "booster_t2",
  337        "label": "Booster T2",
  338        "fields": [
  339          {
  340            "key": "booster_t2.identity.variant",
  341            "domain": "booster_t2",
  342            "robot_id": "booster_t2",
  343            "label": "Variant",
  344            "description": "",
  345            "type": "str",
  346            "effective_value": "T2 \u00b7 31 DoF",
  347            "configured_value": null,
  348            "default_value": "T2 \u00b7 31 DoF",
  349            "source": "code",
  350            "units": null,
  351            "editable": false,
  352            "restart_required": false,
  353            "pending_restart": false,
  354            "persistable": false,
  355            "sensitive": false,
  356            "env": null,
  357            "enum_values": null,
  358            "minimum": null,
  359            "maximum": null,
  360            "pattern": null,
  361            "read_only_reason": "The T2 hardware variant"
  362          },
  363          {
  364            "key": "booster_t2.workspace",
  365            "domain": "booster_t2",
  366            "robot_id": "booster_t2",
  367            "label": "Workspace",
  368            "description": "",
  369            "type": "path",
  370            "effective_value": "/home/member1/robot_project/booster_t2",
  371            "configured_value": null,
  372            "default_value": "/home/member1/robot_project/booster_t2",
  373            "source": "code",
  374            "units": null,
  375            "editable": false,
  376            "restart_required": false,
  377            "pending_restart": false,
  378            "persistable": false,
  379            "sensitive": false,
  380            "env": null,
  381            "enum_values": null,
  382            "minimum": null,
  383            "maximum": null,
  384            "pattern": null,
  385            "read_only_reason": "The Booster project location"
  386          },
  387          {
  388            "key": "booster_t2.replay_root",
  389            "domain": "booster_t2",
  390            "robot_id": "booster_t2",
  391            "label": "Recordings",
  392            "description": "",
  393            "type": "path",
  394            "effective_value": "/nonexistent/rec",
  395            "configured_value": null,
  396            "default_value": "/nonexistent/rec",
  397            "source": "code",
  398            "units": null,
  399            "editable": false,
  400            "restart_required": false,
  401            "pending_restart": false,
  402            "persistable": false,
  403            "sensitive": false,
  404            "env": null,
  405            "enum_values": null,
  406            "minimum": null,
  407            "maximum": null,
  408            "pattern": null,
  409            "read_only_reason": "Section 30 telemetry directory"
  410          },
  411          {
  412            "key": "booster_t2.ros_domain_id",
  413            "domain": "booster_t2",
  414            "robot_id": "booster_t2",
  415            "label": "ROS domain id",
  416            "description": "",
  417            "type": "int",
  418            "effective_value": 0,
  419            "configured_value": null,
  420            "default_value": 0,
  421            "source": "default",
  422            "units": null,
  423            "editable": true,
  424            "restart_required": true,
  425            "pending_restart": false,
  426            "persistable": true,
  427            "sensitive": false,
  428            "env": "ROS_DOMAIN_ID",
  429            "enum_values": null,
  430            "minimum": 0.0,
  431            "maximum": 232.0,
  432            "pattern": null,
  433            "read_only_reason": ""
  434          },
  435          {
  436            "key": "booster_t2.ros_namespace",
  437            "domain": "booster_t2",
  438            "robot_id": "booster_t2",
  439            "label": "ROS namespace",
  440            "description": "",
  441            "type": "str",
  442            "effective_value": "",
  443            "configured_value": null,
  444            "default_value": "",
  445            "source": "default",
  446            "units": null,
  447            "editable": true,
  448            "restart_required": true,
  449            "pending_restart": false,
  450            "persistable": true,
  451            "sensitive": false,
  452            "env": "DASHBOARD_ROS_NAMESPACE",
  453            "enum_values": null,
  454            "minimum": null,
  455            "maximum": null,
  456            "pattern": "(/[A-Za-z0-9_]+)*",
  457            "read_only_reason": ""
  458          },
  459          {
  460            "key": "booster_t2.robot_topics.low_state",
  461            "domain": "booster_t2",
  462            "robot_id": "booster_t2",
  463            "label": "Topic low_state",
  464            "description": "",
  465            "type": "str",
  466            "effective_value": "/low_state",
  467            "configured_value": null,
  468            "default_value": "/low_state",
  469            "source": "default",
  470            "units": null,
  471            "editable": true,
  472            "restart_required": true,
  473            "pending_restart": false,
  474            "persistable": true,
  475            "sensitive": false,
  476            "env": "DASHBOARD_ROBOT_LOW_STATE_TOPIC",
  477            "enum_values": null,
  478            "minimum": null,
  479            "maximum": null,
  480            "pattern": "/[A-Za-z0-9_][A-Za-z0-9_/]{0,126}",
  481            "read_only_reason": ""
  482          },
  483          {
  484            "key": "booster_t2.robot_topics.robot_states",
  485            "domain": "booster_t2",
  486            "robot_id": "booster_t2",
  487            "label": "Topic robot_states",
  488            "description": "",
  489            "type": "str",
  490            "effective_value": "/robot_states",
  491            "configured_value": null,
  492            "default_value": "/robot_states",
  493            "source": "default",
  494            "units": null,
  495            "editable": true,
  496            "restart_required": true,
  497            "pending_restart": false,
  498            "persistable": true,
  499            "sensitive": false,
  500            "env": "DASHBOARD_ROBOT_STATES_TOPIC",
  501            "enum_values": null,
  502            "minimum": null,
  503            "maximum": null,
  504            "pattern": "/[A-Za-z0-9_][A-Za-z0-9_/]{0,126}",
  505            "read_only_reason": ""
  506          },
  507          {
  508            "key": "booster_t2.robot_topics.odometer",
  509            "domain": "booster_t2",
  510            "robot_id": "booster_t2",
  511            "label": "Topic odometer",
  512            "description": "",
  513            "type": "str",
  514            "effective_value": "/odometer_state",
  515            "configured_value": null,
  516            "default_value": "/odometer_state",
  517            "source": "default",
  518            "units": null,
  519            "editable": true,
  520            "restart_required": true,
  521            "pending_restart": false,
  522            "persistable": true,
  523            "sensitive": false,
  524            "env": "DASHBOARD_ROBOT_ODOMETER_TOPIC",
  525            "enum_values": null,
  526            "minimum": null,
  527            "maximum": null,
  528            "pattern": "/[A-Za-z0-9_][A-Za-z0-9_/]{0,126}",
  529            "read_only_reason": ""
  530          },
  531          {
  532            "key": "booster_t2.robot_topics.fall_down",
  533            "domain": "booster_t2",
  534            "robot_id": "booster_t2",
  535            "label": "Topic fall_down",
  536            "description": "",
  537            "type": "str",
  538            "effective_value": "/fall_down",
  539            "configured_value": null,
  540            "default_value": "/fall_down",
  541            "source": "default",
  542            "units": null,
  543            "editable": true,
  544            "restart_required": true,
  545            "pending_restart": false,
  546            "persistable": true,
  547            "sensitive": false,
  548            "env": "DASHBOARD_ROBOT_FALL_DOWN_TOPIC",
  549            "enum_values": null,
  550            "minimum": null,
  551            "maximum": null,
  552            "pattern": "/[A-Za-z0-9_][A-Za-z0-9_/]{0,126}",
  553            "read_only_reason": ""
  554          },
  555          {
  556            "key": "booster_t2.robot_topics.ai_subtitle",
  557            "domain": "booster_t2",
  558            "robot_id": "booster_t2",
  559            "label": "Topic ai_subtitle",
  560            "description": "",
  561            "type": "str",
  562            "effective_value": "/ai_subtitle",
  563            "configured_value": null,
  564            "default_value": "/ai_subtitle",
  565            "source": "default",
  566            "units": null,
  567            "editable": true,
  568            "restart_required": true,
  569            "pending_restart": false,
  570            "persistable": true,
  571            "sensitive": false,
  572            "env": "DASHBOARD_ROBOT_AI_SUBTITLE_TOPIC",
  573            "enum_values": null,
  574            "minimum": null,
  575            "maximum": null,
  576            "pattern": "/[A-Za-z0-9_][A-Za-z0-9_/]{0,126}",
  577            "read_only_reason": ""
  578          },
  579          {
  580            "key": "booster_t2.topics.bridge_status",
  581            "domain": "booster_t2",
  582            "robot_id": "booster_t2",
  583            "label": "Bridge topic bridge_status",
  584            "description": "",
  585            "type": "str",
  586            "effective_value": "/booster_t2/bridge/status",
  587            "configured_value": null,
  588            "default_value": "/booster_t2/bridge/status",
  589            "source": "code",
  590            "units": null,
  591            "editable": false,
  592            "restart_required": false,
  593            "pending_restart": false,
  594            "persistable": false,
  595            "sensitive": false,
  596            "env": null,
  597            "enum_values": null,
  598            "minimum": null,
  599            "maximum": null,
  600            "pattern": null,
  601            "read_only_reason": "Fixed by the booster_t2_ros_bridge topic contract"
  602          },
  603          {
  604            "key": "booster_t2.topics.bridge_capabilities",
  605            "domain": "booster_t2",
  606            "robot_id": "booster_t2",
  607            "label": "Bridge topic bridge_capabilities",
  608            "description": "",
  609            "type": "str",
  610            "effective_value": "/booster_t2/bridge/capabilities",
  611            "configured_value": null,
  612            "default_value": "/booster_t2/bridge/capabilities",
  613            "source": "code",
  614            "units": null,
  615            "editable": false,
  616            "restart_required": false,
  617            "pending_restart": false,
  618            "persistable": false,
  619            "sensitive": false,
  620            "env": null,
  621            "enum_values": null,
  622            "minimum": null,
  623            "maximum": null,
  624            "pattern": null,
  625            "read_only_reason": "Fixed by the booster_t2_ros_bridge topic contract"
  626          },
  627          {
  628            "key": "booster_t2.topics.teleop_status",
  629            "domain": "booster_t2",
  630            "robot_id": "booster_t2",
  631            "label": "Bridge topic teleop_status",
  632            "description": "",
  633            "type": "str",
  634            "effective_value": "/booster_t2/teleop/status",
  635            "configured_value": null,
  636            "default_value": "/booster_t2/teleop/status",
  637            "source": "code",
  638            "units": null,
  639            "editable": false,
  640            "restart_required": false,
  641            "pending_restart": false,
  642            "persistable": false,
  643            "sensitive": false,
  644            "env": null,
  645            "enum_values": null,
  646            "minimum": null,
  647            "maximum": null,
  648            "pattern": null,
  649            "read_only_reason": "Fixed by the booster_t2_ros_bridge topic contract"
  650          },
  651          {
  652            "key": "booster_t2.topics.teleop_cmd_vel",
  653            "domain": "booster_t2",
  654            "robot_id": "booster_t2",
  655            "label": "Bridge topic teleop_cmd_vel",
  656            "description": "",
  657            "type": "str",
  658            "effective_value": "/booster_t2/teleop/cmd_vel",
  659            "configured_value": null,
  660            "default_value": "/booster_t2/teleop/cmd_vel",
  661            "source": "code",
  662            "units": null,
  663            "editable": false,
  664            "restart_required": false,
  665            "pending_restart": false,
  666            "persistable": false,
  667            "sensitive": false,
  668            "env": null,
  669            "enum_values": null,
  670            "minimum": null,
  671            "maximum": null,
  672            "pattern": null,
  673            "read_only_reason": "Fixed by the booster_t2_ros_bridge topic contract"
  674          },
  675          {
  676            "key": "booster_t2.topics.teleop_deadman",
  677            "domain": "booster_t2",
  678            "robot_id": "booster_t2",
  679            "label": "Bridge topic teleop_deadman",
  680            "description": "",
  681            "type": "str",
  682            "effective_value": "/booster_t2/teleop/deadman",
  683            "configured_value": null,
  684            "default_value": "/booster_t2/teleop/deadman",
  685            "source": "code",
  686            "units": null,
  687            "editable": false,
  688            "restart_required": false,
  689            "pending_restart": false,
  690            "persistable": false,
  691            "sensitive": false,
  692            "env": null,
  693            "enum_values": null,
  694            "minimum": null,
  695            "maximum": null,
  696            "pattern": null,
  697            "read_only_reason": "Fixed by the booster_t2_ros_bridge topic contract"
  698          },
  699          {
  700            "key": "booster_t2.topics.teleop_execute_enable",
  701            "domain": "booster_t2",
  702            "robot_id": "booster_t2",
  703            "label": "Bridge topic teleop_execute_enable",
  704            "description": "",
  705            "type": "str",
  706            "effective_value": "/booster_t2/teleop/execute_enable",
  707            "configured_value": null,
  708            "default_value": "/booster_t2/teleop/execute_enable",
  709            "source": "code",
  710            "units": null,
  711            "editable": false,
  712            "restart_required": false,
  713            "pending_restart": false,
  714            "persistable": false,
  715            "sensitive": false,
  716            "env": null,
  717            "enum_values": null,
  718            "minimum": null,
  719            "maximum": null,
  720            "pattern": null,
  721            "read_only_reason": "Fixed by the booster_t2_ros_bridge topic contract"
  722          },
  723          {
  724            "key": "booster_t2.stale.robot_state_ms",
  725            "domain": "booster_t2",
  726            "robot_id": "booster_t2",
  727            "label": "/low_state stale after",
  728            "description": "",
  729            "type": "int",
  730            "effective_value": 1000,
  731            "configured_value": 1500,
  732            "default_value": 1000,
  733            "source": "default",
  734            "units": "ms",
  735            "editable": true,
  736            "restart_required": true,
  737            "pending_restart": true,
  738            "persistable": true,
  739            "sensitive": false,
  740            "env": "DASHBOARD_ROBOT_STALE_MS",
  741            "enum_values": null,
  742            "minimum": 100.0,
  743            "maximum": 60000.0,
  744            "pattern": null,
  745            "read_only_reason": ""
  746          },
  747          {
  748            "key": "booster_t2.stale.robot_states_ms",
  749            "domain": "booster_t2",
  750            "robot_id": "booster_t2",
  751            "label": "/robot_states stale after",
  752            "description": "",
  753            "type": "int",
  754            "effective_value": 3000,
  755            "configured_value": null,
  756            "default_value": 3000,
  757            "source": "default",
  758            "units": "ms",
  759            "editable": true,
  760            "restart_required": true,
  761            "pending_restart": false,
  762            "persistable": true,
  763            "sensitive": false,
  764            "env": "DASHBOARD_ROBOT_STATES_STALE_MS",
  765            "enum_values": null,
  766            "minimum": 100.0,
  767            "maximum": 60000.0,
  768            "pattern": null,
  769            "read_only_reason": ""
  770          },
  771          {
  772            "key": "booster_t2.stale.bridge_status_ms",
  773            "domain": "booster_t2",
  774            "robot_id": "booster_t2",
  775            "label": "Bridge status stale after",
  776            "description": "",
  777            "type": "int",
  778            "effective_value": 2000,
  779            "configured_value": null,
  780            "default_value": 2000,
  781            "source": "default",
  782            "units": "ms",
  783            "editable": true,
  784            "restart_required": true,
  785            "pending_restart": false,
  786            "persistable": true,
  787            "sensitive": false,
  788            "env": null,
  789            "enum_values": null,
  790            "minimum": 100.0,
  791            "maximum": 60000.0,
  792            "pattern": null,
  793            "read_only_reason": ""
  794          },
  795          {
  796            "key": "booster_t2.stale.capabilities_ms",
  797            "domain": "booster_t2",
  798            "robot_id": "booster_t2",
  799            "label": "Capabilities stale after",
  800            "description": "",
  801            "type": "int",
  802            "effective_value": 2000,
  803            "configured_value": null,
  804            "default_value": 2000,
  805            "source": "default",
  806            "units": "ms",
  807            "editable": true,
  808            "restart_required": true,
  809            "pending_restart": false,
  810            "persistable": true,
  811            "sensitive": false,
  812            "env": null,
  813            "enum_values": null,
  814            "minimum": 100.0,
  815            "maximum": 60000.0,
  816            "pattern": null,
  817            "read_only_reason": ""
  818          },
  819          {
  820            "key": "booster_t2.stale.teleop_status_ms",
  821            "domain": "booster_t2",
  822            "robot_id": "booster_t2",
  823            "label": "Teleop status stale after",
  824            "description": "",
  825            "type": "int",
  826            "effective_value": 1000,
  827            "configured_value": null,
  828            "default_value": 1000,
  829            "source": "default",
  830            "units": "ms",
  831            "editable": true,
  832            "restart_required": true,
  833            "pending_restart": false,
  834            "persistable": true,
  835            "sensitive": false,
  836            "env": null,
  837            "enum_values": null,
  838            "minimum": 100.0,
  839            "maximum": 60000.0,
  840            "pattern": null,
  841            "read_only_reason": ""
  842          },
  843          {
  844            "key": "booster_t2.limits.vx_max",
  845            "domain": "booster_t2",
  846            "robot_id": "booster_t2",
  847            "label": "vx limit",
  848            "description": "",
  849            "type": "float",
  850            "effective_value": 1.5,
  851            "configured_value": null,
  852            "default_value": 1.5,
  853            "source": "code",
  854            "units": "m/s",
  855            "editable": false,
  856            "restart_required": false,
  857            "pending_restart": false,
  858            "persistable": false,
  859            "sensitive": false,
  860            "env": null,
  861            "enum_values": null,
  862            "minimum": null,
  863            "maximum": null,
  864            "pattern": null,
  865            "read_only_reason": "Safety-relevant: changed only in code review, never from the browser"
  866          },
  867          {
  868            "key": "booster_t2.teleop_defaults.vx",
  869            "domain": "booster_t2",
  870            "robot_id": "booster_t2",
  871            "label": "vx step default",
  872            "description": "Keyboard teleop step (applied live)",
  873            "type": "float",
  874            "effective_value": 0.1,
  875            "configured_value": null,
  876            "default_value": 0.08,
  877            "source": "persisted",
  878            "units": "m/s",
  879            "editable": true,
  880            "restart_required": false,
  881            "pending_restart": false,
  882            "persistable": true,
  883            "sensitive": false,
  884            "env": null,
  885            "enum_values": null,
  886            "minimum": 0.01,
  887            "maximum": 10.0,
  888            "pattern": null,
  889            "read_only_reason": ""
  890          },
  891          {
  892            "key": "booster_t2.limits.vy_max",
  893            "domain": "booster_t2",
  894            "robot_id": "booster_t2",
  895            "label": "vy limit",
  896            "description": "",
  897            "type": "float",
  898            "effective_value": 0.5,
  899            "configured_value": null,
  900            "default_value": 0.5,
  901            "source": "code",
  902            "units": "m/s",
  903            "editable": false,
  904            "restart_required": false,
  905            "pending_restart": false,
  906            "persistable": false,
  907            "sensitive": false,
  908            "env": null,
  909            "enum_values": null,
  910            "minimum": null,
  911            "maximum": null,
  912            "pattern": null,
  913            "read_only_reason": "Safety-relevant: changed only in code review, never from the browser"
  914          },
  915          {
  916            "key": "booster_t2.teleop_defaults.vy",
  917            "domain": "booster_t2",
  918            "robot_id": "booster_t2",
  919            "label": "vy step default",
  920            "description": "Keyboard teleop step (applied live)",
  921            "type": "float",
  922            "effective_value": 0.06,
  923            "configured_value": null,
  924            "default_value": 0.06,
  925            "source": "default",
  926            "units": "m/s",
  927            "editable": true,
  928            "restart_required": false,
  929            "pending_restart": false,
  930            "persistable": true,
  931            "sensitive": false,
  932            "env": null,
  933            "enum_values": null,
  934            "minimum": 0.01,
  935            "maximum": 10.0,
  936            "pattern": null,
  937            "read_only_reason": ""
  938          },
  939          {
  940            "key": "booster_t2.limits.vyaw_max",
  941            "domain": "booster_t2",
  942            "robot_id": "booster_t2",
  943            "label": "vyaw limit",
  944            "description": "",
  945            "type": "float",
  946            "effective_value": 1.0,
  947            "configured_value": null,
  948            "default_value": 1.0,
  949            "source": "code",
  950            "units": "rad/s",
  951            "editable": false,
  952            "restart_required": false,
  953            "pending_restart": false,
  954            "persistable": false,
  955            "sensitive": false,
  956            "env": null,
  957            "enum_values": null,
  958            "minimum": null,
  959            "maximum": null,
  960            "pattern": null,
  961            "read_only_reason": "Safety-relevant: changed only in code review, never from the browser"
  962          },
  963          {
  964            "key": "booster_t2.teleop_defaults.vyaw",
  965            "domain": "booster_t2",
  966            "robot_id": "booster_t2",
  967            "label": "vyaw step default",
  968            "description": "Keyboard teleop step (applied live)",
  969            "type": "float",
  970            "effective_value": 0.15,
  971            "configured_value": null,
  972            "default_value": 0.15,
  973            "source": "default",
  974            "units": "rad/s",
  975            "editable": true,
  976            "restart_required": false,
  977            "pending_restart": false,
  978            "persistable": true,
  979            "sensitive": false,
  980            "env": null,
  981            "enum_values": null,
  982            "minimum": 0.01,
  983            "maximum": 10.0,
  984            "pattern": null,
  985            "read_only_reason": ""
  986          },
  987          {
  988            "key": "booster_t2.deadman_lease_ms",
  989            "domain": "booster_t2",
  990            "robot_id": "booster_t2",
  991            "label": "Deadman lease",
  992            "description": "",
  993            "type": "int",
  994            "effective_value": 1000,
  995            "configured_value": null,
  996            "default_value": 1000,
  997            "source": "code",
  998            "units": "ms",
  999            "editable": false,
 1000            "restart_required": false,
 1001            "pending_restart": false,
 1002            "persistable": false,
 1003            "sensitive": false,
 1004            "env": null,
 1005            "enum_values": null,
 1006            "minimum": null,
 1007            "maximum": null,
 1008            "pattern": null,
 1009            "read_only_reason": "Safety-relevant: changed only in code review, never from the browser"
 1010          },
 1011          {
 1012            "key": "booster_t2.teleop_watchdog_ms",
 1013            "domain": "booster_t2",
 1014            "robot_id": "booster_t2",
 1015            "label": "Teleop watchdog",
 1016            "description": "",
 1017            "type": "int",
 1018            "effective_value": 500,
 1019            "configured_value": null,
 1020            "default_value": 500,
 1021            "source": "code",
 1022            "units": "ms",
 1023            "editable": false,
 1024            "restart_required": false,
 1025            "pending_restart": false,
 1026            "persistable": false,
 1027            "sensitive": false,
 1028            "env": null,
 1029            "enum_values": null,
 1030            "minimum": null,
 1031            "maximum": null,
 1032            "pattern": null,
 1033            "read_only_reason": "Owned by the teleop node (display only)"
 1034          },
 1035          {
 1036            "key": "booster_t2.robot_summary_hz",
 1037            "domain": "booster_t2",
 1038            "robot_id": "booster_t2",
 1039            "label": "Robot summary rate",
 1040            "description": "",
 1041            "type": "float",
 1042            "effective_value": 10.0,
 1043            "configured_value": null,
 1044            "default_value": 10.0,
 1045            "source": "code",
 1046            "units": "Hz",
 1047            "editable": false,
 1048            "restart_required": false,
 1049            "pending_restart": false,
 1050            "persistable": false,
 1051            "sensitive": false,
 1052            "env": null,
 1053            "enum_values": null,
 1054            "minimum": null,
 1055            "maximum": null,
 1056            "pattern": null,
 1057            "read_only_reason": "Fixed in code"
 1058          }
 1059        ]
 1060      },
 1061      {
 1062        "domain": "unitree_r1",
 1063        "robot_id": "unitree_r1",
 1064        "label": "Unitree R1",
 1065        "fields": [
 1066          {
 1067            "key": "unitree_r1.network_interface",
 1068            "domain": "unitree_r1",
 1069            "robot_id": "unitree_r1",
 1070            "label": "Network interface",
 1071            "description": "The NIC connected to the R1 (empty = not configured)",
 1072            "type": "str",
 1073            "effective_value": "",
 1074            "configured_value": null,
 1075            "default_value": "",
 1076            "source": "default",
 1077            "units": null,
 1078            "editable": false,
 1079            "restart_required": false,
 1080            "pending_restart": false,
 1081            "persistable": false,
 1082            "sensitive": false,
 1083            "env": "DASHBOARD_UNITREE_R1_INTERFACE",
 1084            "enum_values": null,
 1085            "minimum": null,
 1086            "maximum": null,
 1087            "pattern": null,
 1088            "read_only_reason": "Set by its environment variable when the backend starts"
 1089          },
 1090          {
 1091            "key": "unitree_r1.initialize_dds",
 1092            "domain": "unitree_r1",
 1093            "robot_id": "unitree_r1",
 1094            "label": "Initialize DDS (requested)",
 1095            "description": "Whether this process may initialize DDS for that interface",
 1096            "type": "bool",
 1097            "effective_value": false,
 1098            "configured_value": null,
 1099            "default_value": false,
 1100            "source": "default",
 1101            "units": null,
 1102            "editable": false,
 1103            "restart_required": false,
 1104            "pending_restart": false,
 1105            "persistable": false,
 1106            "sensitive": false,
 1107            "env": "DASHBOARD_UNITREE_R1_INITIALIZE_DDS",
 1108            "enum_values": null,
 1109            "minimum": null,
 1110            "maximum": null,
 1111            "pattern": null,
 1112            "read_only_reason": "Set by its environment variable when the backend starts"
 1113          },
 1114          {
 1115            "key": "unitree_r1.workspace",
 1116            "domain": "unitree_r1",
 1117            "robot_id": "unitree_r1",
 1118            "label": "Unitree R1 project",
 1119            "description": "",
 1120            "type": "path",
 1121            "effective_value": "/home/member1/robot_project/unitree_r1",
 1122            "configured_value": null,
 1123            "default_value": "",
 1124            "source": "default",
 1125            "units": null,
 1126            "editable": false,
 1127            "restart_required": false,
 1128            "pending_restart": false,
 1129            "persistable": false,
 1130            "sensitive": false,
 1131            "env": "UNITREE_R1_ROOT",
 1132            "enum_values": null,
 1133            "minimum": null,
 1134            "maximum": null,
 1135            "pattern": null,
 1136            "read_only_reason": "Set by its environment variable when the backend starts"
 1137          },
 1138          {
 1139            "key": "unitree_r1.audit_enabled",
 1140            "domain": "unitree_r1",
 1141            "robot_id": "unitree_r1",
 1142            "label": "R1 command audit",
 1143            "description": "",
 1144            "type": "bool",
 1145            "effective_value": true,
 1146            "configured_value": null,
 1147            "default_value": true,
 1148            "source": "code",
 1149            "units": null,
 1150            "editable": false,
 1151            "restart_required": false,
 1152            "pending_restart": false,
 1153            "persistable": false,
 1154            "sensitive": false,
 1155            "env": null,
 1156            "enum_values": null,
 1157            "minimum": null,
 1158            "maximum": null,
 1159            "pattern": null,
 1160            "read_only_reason": "The R1 project's own audit (read-only in the dashboard)"
 1161          }
 1162        ]
 1163      },
 1164      {
 1165        "domain": "protected",
 1166        "robot_id": null,
 1167        "label": "Protected runtime status",
 1168        "fields": [
 1169          {
 1170            "key": "protected.active_robot",
 1171            "domain": "protected",
 1172            "robot_id": null,
 1173            "label": "Active robot",
 1174            "description": "Operator selection (Robot selector), not a setting",
 1175            "type": "str",
 1176            "effective_value": "booster_t2",
 1177            "configured_value": null,
 1178            "default_value": null,
 1179            "source": "runtime",
 1180            "units": null,
 1181            "editable": false,
 1182            "restart_required": false,
 1183            "pending_restart": false,
 1184            "persistable": false,
 1185            "sensitive": false,
 1186            "env": null,
 1187            "enum_values": null,
 1188            "minimum": null,
 1189            "maximum": null,
 1190            "pattern": null,
 1191            "read_only_reason": "A runtime / safety fact, never a setting"
 1192          },
 1193          {
 1194            "key": "protected.physical_execution_policy",
 1195            "domain": "protected",
 1196            "robot_id": null,
 1197            "label": "Physical execution policy",
 1198            "description": "",
 1199            "type": "str",
 1200            "effective_value": "denied (production policy until Stage 43)",
 1201            "configured_value": null,
 1202            "default_value": null,
 1203            "source": "runtime",
 1204            "units": null,
 1205            "editable": false,
 1206            "restart_required": false,
 1207            "pending_restart": false,
 1208            "persistable": false,
 1209            "sensitive": false,
 1210            "env": null,
 1211            "enum_values": null,
 1212            "minimum": null,
 1213            "maximum": null,
 1214            "pattern": null,
 1215            "read_only_reason": "A runtime / safety fact, never a setting"
 1216          },
 1217          {
 1218            "key": "protected.booster_t2.runtime_owner",
 1219            "domain": "protected",
 1220            "robot_id": "booster_t2",
 1221            "label": "Booster T2: runtime owned here",
 1222            "description": "",
 1223            "type": "bool",
 1224            "effective_value": true,
 1225            "configured_value": null,
 1226            "default_value": null,
 1227            "source": "runtime",
 1228            "units": null,
 1229            "editable": false,
 1230            "restart_required": false,
 1231            "pending_restart": false,
 1232            "persistable": false,
 1233            "sensitive": false,
 1234            "env": null,
 1235            "enum_values": null,
 1236            "minimum": null,
 1237            "maximum": null,
 1238            "pattern": null,
 1239            "read_only_reason": "A runtime / safety fact, never a setting"
 1240          },
 1241          {
 1242            "key": "protected.booster_t2.runtime_state",
 1243            "domain": "protected",
 1244            "robot_id": "booster_t2",
 1245            "label": "Booster T2: runtime state",
 1246            "description": "",
 1247            "type": "str",
 1248            "effective_value": "RUNNING",
 1249            "configured_value": null,
 1250            "default_value": null,
 1251            "source": "runtime",
 1252            "units": null,
 1253            "editable": false,
 1254            "restart_required": false,
 1255            "pending_restart": false,
 1256            "persistable": false,
 1257            "sensitive": false,
 1258            "env": null,
 1259            "enum_values": null,
 1260            "minimum": null,
 1261            "maximum": null,
 1262            "pattern": null,
 1263            "read_only_reason": "A runtime / safety fact, never a setting"
 1264          },
 1265          {
 1266            "key": "protected.booster_t2.connection_state",
 1267            "domain": "protected",
 1268            "robot_id": "booster_t2",
 1269            "label": "Booster T2: connection",
 1270            "description": "",
 1271            "type": "str",
 1272            "effective_value": "CONNECTED",
 1273            "configured_value": null,
 1274            "default_value": null,
 1275            "source": "runtime",
 1276            "units": null,
 1277            "editable": false,
 1278            "restart_required": false,
 1279            "pending_restart": false,
 1280            "persistable": false,
 1281            "sensitive": false,
 1282            "env": null,
 1283            "enum_values": null,
 1284            "minimum": null,
 1285            "maximum": null,
 1286            "pattern": null,
 1287            "read_only_reason": "A runtime / safety fact, never a setting"
 1288          },
 1289          {
 1290            "key": "protected.booster_t2.physical_execution_allowed",
 1291            "domain": "protected",
 1292            "robot_id": "booster_t2",
 1293            "label": "Booster T2: physical execution allowed",
 1294            "description": "",
 1295            "type": "bool",
 1296            "effective_value": false,
 1297            "configured_value": null,
 1298            "default_value": null,
 1299            "source": "runtime",
 1300            "units": null,
 1301            "editable": false,
 1302            "restart_required": false,
 1303            "pending_restart": false,
 1304            "persistable": false,
 1305            "sensitive": false,
 1306            "env": null,
 1307            "enum_values": null,
 1308            "minimum": null,
 1309            "maximum": null,
 1310            "pattern": null,
 1311            "read_only_reason": "A runtime / safety fact, never a setting"
 1312          },
 1313          {
 1314            "key": "protected.booster_t2.hardware_acceptance",
 1315            "domain": "protected",
 1316            "robot_id": "booster_t2",
 1317            "label": "Booster T2: hardware acceptance",
 1318            "description": "",
 1319            "type": "str",
 1320            "effective_value": "NOT_ACCEPTED",
 1321            "configured_value": null,
 1322            "default_value": null,
 1323            "source": "runtime",
 1324            "units": null,
 1325            "editable": false,
 1326            "restart_required": false,
 1327            "pending_restart": false,
 1328            "persistable": false,
 1329            "sensitive": false,
 1330            "env": null,
 1331            "enum_values": null,
 1332            "minimum": null,
 1333            "maximum": null,
 1334            "pattern": null,
 1335            "read_only_reason": "A runtime / safety fact, never a setting"
 1336          },
 1337          {
 1338            "key": "protected.booster_t2.prerequisite.supports_physical",
 1339            "domain": "protected",
 1340            "robot_id": "booster_t2",
 1341            "label": "Booster T2: Robot has a hardware adapter",
 1342            "description": "",
 1343            "type": "bool",
 1344            "effective_value": true,
 1345            "configured_value": null,
 1346            "default_value": null,
 1347            "source": "runtime",
 1348            "units": null,
 1349            "editable": false,
 1350            "restart_required": false,
 1351            "pending_restart": false,
 1352            "persistable": false,
 1353            "sensitive": false,
 1354            "env": null,
 1355            "enum_values": null,
 1356            "minimum": null,
 1357            "maximum": null,
 1358            "pattern": null,
 1359            "read_only_reason": "A runtime / safety fact, never a setting"
 1360          },
 1361          {
 1362            "key": "protected.booster_t2.prerequisite.backend_configured",
 1363            "domain": "protected",
 1364            "robot_id": "booster_t2",
 1365            "label": "Booster T2: Hardware backend configured",
 1366            "description": "no Booster RPC service is configured for this process; physical execution is disabled by policy",
 1367            "type": "bool",
 1368            "effective_value": false,
 1369            "configured_value": null,
 1370            "default_value": null,
 1371            "source": "runtime",
 1372            "units": null,
 1373            "editable": false,
 1374            "restart_required": false,
 1375            "pending_restart": false,
 1376            "persistable": false,
 1377            "sensitive": false,
 1378            "env": null,
 1379            "enum_values": null,
 1380            "minimum": null,
 1381            "maximum": null,
 1382            "pattern": null,
 1383            "read_only_reason": "A runtime / safety fact, never a setting"
 1384          },
 1385          {
 1386            "key": "protected.booster_t2.prerequisite.policy_enabled",
 1387            "domain": "protected",
 1388            "robot_id": "booster_t2",
 1389            "label": "Booster T2: Physical execution policy enabled",
 1390            "description": "",
 1391            "type": "bool",
 1392            "effective_value": false,
 1393            "configured_value": null,
 1394            "default_value": null,
 1395            "source": "runtime",
 1396            "units": null,
 1397            "editable": false,
 1398            "restart_required": false,
 1399            "pending_restart": false,
 1400            "persistable": false,
 1401            "sensitive": false,
 1402            "env": null,
 1403            "enum_values": null,
 1404            "minimum": null,
 1405            "maximum": null,
 1406            "pattern": null,
 1407            "read_only_reason": "A runtime / safety fact, never a setting"
 1408          },
 1409          {
 1410            "key": "protected.booster_t2.prerequisite.target_active",
 1411            "domain": "protected",
 1412            "robot_id": "booster_t2",
 1413            "label": "Booster T2: Robot is the active robot",
 1414            "description": "",
 1415            "type": "bool",
 1416            "effective_value": true,
 1417            "configured_value": null,
 1418            "default_value": null,
 1419            "source": "runtime",
 1420            "units": null,
 1421            "editable": false,
 1422            "restart_required": false,
 1423            "pending_restart": false,
 1424            "persistable": false,
 1425            "sensitive": false,
 1426            "env": null,
 1427            "enum_values": null,
 1428            "minimum": null,
 1429            "maximum": null,
 1430            "pattern": null,
 1431            "read_only_reason": "A runtime / safety fact, never a setting"
 1432          },
 1433          {
 1434            "key": "protected.booster_t2.prerequisite.not_switching",
 1435            "domain": "protected",
 1436            "robot_id": "booster_t2",
 1437            "label": "Booster T2: No robot switch in progress",
 1438            "description": "",
 1439            "type": "bool",
 1440            "effective_value": true,
 1441            "configured_value": null,
 1442            "default_value": null,
 1443            "source": "runtime",
 1444            "units": null,
 1445            "editable": false,
 1446            "restart_required": false,
 1447            "pending_restart": false,
 1448            "persistable": false,
 1449            "sensitive": false,
 1450            "env": null,
 1451            "enum_values": null,
 1452            "minimum": null,
 1453            "maximum": null,
 1454            "pattern": null,
 1455            "read_only_reason": "A runtime / safety fact, never a setting"
 1456          },
 1457          {
 1458            "key": "protected.booster_t2.prerequisite.runtime_ready",
 1459            "domain": "protected",
 1460            "robot_id": "booster_t2",
 1461            "label": "Booster T2: Runtime running",
 1462            "description": "",
 1463            "type": "bool",
 1464            "effective_value": true,
 1465            "configured_value": null,
 1466            "default_value": null,
 1467            "source": "runtime",
 1468            "units": null,
 1469            "editable": false,
 1470            "restart_required": false,
 1471            "pending_restart": false,
 1472            "persistable": false,
 1473            "sensitive": false,
 1474            "env": null,
 1475            "enum_values": null,
 1476            "minimum": null,
 1477            "maximum": null,
 1478            "pattern": null,
 1479            "read_only_reason": "A runtime / safety fact, never a setting"
 1480          },
 1481          {
 1482            "key": "protected.booster_t2.prerequisite.link_connected",
 1483            "domain": "protected",
 1484            "robot_id": "booster_t2",
 1485            "label": "Booster T2: Command path connected",
 1486            "description": "",
 1487            "type": "bool",
 1488            "effective_value": true,
 1489            "configured_value": null,
 1490            "default_value": null,
 1491            "source": "runtime",
 1492            "units": null,
 1493            "editable": false,
 1494            "restart_required": false,
 1495            "pending_restart": false,
 1496            "persistable": false,
 1497            "sensitive": false,
 1498            "env": null,
 1499            "enum_values": null,
 1500            "minimum": null,
 1501            "maximum": null,
 1502            "pattern": null,
 1503            "read_only_reason": "A runtime / safety fact, never a setting"
 1504          },
 1505          {
 1506            "key": "protected.booster_t2.prerequisite.telemetry_fresh",
 1507            "domain": "protected",
 1508            "robot_id": "booster_t2",
 1509            "label": "Booster T2: Telemetry fresh",
 1510            "description": "",
 1511            "type": "bool",
 1512            "effective_value": true,
 1513            "configured_value": null,
 1514            "default_value": null,
 1515            "source": "runtime",
 1516            "units": null,
 1517            "editable": false,
 1518            "restart_required": false,
 1519            "pending_restart": false,
 1520            "persistable": false,
 1521            "sensitive": false,
 1522            "env": null,
 1523            "enum_values": null,
 1524            "minimum": null,
 1525            "maximum": null,
 1526            "pattern": null,
 1527            "read_only_reason": "A runtime / safety fact, never a setting"
 1528          },
 1529          {
 1530            "key": "protected.booster_t2.prerequisite.capability_available",
 1531            "domain": "protected",
 1532            "robot_id": "booster_t2",
 1533            "label": "Booster T2: Motions capability available",
 1534            "description": "",
 1535            "type": "bool",
 1536            "effective_value": true,
 1537            "configured_value": null,
 1538            "default_value": null,
 1539            "source": "runtime",
 1540            "units": null,
 1541            "editable": false,
 1542            "restart_required": false,
 1543            "pending_restart": false,
 1544            "persistable": false,
 1545            "sensitive": false,
 1546            "env": null,
 1547            "enum_values": null,
 1548            "minimum": null,
 1549            "maximum": null,
 1550            "pattern": null,
 1551            "read_only_reason": "A runtime / safety fact, never a setting"
 1552          },
 1553          {
 1554            "key": "protected.booster_t2.prerequisite.robot_prerequisites_met",
 1555            "domain": "protected",
 1556            "robot_id": "booster_t2",
 1557            "label": "Booster T2: Robot-specific prerequisites met",
 1558            "description": "",
 1559            "type": "bool",
 1560            "effective_value": false,
 1561            "configured_value": null,
 1562            "default_value": null,
 1563            "source": "runtime",
 1564            "units": null,
 1565            "editable": false,
 1566            "restart_required": false,
 1567            "pending_restart": false,
 1568            "persistable": false,
 1569            "sensitive": false,
 1570            "env": null,
 1571            "enum_values": null,
 1572            "minimum": null,
 1573            "maximum": null,
 1574            "pattern": null,
 1575            "read_only_reason": "A runtime / safety fact, never a setting"
 1576          },
 1577          {
 1578            "key": "protected.booster_t2.prerequisite.hardware_accepted",
 1579            "domain": "protected",
 1580            "robot_id": "booster_t2",
 1581            "label": "Booster T2: Hardware acceptance complete",
 1582            "description": "hardware acceptance NOT_ACCEPTED",
 1583            "type": "bool",
 1584            "effective_value": false,
 1585            "configured_value": null,
 1586            "default_value": null,
 1587            "source": "runtime",
 1588            "units": null,
 1589            "editable": false,
 1590            "restart_required": false,
 1591            "pending_restart": false,
 1592            "persistable": false,
 1593            "sensitive": false,
 1594            "env": null,
 1595            "enum_values": null,
 1596            "minimum": null,
 1597            "maximum": null,
 1598            "pattern": null,
 1599            "read_only_reason": "A runtime / safety fact, never a setting"
 1600          },
 1601          {
 1602            "key": "protected.booster_t2.prerequisite.action_interface",
 1603            "domain": "protected",
 1604            "robot_id": "booster_t2",
 1605            "label": "Booster T2: Booster action interface loaded",
 1606            "description": "",
 1607            "type": "bool",
 1608            "effective_value": true,
 1609            "configured_value": null,
 1610            "default_value": null,
 1611            "source": "runtime",
 1612            "units": null,
 1613            "editable": false,
 1614            "restart_required": false,
 1615            "pending_restart": false,
 1616            "persistable": false,
 1617            "sensitive": false,
 1618            "env": null,
 1619            "enum_values": null,
 1620            "minimum": null,
 1621            "maximum": null,
 1622            "pattern": null,
 1623            "read_only_reason": "A runtime / safety fact, never a setting"
 1624          },
 1625          {
 1626            "key": "protected.booster_t2.prerequisite.port_physical_gate",
 1627            "domain": "protected",
 1628            "robot_id": "booster_t2",
 1629            "label": "Booster T2: Booster action port physical switch",
 1630            "description": "The port is built with physical execution off",
 1631            "type": "bool",
 1632            "effective_value": false,
 1633            "configured_value": null,
 1634            "default_value": null,
 1635            "source": "runtime",
 1636            "units": null,
 1637            "editable": false,
 1638            "restart_required": false,
 1639            "pending_restart": false,
 1640            "persistable": false,
 1641            "sensitive": false,
 1642            "env": null,
 1643            "enum_values": null,
 1644            "minimum": null,
 1645            "maximum": null,
 1646            "pattern": null,
 1647            "read_only_reason": "A runtime / safety fact, never a setting"
 1648          },
 1649          {
 1650            "key": "protected.unitree_r1.runtime_owner",
 1651            "domain": "protected",
 1652            "robot_id": "unitree_r1",
 1653            "label": "Unitree R1: runtime owned here",
 1654            "description": "",
 1655            "type": "bool",
 1656            "effective_value": false,
 1657            "configured_value": null,
 1658            "default_value": null,
 1659            "source": "runtime",
 1660            "units": null,
 1661            "editable": false,
 1662            "restart_required": false,
 1663            "pending_restart": false,
 1664            "persistable": false,
 1665            "sensitive": false,
 1666            "env": null,
 1667            "enum_values": null,
 1668            "minimum": null,
 1669            "maximum": null,
 1670            "pattern": null,
 1671            "read_only_reason": "A runtime / safety fact, never a setting"
 1672          },
 1673          {
 1674            "key": "protected.unitree_r1.runtime_state",
 1675            "domain": "protected",
 1676            "robot_id": "unitree_r1",
 1677            "label": "Unitree R1: runtime state",
 1678            "description": "",
 1679            "type": "str",
 1680            "effective_value": "UNAVAILABLE",
 1681            "configured_value": null,
 1682            "default_value": null,
 1683            "source": "runtime",
 1684            "units": null,
 1685            "editable": false,
 1686            "restart_required": false,
 1687            "pending_restart": false,
 1688            "persistable": false,
 1689            "sensitive": false,
 1690            "env": null,
 1691            "enum_values": null,
 1692            "minimum": null,
 1693            "maximum": null,
 1694            "pattern": null,
 1695            "read_only_reason": "A runtime / safety fact, never a setting"
 1696          },
 1697          {
 1698            "key": "protected.unitree_r1.connection_state",
 1699            "domain": "protected",
 1700            "robot_id": "unitree_r1",
 1701            "label": "Unitree R1: connection",
 1702            "description": "",
 1703            "type": "str",
 1704            "effective_value": "OFFLINE",
 1705            "configured_value": null,
 1706            "default_value": null,
 1707            "source": "runtime",
 1708            "units": null,
 1709            "editable": false,
 1710            "restart_required": false,
 1711            "pending_restart": false,
 1712            "persistable": false,
 1713            "sensitive": false,
 1714            "env": null,
 1715            "enum_values": null,
 1716            "minimum": null,
 1717            "maximum": null,
 1718            "pattern": null,
 1719            "read_only_reason": "A runtime / safety fact, never a setting"
 1720          },
 1721          {
 1722            "key": "protected.unitree_r1.physical_execution_allowed",
 1723            "domain": "protected",
 1724            "robot_id": "unitree_r1",
 1725            "label": "Unitree R1: physical execution allowed",
 1726            "description": "",
 1727            "type": "bool",
 1728            "effective_value": false,
 1729            "configured_value": null,
 1730            "default_value": null,
 1731            "source": "runtime",
 1732            "units": null,
 1733            "editable": false,
 1734            "restart_required": false,
 1735            "pending_restart": false,
 1736            "persistable": false,
 1737            "sensitive": false,
 1738            "env": null,
 1739            "enum_values": null,
 1740            "minimum": null,
 1741            "maximum": null,
 1742            "pattern": null,
 1743            "read_only_reason": "A runtime / safety fact, never a setting"
 1744          },
 1745          {
 1746            "key": "protected.unitree_r1.hardware_acceptance",
 1747            "domain": "protected",
 1748            "robot_id": "unitree_r1",
 1749            "label": "Unitree R1: hardware acceptance",
 1750            "description": "",
 1751            "type": "str",
 1752            "effective_value": "NOT_ACCEPTED",
 1753            "configured_value": null,
 1754            "default_value": null,
 1755            "source": "runtime",
 1756            "units": null,
 1757            "editable": false,
 1758            "restart_required": false,
 1759            "pending_restart": false,
 1760            "persistable": false,
 1761            "sensitive": false,
 1762            "env": null,
 1763            "enum_values": null,
 1764            "minimum": null,
 1765            "maximum": null,
 1766            "pattern": null,
 1767            "read_only_reason": "A runtime / safety fact, never a setting"
 1768          },
 1769          {
 1770            "key": "protected.unitree_r1.prerequisite.supports_physical",
 1771            "domain": "protected",
 1772            "robot_id": "unitree_r1",
 1773            "label": "Unitree R1: Robot has a hardware adapter",
 1774            "description": "",
 1775            "type": "bool",
 1776            "effective_value": true,
 1777            "configured_value": null,
 1778            "default_value": null,
 1779            "source": "runtime",
 1780            "units": null,
 1781            "editable": false,
 1782            "restart_required": false,
 1783            "pending_restart": false,
 1784            "persistable": false,
 1785            "sensitive": false,
 1786            "env": null,
 1787            "enum_values": null,
 1788            "minimum": null,
 1789            "maximum": null,
 1790            "pattern": null,
 1791            "read_only_reason": "A runtime / safety fact, never a setting"
 1792          },
 1793          {
 1794            "key": "protected.unitree_r1.prerequisite.backend_configured",
 1795            "domain": "protected",
 1796            "robot_id": "unitree_r1",
 1797            "label": "Unitree R1: Hardware backend configured",
 1798            "description": "no network interface configured (DASHBOARD_UNITREE_R1_INTERFACE)",
 1799            "type": "bool",
 1800            "effective_value": false,
 1801            "configured_value": null,
 1802            "default_value": null,
 1803            "source": "runtime",
 1804            "units": null,
 1805            "editable": false,
 1806            "restart_required": false,
 1807            "pending_restart": false,
 1808            "persistable": false,
 1809            "sensitive": false,
 1810            "env": null,
 1811            "enum_values": null,
 1812            "minimum": null,
 1813            "maximum": null,
 1814            "pattern": null,
 1815            "read_only_reason": "A runtime / safety fact, never a setting"
 1816          },
 1817          {
 1818            "key": "protected.unitree_r1.prerequisite.policy_enabled",
 1819            "domain": "protected",
 1820            "robot_id": "unitree_r1",
 1821            "label": "Unitree R1: Physical execution policy enabled",
 1822            "description": "",
 1823            "type": "bool",
 1824            "effective_value": false,
 1825            "configured_value": null,
 1826            "default_value": null,
 1827            "source": "runtime",
 1828            "units": null,
 1829            "editable": false,
 1830            "restart_required": false,
 1831            "pending_restart": false,
 1832            "persistable": false,
 1833            "sensitive": false,
 1834            "env": null,
 1835            "enum_values": null,
 1836            "minimum": null,
 1837            "maximum": null,
 1838            "pattern": null,
 1839            "read_only_reason": "A runtime / safety fact, never a setting"
 1840          },
 1841          {
 1842            "key": "protected.unitree_r1.prerequisite.target_active",
 1843            "domain": "protected",
 1844            "robot_id": "unitree_r1",
 1845            "label": "Unitree R1: Robot is the active robot",
 1846            "description": "",
 1847            "type": "bool",
 1848            "effective_value": false,
 1849            "configured_value": null,
 1850            "default_value": null,
 1851            "source": "runtime",
 1852            "units": null,
 1853            "editable": false,
 1854            "restart_required": false,
 1855            "pending_restart": false,
 1856            "persistable": false,
 1857            "sensitive": false,
 1858            "env": null,
 1859            "enum_values": null,
 1860            "minimum": null,
 1861            "maximum": null,
 1862            "pattern": null,
 1863            "read_only_reason": "A runtime / safety fact, never a setting"
 1864          },
 1865          {
 1866            "key": "protected.unitree_r1.prerequisite.not_switching",
 1867            "domain": "protected",
 1868            "robot_id": "unitree_r1",
 1869            "label": "Unitree R1: No robot switch in progress",
 1870            "description": "physical motion refused: the unitree_r1 runtime is UNLOADED",
 1871            "type": "bool",
 1872            "effective_value": true,
 1873            "configured_value": null,
 1874            "default_value": null,
 1875            "source": "runtime",
 1876            "units": null,
 1877            "editable": false,
 1878            "restart_required": false,
 1879            "pending_restart": false,
 1880            "persistable": false,
 1881            "sensitive": false,
 1882            "env": null,
 1883            "enum_values": null,
 1884            "minimum": null,
 1885            "maximum": null,
 1886            "pattern": null,
 1887            "read_only_reason": "A runtime / safety fact, never a setting"
 1888          },
 1889          {
 1890            "key": "protected.unitree_r1.prerequisite.runtime_ready",
 1891            "domain": "protected",
 1892            "robot_id": "unitree_r1",
 1893            "label": "Unitree R1: Runtime running",
 1894            "description": "physical motion refused: the unitree_r1 runtime is UNLOADED",
 1895            "type": "bool",
 1896            "effective_value": false,
 1897            "configured_value": null,
 1898            "default_value": null,
 1899            "source": "runtime",
 1900            "units": null,
 1901            "editable": false,
 1902            "restart_required": false,
 1903            "pending_restart": false,
 1904            "persistable": false,
 1905            "sensitive": false,
 1906            "env": null,
 1907            "enum_values": null,
 1908            "minimum": null,
 1909            "maximum": null,
 1910            "pattern": null,
 1911            "read_only_reason": "A runtime / safety fact, never a setting"
 1912          },
 1913          {
 1914            "key": "protected.unitree_r1.prerequisite.link_connected",
 1915            "domain": "protected",
 1916            "robot_id": "unitree_r1",
 1917            "label": "Unitree R1: Command path connected",
 1918            "description": "not evaluated: an earlier check refused",
 1919            "type": "bool",
 1920            "effective_value": null,
 1921            "configured_value": null,
 1922            "default_value": null,
 1923            "source": "runtime",
 1924            "units": null,
 1925            "editable": false,
 1926            "restart_required": false,
 1927            "pending_restart": false,
 1928            "persistable": false,
 1929            "sensitive": false,
 1930            "env": null,
 1931            "enum_values": null,
 1932            "minimum": null,
 1933            "maximum": null,
 1934            "pattern": null,
 1935            "read_only_reason": "A runtime / safety fact, never a setting"
 1936          },
 1937          {
 1938            "key": "protected.unitree_r1.prerequisite.telemetry_fresh",
 1939            "domain": "protected",
 1940            "robot_id": "unitree_r1",
 1941            "label": "Unitree R1: Telemetry fresh",
 1942            "description": "not evaluated: an earlier check refused",
 1943            "type": "bool",
 1944            "effective_value": null,
 1945            "configured_value": null,
 1946            "default_value": null,
 1947            "source": "runtime",
 1948            "units": null,
 1949            "editable": false,
 1950            "restart_required": false,
 1951            "pending_restart": false,
 1952            "persistable": false,
 1953            "sensitive": false,
 1954            "env": null,
 1955            "enum_values": null,
 1956            "minimum": null,
 1957            "maximum": null,
 1958            "pattern": null,
 1959            "read_only_reason": "A runtime / safety fact, never a setting"
 1960          },
 1961          {
 1962            "key": "protected.unitree_r1.prerequisite.capability_available",
 1963            "domain": "protected",
 1964            "robot_id": "unitree_r1",
 1965            "label": "Unitree R1: Motions capability available",
 1966            "description": "",
 1967            "type": "bool",
 1968            "effective_value": true,
 1969            "configured_value": null,
 1970            "default_value": null,
 1971            "source": "runtime",
 1972            "units": null,
 1973            "editable": false,
 1974            "restart_required": false,
 1975            "pending_restart": false,
 1976            "persistable": false,
 1977            "sensitive": false,
 1978            "env": null,
 1979            "enum_values": null,
 1980            "minimum": null,
 1981            "maximum": null,
 1982            "pattern": null,
 1983            "read_only_reason": "A runtime / safety fact, never a setting"
 1984          },
 1985          {
 1986            "key": "protected.unitree_r1.prerequisite.robot_prerequisites_met",
 1987            "domain": "protected",
 1988            "robot_id": "unitree_r1",
 1989            "label": "Unitree R1: Robot-specific prerequisites met",
 1990            "description": "",
 1991            "type": "bool",
 1992            "effective_value": false,
 1993            "configured_value": null,
 1994            "default_value": null,
 1995            "source": "runtime",
 1996            "units": null,
 1997            "editable": false,
 1998            "restart_required": false,
 1999            "pending_restart": false,
 2000            "persistable": false,
 2001            "sensitive": false,
 2002            "env": null,
 2003            "enum_values": null,
 2004            "minimum": null,
 2005            "maximum": null,
 2006            "pattern": null,
 2007            "read_only_reason": "A runtime / safety fact, never a setting"
 2008          },
 2009          {
 2010            "key": "protected.unitree_r1.prerequisite.hardware_accepted",
 2011            "domain": "protected",
 2012            "robot_id": "unitree_r1",
 2013            "label": "Unitree R1: Hardware acceptance complete",
 2014            "description": "hardware acceptance NOT_ACCEPTED",
 2015            "type": "bool",
 2016            "effective_value": false,
 2017            "configured_value": null,
 2018            "default_value": null,
 2019            "source": "runtime",
 2020            "units": null,
 2021            "editable": false,
 2022            "restart_required": false,
 2023            "pending_restart": false,
 2024            "persistable": false,
 2025            "sensitive": false,
 2026            "env": null,
 2027            "enum_values": null,
 2028            "minimum": null,
 2029            "maximum": null,
 2030            "pattern": null,
 2031            "read_only_reason": "A runtime / safety fact, never a setting"
 2032          },
 2033          {
 2034            "key": "protected.unitree_r1.prerequisite.commands_enabled",
 2035            "domain": "protected",
 2036            "robot_id": "unitree_r1",
 2037            "label": "Unitree R1: R1 commands enabled",
 2038            "description": "adapter command_execution_enabled (off in the registry)",
 2039            "type": "bool",
 2040            "effective_value": false,
 2041            "configured_value": null,
 2042            "default_value": null,
 2043            "source": "runtime",
 2044            "units": null,
 2045            "editable": false,
 2046            "restart_required": false,
 2047            "pending_restart": false,
 2048            "persistable": false,
 2049            "sensitive": false,
 2050            "env": null,
 2051            "enum_values": null,
 2052            "minimum": null,
 2053            "maximum": null,
 2054            "pattern": null,
 2055            "read_only_reason": "A runtime / safety fact, never a setting"
 2056          },
 2057          {
 2058            "key": "protected.unitree_r1.prerequisite.runtime_loaded",
 2059            "domain": "protected",
 2060            "robot_id": "unitree_r1",
 2061            "label": "Unitree R1: R1Robot runtime loaded",
 2062            "description": "",
 2063            "type": "bool",
 2064            "effective_value": false,
 2065            "configured_value": null,
 2066            "default_value": null,
 2067            "source": "runtime",
 2068            "units": null,
 2069            "editable": false,
 2070            "restart_required": false,
 2071            "pending_restart": false,
 2072            "persistable": false,
 2073            "sensitive": false,
 2074            "env": null,
 2075            "enum_values": null,
 2076            "minimum": null,
 2077            "maximum": null,
 2078            "pattern": null,
 2079            "read_only_reason": "A runtime / safety fact, never a setting"
 2080          },
 2081          {
 2082            "key": "protected.unitree_r1.prerequisite.initialized",
 2083            "domain": "protected",
 2084            "robot_id": "unitree_r1",
 2085            "label": "Unitree R1: R1 command client initialized",
 2086            "description": "unknown: runtime not loaded",
 2087            "type": "bool",
 2088            "effective_value": null,
 2089            "configured_value": null,
 2090            "default_value": null,
 2091            "source": "runtime",
 2092            "units": null,
 2093            "editable": false,
 2094            "restart_required": false,
 2095            "pending_restart": false,
 2096            "persistable": false,
 2097            "sensitive": false,
 2098            "env": null,
 2099            "enum_values": null,
 2100            "minimum": null,
 2101            "maximum": null,
 2102            "pattern": null,
 2103            "read_only_reason": "A runtime / safety fact, never a setting"
 2104          },
 2105          {
 2106            "key": "protected.unitree_r1.prerequisite.armed",
 2107            "domain": "protected",
 2108            "robot_id": "unitree_r1",
 2109            "label": "Unitree R1: R1 command session armed",
 2110            "description": "unknown: runtime not loaded",
 2111            "type": "bool",
 2112            "effective_value": null,
 2113            "configured_value": null,
 2114            "default_value": null,
 2115            "source": "runtime",
 2116            "units": null,
 2117            "editable": false,
 2118            "restart_required": false,
 2119            "pending_restart": false,
 2120            "persistable": false,
 2121            "sensitive": false,
 2122            "env": null,
 2123            "enum_values": null,
 2124            "minimum": null,
 2125            "maximum": null,
 2126            "pattern": null,
 2127            "read_only_reason": "A runtime / safety fact, never a setting"
 2128          },
 2129          {
 2130            "key": "protected.unitree_r1.prerequisite.dds_owned",
 2131            "domain": "protected",
 2132            "robot_id": "unitree_r1",
 2133            "label": "Unitree R1: DDS owned by this process",
 2134            "description": "",
 2135            "type": "bool",
 2136            "effective_value": false,
 2137            "configured_value": null,
 2138            "default_value": null,
 2139            "source": "runtime",
 2140            "units": null,
 2141            "editable": false,
 2142            "restart_required": false,
 2143            "pending_restart": false,
 2144            "persistable": false,
 2145            "sensitive": false,
 2146            "env": null,
 2147            "enum_values": null,
 2148            "minimum": null,
 2149            "maximum": null,
 2150            "pattern": null,
 2151            "read_only_reason": "A runtime / safety fact, never a setting"
 2152          }
 2153        ]
 2154      }
 2155    ],
 2156    "issues": [],
 2157    "persistence": {
 2158      "enabled": false,
 2159      "location": "",
 2160      "loaded": false,
 2161      "detail": "Configured values are kept in memory only (lost on restart)"
 2162    },
 2163    "browser_local": [
 2164      "ui.theme",
 2165      "ui.sidebar_collapsed"
 2166    ]
 2167  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 2 | "schema_version": 1, | Configuration field | Sets schema_version to 1,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3 | "revision": 1, | Configuration field | Sets revision to 1,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 4 | "sections": [ | Configuration field | Sets sections to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 5 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 6 | "domain": "dashboard", | Configuration field | Sets domain to "dashboard",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 7 | "robot_id": null, | Configuration field | Sets robot_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 8 | "label": "Dashboard", | Configuration field | Sets label to "Dashboard",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 9 | "fields": [ | Configuration field | Sets fields to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 10 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 11 | "key": "dashboard.version", | Configuration field | Sets key to "dashboard.version",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 12 | "domain": "dashboard", | Configuration field | Sets domain to "dashboard",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 13 | "robot_id": null, | Configuration field | Sets robot_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 14 | "label": "Dashboard version", | Configuration field | Sets label to "Dashboard version",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 15 | "description": "", | Configuration field | Sets description to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 16 | "type": "str", | Configuration field | Sets type to "str",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 17 | "effective_value": "0.1.0", | Configuration field | Sets effective_value to "0.1.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 18 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 19 | "default_value": "0.1.0", | Configuration field | Sets default_value to "0.1.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 20 | "source": "code", | Configuration field | Sets source to "code",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 21 | "units": null, | Configuration field | Sets units to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 22 | "editable": false, | Configuration field | Sets editable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 23 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 24 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 25 | "persistable": false, | Configuration field | Sets persistable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 26 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 27 | "env": null, | Configuration field | Sets env to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 28 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 29 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 30 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 31 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 32 | "read_only_reason": "A fact of the installed code" | Configuration field | Sets read_only_reason to "A fact of the installed code". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 33 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 34 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 35 | "key": "dashboard.host", | Configuration field | Sets key to "dashboard.host",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 36 | "domain": "dashboard", | Configuration field | Sets domain to "dashboard",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 37 | "robot_id": null, | Configuration field | Sets robot_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 38 | "label": "Listen address", | Configuration field | Sets label to "Listen address",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 39 | "description": "", | Configuration field | Sets description to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 40 | "type": "str", | Configuration field | Sets type to "str",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 41 | "effective_value": "127.0.0.1", | Configuration field | Sets effective_value to "127.0.0.1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 42 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 43 | "default_value": "127.0.0.1", | Configuration field | Sets default_value to "127.0.0.1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 44 | "source": "code", | Configuration field | Sets source to "code",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 45 | "units": null, | Configuration field | Sets units to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 46 | "editable": false, | Configuration field | Sets editable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 47 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 48 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 49 | "persistable": false, | Configuration field | Sets persistable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 50 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 51 | "env": null, | Configuration field | Sets env to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 52 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 53 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 54 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 55 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 56 | "read_only_reason": "The dashboard binds loopback only, by design" | Configuration field | Sets read_only_reason to "The dashboard binds loopback only, by design". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 57 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 58 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 59 | "key": "dashboard.port", | Configuration field | Sets key to "dashboard.port",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 60 | "domain": "dashboard", | Configuration field | Sets domain to "dashboard",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 61 | "robot_id": null, | Configuration field | Sets robot_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 62 | "label": "Listen port", | Configuration field | Sets label to "Listen port",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 63 | "description": "", | Configuration field | Sets description to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 64 | "type": "int", | Configuration field | Sets type to "int",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 65 | "effective_value": 8000, | Configuration field | Sets effective_value to 8000,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 66 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 67 | "default_value": 8000, | Configuration field | Sets default_value to 8000,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 68 | "source": "default", | Configuration field | Sets source to "default",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 69 | "units": null, | Configuration field | Sets units to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 70 | "editable": false, | Configuration field | Sets editable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 71 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 72 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 73 | "persistable": false, | Configuration field | Sets persistable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 74 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 75 | "env": "DASHBOARD_PORT", | Configuration field | Sets env to "DASHBOARD_PORT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 76 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 77 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 78 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 79 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 80 | "read_only_reason": "Chosen by the start script (DASHBOARD_PORT)" | Configuration field | Sets read_only_reason to "Chosen by the start script (DASHBOARD_PORT)". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 81 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 82 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 83 | "key": "dashboard.mock_mode", | Configuration field | Sets key to "dashboard.mock_mode",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 84 | "domain": "dashboard", | Configuration field | Sets domain to "dashboard",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 85 | "robot_id": null, | Configuration field | Sets robot_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 86 | "label": "Mock mode", | Configuration field | Sets label to "Mock mode",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 87 | "description": "Simulated robot data instead of ROS 2 (labelled MOCK everywhere)", | Configuration field | Sets description to "Simulated robot data instead of ROS 2 (labelled MOCK everywhere)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 88 | "type": "bool", | Configuration field | Sets type to "bool",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 89 | "effective_value": false, | Configuration field | Sets effective_value to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 90 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 91 | "default_value": true, | Configuration field | Sets default_value to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 92 | "source": "default", | Configuration field | Sets source to "default",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 93 | "units": null, | Configuration field | Sets units to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 94 | "editable": true, | Configuration field | Sets editable to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 95 | "restart_required": true, | Configuration field | Sets restart_required to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 96 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 97 | "persistable": true, | Configuration field | Sets persistable to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 98 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 99 | "env": "DASHBOARD_MOCK_MODE", | Configuration field | Sets env to "DASHBOARD_MOCK_MODE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 100 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 101 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 102 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 103 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 104 | "read_only_reason": "" | Configuration field | Sets read_only_reason to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 105 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 106 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 107 | "key": "dashboard.mock_scenario", | Configuration field | Sets key to "dashboard.mock_scenario",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 108 | "domain": "dashboard", | Configuration field | Sets domain to "dashboard",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 109 | "robot_id": null, | Configuration field | Sets robot_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 110 | "label": "Mock scenario", | Configuration field | Sets label to "Mock scenario",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 111 | "description": "", | Configuration field | Sets description to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 112 | "type": "enum", | Configuration field | Sets type to "enum",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 113 | "effective_value": "demo", | Configuration field | Sets effective_value to "demo",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 114 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 115 | "default_value": "demo", | Configuration field | Sets default_value to "demo",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 116 | "source": "default", | Configuration field | Sets source to "default",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 117 | "units": null, | Configuration field | Sets units to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 118 | "editable": true, | Configuration field | Sets editable to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 119 | "restart_required": true, | Configuration field | Sets restart_required to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 120 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 121 | "persistable": true, | Configuration field | Sets persistable to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 122 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 123 | "env": "DASHBOARD_MOCK_SCENARIO", | Configuration field | Sets env to "DASHBOARD_MOCK_SCENARIO",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 124 | "enum_values": [ | Configuration field | Sets enum_values to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 125 | "demo", | Statement / continuation | Contributes "demo", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 126 | "idle" | Statement / continuation | Contributes "idle" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 127 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 128 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 129 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 130 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 131 | "read_only_reason": "" | Configuration field | Sets read_only_reason to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 132 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 133 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 134 | "key": "dashboard.telemetry_hz", | Configuration field | Sets key to "dashboard.telemetry_hz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 135 | "domain": "dashboard", | Configuration field | Sets domain to "dashboard",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 136 | "robot_id": null, | Configuration field | Sets robot_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 137 | "label": "Telemetry rate", | Configuration field | Sets label to "Telemetry rate",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 138 | "description": "WebSocket snapshot rate (applied live)", | Configuration field | Sets description to "WebSocket snapshot rate (applied live)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 139 | "type": "float", | Configuration field | Sets type to "float",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 140 | "effective_value": 5.0, | Configuration field | Sets effective_value to 5.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 141 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 142 | "default_value": 5.0, | Configuration field | Sets default_value to 5.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 143 | "source": "environment", | Configuration field | Sets source to "environment",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 144 | "units": "Hz", | Configuration field | Sets units to "Hz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 145 | "editable": true, | Configuration field | Sets editable to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 146 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 147 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 148 | "persistable": true, | Configuration field | Sets persistable to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 149 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 150 | "env": "DASHBOARD_TELEMETRY_HZ", | Configuration field | Sets env to "DASHBOARD_TELEMETRY_HZ",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 151 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 152 | "minimum": 0.5, | Configuration field | Sets minimum to 0.5,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 153 | "maximum": 20.0, | Configuration field | Sets maximum to 20.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 154 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 155 | "read_only_reason": "Overridden by DASHBOARD_TELEMETRY_HZ (environment); a configured value takes effect only without it" | Configuration field | Sets read_only_reason to "Overridden by DASHBOARD_TELEMETRY_HZ (environment); a configured value takes effect only without it". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 156 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 157 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 158 | "key": "dashboard.log_buffer_size", | Configuration field | Sets key to "dashboard.log_buffer_size",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 159 | "domain": "dashboard", | Configuration field | Sets domain to "dashboard",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 160 | "robot_id": null, | Configuration field | Sets robot_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 161 | "label": "Log buffer", | Configuration field | Sets label to "Log buffer",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 162 | "description": "In-memory log entries kept (lost on restart)", | Configuration field | Sets description to "In-memory log entries kept (lost on restart)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 163 | "type": "int", | Configuration field | Sets type to "int",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 164 | "effective_value": 2000, | Configuration field | Sets effective_value to 2000,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 165 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 166 | "default_value": 2000, | Configuration field | Sets default_value to 2000,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 167 | "source": "default", | Configuration field | Sets source to "default",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 168 | "units": "entries", | Configuration field | Sets units to "entries",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 169 | "editable": true, | Configuration field | Sets editable to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 170 | "restart_required": true, | Configuration field | Sets restart_required to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 171 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 172 | "persistable": true, | Configuration field | Sets persistable to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 173 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 174 | "env": "DASHBOARD_LOG_BUFFER", | Configuration field | Sets env to "DASHBOARD_LOG_BUFFER",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 175 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 176 | "minimum": 100.0, | Configuration field | Sets minimum to 100.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 177 | "maximum": 100000.0, | Configuration field | Sets maximum to 100000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 178 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 179 | "read_only_reason": "" | Configuration field | Sets read_only_reason to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 180 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 181 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 182 | "key": "dashboard.data_dir", | Configuration field | Sets key to "dashboard.data_dir",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 183 | "domain": "dashboard", | Configuration field | Sets domain to "dashboard",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 184 | "robot_id": null, | Configuration field | Sets robot_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 185 | "label": "Data directory", | Configuration field | Sets label to "Data directory",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 186 | "description": "Dashboard-owned replay and configuration files", | Configuration field | Sets description to "Dashboard-owned replay and configuration files",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 187 | "type": "path", | Configuration field | Sets type to "path",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 188 | "effective_value": "", | Configuration field | Sets effective_value to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 189 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 190 | "default_value": "", | Configuration field | Sets default_value to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 191 | "source": "default", | Configuration field | Sets source to "default",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 192 | "units": null, | Configuration field | Sets units to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 193 | "editable": false, | Configuration field | Sets editable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 194 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 195 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 196 | "persistable": false, | Configuration field | Sets persistable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 197 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 198 | "env": "DASHBOARD_DATA_DIR", | Configuration field | Sets env to "DASHBOARD_DATA_DIR",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 199 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 200 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 201 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 202 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 203 | "read_only_reason": "Where configuration is persisted: environment only" | Configuration field | Sets read_only_reason to "Where configuration is persisted: environment only". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 204 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 205 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 206 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 207 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 208 | "domain": "common", | Configuration field | Sets domain to "common",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 209 | "robot_id": null, | Configuration field | Sets robot_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 210 | "label": "Common policy", | Configuration field | Sets label to "Common policy",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 211 | "fields": [ | Configuration field | Sets fields to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 212 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 213 | "key": "common.local_only", | Configuration field | Sets key to "common.local_only",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 214 | "domain": "common", | Configuration field | Sets domain to "common",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 215 | "robot_id": null, | Configuration field | Sets robot_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 216 | "label": "Local only", | Configuration field | Sets label to "Local only",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 217 | "description": "", | Configuration field | Sets description to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 218 | "type": "bool", | Configuration field | Sets type to "bool",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 219 | "effective_value": true, | Configuration field | Sets effective_value to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 220 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 221 | "default_value": true, | Configuration field | Sets default_value to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 222 | "source": "code", | Configuration field | Sets source to "code",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 223 | "units": null, | Configuration field | Sets units to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 224 | "editable": false, | Configuration field | Sets editable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 225 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 226 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 227 | "persistable": false, | Configuration field | Sets persistable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 228 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 229 | "env": null, | Configuration field | Sets env to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 230 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 231 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 232 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 233 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 234 | "read_only_reason": "The dashboard binds loopback only, by design" | Configuration field | Sets read_only_reason to "The dashboard binds loopback only, by design". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 235 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 236 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 237 | "key": "common.log_query_limit", | Configuration field | Sets key to "common.log_query_limit",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 238 | "domain": "common", | Configuration field | Sets domain to "common",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 239 | "robot_id": null, | Configuration field | Sets robot_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 240 | "label": "Log query limit", | Configuration field | Sets label to "Log query limit",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 241 | "description": "", | Configuration field | Sets description to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 242 | "type": "int", | Configuration field | Sets type to "int",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 243 | "effective_value": 2000, | Configuration field | Sets effective_value to 2000,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 244 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 245 | "default_value": 2000, | Configuration field | Sets default_value to 2000,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 246 | "source": "code", | Configuration field | Sets source to "code",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 247 | "units": "entries", | Configuration field | Sets units to "entries",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 248 | "editable": false, | Configuration field | Sets editable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 249 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 250 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 251 | "persistable": false, | Configuration field | Sets persistable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 252 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 253 | "env": null, | Configuration field | Sets env to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 254 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 255 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 256 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 257 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 258 | "read_only_reason": "A bound of the log API" | Configuration field | Sets read_only_reason to "A bound of the log API". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 259 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 260 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 261 | "key": "common.replay_import_limit", | Configuration field | Sets key to "common.replay_import_limit",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 262 | "domain": "common", | Configuration field | Sets domain to "common",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 263 | "robot_id": null, | Configuration field | Sets robot_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 264 | "label": "Replay import limit", | Configuration field | Sets label to "Replay import limit",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 265 | "description": "", | Configuration field | Sets description to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 266 | "type": "int", | Configuration field | Sets type to "int",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 267 | "effective_value": 8388608, | Configuration field | Sets effective_value to 8388608,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 268 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 269 | "default_value": 8388608, | Configuration field | Sets default_value to 8388608,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 270 | "source": "code", | Configuration field | Sets source to "code",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 271 | "units": "bytes", | Configuration field | Sets units to "bytes",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 272 | "editable": false, | Configuration field | Sets editable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 273 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 274 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 275 | "persistable": false, | Configuration field | Sets persistable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 276 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 277 | "env": null, | Configuration field | Sets env to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 278 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 279 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 280 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 281 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 282 | "read_only_reason": "A bound of the replay import" | Configuration field | Sets read_only_reason to "A bound of the replay import". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 283 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 284 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 285 | "key": "common.ai_planner", | Configuration field | Sets key to "common.ai_planner",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 286 | "domain": "common", | Configuration field | Sets domain to "common",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 287 | "robot_id": null, | Configuration field | Sets robot_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 288 | "label": "AI planner", | Configuration field | Sets label to "AI planner",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 289 | "description": "", | Configuration field | Sets description to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 290 | "type": "str", | Configuration field | Sets type to "str",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 291 | "effective_value": "mock", | Configuration field | Sets effective_value to "mock",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 292 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 293 | "default_value": "mock", | Configuration field | Sets default_value to "mock",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 294 | "source": "code", | Configuration field | Sets source to "code",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 295 | "units": null, | Configuration field | Sets units to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 296 | "editable": false, | Configuration field | Sets editable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 297 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 298 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 299 | "persistable": false, | Configuration field | Sets persistable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 300 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 301 | "env": null, | Configuration field | Sets env to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 302 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 303 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 304 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 305 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 306 | "read_only_reason": "No language-model planner is integrated (deterministic mock only)" | Configuration field | Sets read_only_reason to "No language-model planner is integrated (deterministic mock only)". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 307 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 308 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 309 | "key": "common.command_target", | Configuration field | Sets key to "common.command_target",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 310 | "domain": "common", | Configuration field | Sets domain to "common",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 311 | "robot_id": null, | Configuration field | Sets robot_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 312 | "label": "Command target", | Configuration field | Sets label to "Command target",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 313 | "description": "", | Configuration field | Sets description to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 314 | "type": "str", | Configuration field | Sets type to "str",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 315 | "effective_value": "explicit robot id", | Configuration field | Sets effective_value to "explicit robot id",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 316 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 317 | "default_value": "explicit robot id", | Configuration field | Sets default_value to "explicit robot id",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 318 | "source": "code", | Configuration field | Sets source to "code",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 319 | "units": null, | Configuration field | Sets units to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 320 | "editable": false, | Configuration field | Sets editable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 321 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 322 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 323 | "persistable": false, | Configuration field | Sets persistable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 324 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 325 | "env": null, | Configuration field | Sets env to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 326 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 327 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 328 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 329 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 330 | "read_only_reason": "Commands always name their robot; 'active' is for reads only" | Configuration field | Sets read_only_reason to "Commands always name their robot; 'active' is for reads only". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 331 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 332 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 333 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 334 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 335 | "domain": "booster_t2", | Configuration field | Sets domain to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 336 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 337 | "label": "Booster T2", | Configuration field | Sets label to "Booster T2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 338 | "fields": [ | Configuration field | Sets fields to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 339 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 340 | "key": "booster_t2.identity.variant", | Configuration field | Sets key to "booster_t2.identity.variant",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 341 | "domain": "booster_t2", | Configuration field | Sets domain to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 342 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 343 | "label": "Variant", | Configuration field | Sets label to "Variant",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 344 | "description": "", | Configuration field | Sets description to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 345 | "type": "str", | Configuration field | Sets type to "str",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 346 | "effective_value": "T2 \\u00b7 31 DoF", | Configuration field | Sets effective_value to "T2 \\u00b7 31 DoF",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 347 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 348 | "default_value": "T2 \\u00b7 31 DoF", | Configuration field | Sets default_value to "T2 \\u00b7 31 DoF",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 349 | "source": "code", | Configuration field | Sets source to "code",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 350 | "units": null, | Configuration field | Sets units to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 351 | "editable": false, | Configuration field | Sets editable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 352 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 353 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 354 | "persistable": false, | Configuration field | Sets persistable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 355 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 356 | "env": null, | Configuration field | Sets env to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 357 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 358 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 359 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 360 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 361 | "read_only_reason": "The T2 hardware variant" | Configuration field | Sets read_only_reason to "The T2 hardware variant". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 362 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 363 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 364 | "key": "booster_t2.workspace", | Configuration field | Sets key to "booster_t2.workspace",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 365 | "domain": "booster_t2", | Configuration field | Sets domain to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 366 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 367 | "label": "Workspace", | Configuration field | Sets label to "Workspace",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 368 | "description": "", | Configuration field | Sets description to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 369 | "type": "path", | Configuration field | Sets type to "path",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 370 | "effective_value": "/home/member1/robot_project/booster_t2", | Configuration field | Sets effective_value to "/home/member1/robot_project/booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 371 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 372 | "default_value": "/home/member1/robot_project/booster_t2", | Configuration field | Sets default_value to "/home/member1/robot_project/booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 373 | "source": "code", | Configuration field | Sets source to "code",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 374 | "units": null, | Configuration field | Sets units to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 375 | "editable": false, | Configuration field | Sets editable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 376 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 377 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 378 | "persistable": false, | Configuration field | Sets persistable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 379 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 380 | "env": null, | Configuration field | Sets env to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 381 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 382 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 383 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 384 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 385 | "read_only_reason": "The Booster project location" | Configuration field | Sets read_only_reason to "The Booster project location". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 386 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 387 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 388 | "key": "booster_t2.replay_root", | Configuration field | Sets key to "booster_t2.replay_root",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 389 | "domain": "booster_t2", | Configuration field | Sets domain to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 390 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 391 | "label": "Recordings", | Configuration field | Sets label to "Recordings",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 392 | "description": "", | Configuration field | Sets description to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 393 | "type": "path", | Configuration field | Sets type to "path",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 394 | "effective_value": "/nonexistent/rec", | Configuration field | Sets effective_value to "/nonexistent/rec",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 395 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 396 | "default_value": "/nonexistent/rec", | Configuration field | Sets default_value to "/nonexistent/rec",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 397 | "source": "code", | Configuration field | Sets source to "code",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 398 | "units": null, | Configuration field | Sets units to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 399 | "editable": false, | Configuration field | Sets editable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 400 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 401 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 402 | "persistable": false, | Configuration field | Sets persistable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 403 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 404 | "env": null, | Configuration field | Sets env to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 405 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 406 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 407 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 408 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 409 | "read_only_reason": "Section 30 telemetry directory" | Configuration field | Sets read_only_reason to "Section 30 telemetry directory". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 410 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 411 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 412 | "key": "booster_t2.ros_domain_id", | Configuration field | Sets key to "booster_t2.ros_domain_id",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 413 | "domain": "booster_t2", | Configuration field | Sets domain to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 414 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 415 | "label": "ROS domain id", | Configuration field | Sets label to "ROS domain id",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 416 | "description": "", | Configuration field | Sets description to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 417 | "type": "int", | Configuration field | Sets type to "int",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 418 | "effective_value": 0, | Configuration field | Sets effective_value to 0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 419 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 420 | "default_value": 0, | Configuration field | Sets default_value to 0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 421 | "source": "default", | Configuration field | Sets source to "default",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 422 | "units": null, | Configuration field | Sets units to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 423 | "editable": true, | Configuration field | Sets editable to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 424 | "restart_required": true, | Configuration field | Sets restart_required to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 425 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 426 | "persistable": true, | Configuration field | Sets persistable to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 427 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 428 | "env": "ROS_DOMAIN_ID", | Configuration field | Sets env to "ROS_DOMAIN_ID",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 429 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 430 | "minimum": 0.0, | Configuration field | Sets minimum to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 431 | "maximum": 232.0, | Configuration field | Sets maximum to 232.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 432 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 433 | "read_only_reason": "" | Configuration field | Sets read_only_reason to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 434 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 435 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 436 | "key": "booster_t2.ros_namespace", | Configuration field | Sets key to "booster_t2.ros_namespace",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 437 | "domain": "booster_t2", | Configuration field | Sets domain to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 438 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 439 | "label": "ROS namespace", | Configuration field | Sets label to "ROS namespace",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 440 | "description": "", | Configuration field | Sets description to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 441 | "type": "str", | Configuration field | Sets type to "str",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 442 | "effective_value": "", | Configuration field | Sets effective_value to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 443 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 444 | "default_value": "", | Configuration field | Sets default_value to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 445 | "source": "default", | Configuration field | Sets source to "default",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 446 | "units": null, | Configuration field | Sets units to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 447 | "editable": true, | Configuration field | Sets editable to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 448 | "restart_required": true, | Configuration field | Sets restart_required to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 449 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 450 | "persistable": true, | Configuration field | Sets persistable to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 451 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 452 | "env": "DASHBOARD_ROS_NAMESPACE", | Configuration field | Sets env to "DASHBOARD_ROS_NAMESPACE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 453 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 454 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 455 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 456 | "pattern": "(/[A-Za-z0-9_]+)*", | Configuration field | Sets pattern to "(/[A-Za-z0-9_]+)*",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 457 | "read_only_reason": "" | Configuration field | Sets read_only_reason to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 458 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 459 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 460 | "key": "booster_t2.robot_topics.low_state", | Configuration field | Sets key to "booster_t2.robot_topics.low_state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 461 | "domain": "booster_t2", | Configuration field | Sets domain to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 462 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 463 | "label": "Topic low_state", | Configuration field | Sets label to "Topic low_state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 464 | "description": "", | Configuration field | Sets description to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 465 | "type": "str", | Configuration field | Sets type to "str",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 466 | "effective_value": "/low_state", | Configuration field | Sets effective_value to "/low_state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 467 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 468 | "default_value": "/low_state", | Configuration field | Sets default_value to "/low_state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 469 | "source": "default", | Configuration field | Sets source to "default",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 470 | "units": null, | Configuration field | Sets units to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 471 | "editable": true, | Configuration field | Sets editable to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 472 | "restart_required": true, | Configuration field | Sets restart_required to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 473 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 474 | "persistable": true, | Configuration field | Sets persistable to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 475 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 476 | "env": "DASHBOARD_ROBOT_LOW_STATE_TOPIC", | Configuration field | Sets env to "DASHBOARD_ROBOT_LOW_STATE_TOPIC",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 477 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 478 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 479 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 480 | "pattern": "/[A-Za-z0-9_][A-Za-z0-9_/]{0,126}", | Configuration field | Sets pattern to "/[A-Za-z0-9_][A-Za-z0-9_/]{0,126}",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 481 | "read_only_reason": "" | Configuration field | Sets read_only_reason to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 482 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 483 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 484 | "key": "booster_t2.robot_topics.robot_states", | Configuration field | Sets key to "booster_t2.robot_topics.robot_states",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 485 | "domain": "booster_t2", | Configuration field | Sets domain to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 486 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 487 | "label": "Topic robot_states", | Configuration field | Sets label to "Topic robot_states",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 488 | "description": "", | Configuration field | Sets description to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 489 | "type": "str", | Configuration field | Sets type to "str",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 490 | "effective_value": "/robot_states", | Configuration field | Sets effective_value to "/robot_states",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 491 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 492 | "default_value": "/robot_states", | Configuration field | Sets default_value to "/robot_states",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 493 | "source": "default", | Configuration field | Sets source to "default",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 494 | "units": null, | Configuration field | Sets units to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 495 | "editable": true, | Configuration field | Sets editable to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 496 | "restart_required": true, | Configuration field | Sets restart_required to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 497 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 498 | "persistable": true, | Configuration field | Sets persistable to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 499 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 500 | "env": "DASHBOARD_ROBOT_STATES_TOPIC", | Configuration field | Sets env to "DASHBOARD_ROBOT_STATES_TOPIC",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 501 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 502 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 503 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 504 | "pattern": "/[A-Za-z0-9_][A-Za-z0-9_/]{0,126}", | Configuration field | Sets pattern to "/[A-Za-z0-9_][A-Za-z0-9_/]{0,126}",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 505 | "read_only_reason": "" | Configuration field | Sets read_only_reason to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 506 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 507 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 508 | "key": "booster_t2.robot_topics.odometer", | Configuration field | Sets key to "booster_t2.robot_topics.odometer",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 509 | "domain": "booster_t2", | Configuration field | Sets domain to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 510 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 511 | "label": "Topic odometer", | Configuration field | Sets label to "Topic odometer",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 512 | "description": "", | Configuration field | Sets description to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 513 | "type": "str", | Configuration field | Sets type to "str",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 514 | "effective_value": "/odometer_state", | Configuration field | Sets effective_value to "/odometer_state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 515 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 516 | "default_value": "/odometer_state", | Configuration field | Sets default_value to "/odometer_state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 517 | "source": "default", | Configuration field | Sets source to "default",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 518 | "units": null, | Configuration field | Sets units to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 519 | "editable": true, | Configuration field | Sets editable to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 520 | "restart_required": true, | Configuration field | Sets restart_required to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 521 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 522 | "persistable": true, | Configuration field | Sets persistable to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 523 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 524 | "env": "DASHBOARD_ROBOT_ODOMETER_TOPIC", | Configuration field | Sets env to "DASHBOARD_ROBOT_ODOMETER_TOPIC",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 525 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 526 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 527 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 528 | "pattern": "/[A-Za-z0-9_][A-Za-z0-9_/]{0,126}", | Configuration field | Sets pattern to "/[A-Za-z0-9_][A-Za-z0-9_/]{0,126}",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 529 | "read_only_reason": "" | Configuration field | Sets read_only_reason to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 530 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 531 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 532 | "key": "booster_t2.robot_topics.fall_down", | Configuration field | Sets key to "booster_t2.robot_topics.fall_down",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 533 | "domain": "booster_t2", | Configuration field | Sets domain to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 534 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 535 | "label": "Topic fall_down", | Configuration field | Sets label to "Topic fall_down",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 536 | "description": "", | Configuration field | Sets description to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 537 | "type": "str", | Configuration field | Sets type to "str",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 538 | "effective_value": "/fall_down", | Configuration field | Sets effective_value to "/fall_down",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 539 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 540 | "default_value": "/fall_down", | Configuration field | Sets default_value to "/fall_down",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 541 | "source": "default", | Configuration field | Sets source to "default",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 542 | "units": null, | Configuration field | Sets units to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 543 | "editable": true, | Configuration field | Sets editable to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 544 | "restart_required": true, | Configuration field | Sets restart_required to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 545 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 546 | "persistable": true, | Configuration field | Sets persistable to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 547 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 548 | "env": "DASHBOARD_ROBOT_FALL_DOWN_TOPIC", | Configuration field | Sets env to "DASHBOARD_ROBOT_FALL_DOWN_TOPIC",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 549 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 550 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 551 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 552 | "pattern": "/[A-Za-z0-9_][A-Za-z0-9_/]{0,126}", | Configuration field | Sets pattern to "/[A-Za-z0-9_][A-Za-z0-9_/]{0,126}",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 553 | "read_only_reason": "" | Configuration field | Sets read_only_reason to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 554 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 555 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 556 | "key": "booster_t2.robot_topics.ai_subtitle", | Configuration field | Sets key to "booster_t2.robot_topics.ai_subtitle",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 557 | "domain": "booster_t2", | Configuration field | Sets domain to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 558 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 559 | "label": "Topic ai_subtitle", | Configuration field | Sets label to "Topic ai_subtitle",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 560 | "description": "", | Configuration field | Sets description to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 561 | "type": "str", | Configuration field | Sets type to "str",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 562 | "effective_value": "/ai_subtitle", | Configuration field | Sets effective_value to "/ai_subtitle",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 563 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 564 | "default_value": "/ai_subtitle", | Configuration field | Sets default_value to "/ai_subtitle",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 565 | "source": "default", | Configuration field | Sets source to "default",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 566 | "units": null, | Configuration field | Sets units to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 567 | "editable": true, | Configuration field | Sets editable to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 568 | "restart_required": true, | Configuration field | Sets restart_required to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 569 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 570 | "persistable": true, | Configuration field | Sets persistable to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 571 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 572 | "env": "DASHBOARD_ROBOT_AI_SUBTITLE_TOPIC", | Configuration field | Sets env to "DASHBOARD_ROBOT_AI_SUBTITLE_TOPIC",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 573 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 574 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 575 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 576 | "pattern": "/[A-Za-z0-9_][A-Za-z0-9_/]{0,126}", | Configuration field | Sets pattern to "/[A-Za-z0-9_][A-Za-z0-9_/]{0,126}",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 577 | "read_only_reason": "" | Configuration field | Sets read_only_reason to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 578 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 579 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 580 | "key": "booster_t2.topics.bridge_status", | Configuration field | Sets key to "booster_t2.topics.bridge_status",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 581 | "domain": "booster_t2", | Configuration field | Sets domain to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 582 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 583 | "label": "Bridge topic bridge_status", | Configuration field | Sets label to "Bridge topic bridge_status",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 584 | "description": "", | Configuration field | Sets description to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 585 | "type": "str", | Configuration field | Sets type to "str",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 586 | "effective_value": "/booster_t2/bridge/status", | Configuration field | Sets effective_value to "/booster_t2/bridge/status",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 587 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 588 | "default_value": "/booster_t2/bridge/status", | Configuration field | Sets default_value to "/booster_t2/bridge/status",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 589 | "source": "code", | Configuration field | Sets source to "code",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 590 | "units": null, | Configuration field | Sets units to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 591 | "editable": false, | Configuration field | Sets editable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 592 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 593 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 594 | "persistable": false, | Configuration field | Sets persistable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 595 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 596 | "env": null, | Configuration field | Sets env to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 597 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 598 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 599 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 600 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 601 | "read_only_reason": "Fixed by the booster_t2_ros_bridge topic contract" | Configuration field | Sets read_only_reason to "Fixed by the booster_t2_ros_bridge topic contract". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 602 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 603 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 604 | "key": "booster_t2.topics.bridge_capabilities", | Configuration field | Sets key to "booster_t2.topics.bridge_capabilities",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 605 | "domain": "booster_t2", | Configuration field | Sets domain to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 606 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 607 | "label": "Bridge topic bridge_capabilities", | Configuration field | Sets label to "Bridge topic bridge_capabilities",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 608 | "description": "", | Configuration field | Sets description to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 609 | "type": "str", | Configuration field | Sets type to "str",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 610 | "effective_value": "/booster_t2/bridge/capabilities", | Configuration field | Sets effective_value to "/booster_t2/bridge/capabilities",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 611 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 612 | "default_value": "/booster_t2/bridge/capabilities", | Configuration field | Sets default_value to "/booster_t2/bridge/capabilities",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 613 | "source": "code", | Configuration field | Sets source to "code",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 614 | "units": null, | Configuration field | Sets units to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 615 | "editable": false, | Configuration field | Sets editable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 616 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 617 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 618 | "persistable": false, | Configuration field | Sets persistable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 619 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 620 | "env": null, | Configuration field | Sets env to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 621 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 622 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 623 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 624 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 625 | "read_only_reason": "Fixed by the booster_t2_ros_bridge topic contract" | Configuration field | Sets read_only_reason to "Fixed by the booster_t2_ros_bridge topic contract". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 626 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 627 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 628 | "key": "booster_t2.topics.teleop_status", | Configuration field | Sets key to "booster_t2.topics.teleop_status",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 629 | "domain": "booster_t2", | Configuration field | Sets domain to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 630 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 631 | "label": "Bridge topic teleop_status", | Configuration field | Sets label to "Bridge topic teleop_status",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 632 | "description": "", | Configuration field | Sets description to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 633 | "type": "str", | Configuration field | Sets type to "str",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 634 | "effective_value": "/booster_t2/teleop/status", | Configuration field | Sets effective_value to "/booster_t2/teleop/status",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 635 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 636 | "default_value": "/booster_t2/teleop/status", | Configuration field | Sets default_value to "/booster_t2/teleop/status",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 637 | "source": "code", | Configuration field | Sets source to "code",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 638 | "units": null, | Configuration field | Sets units to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 639 | "editable": false, | Configuration field | Sets editable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 640 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 641 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 642 | "persistable": false, | Configuration field | Sets persistable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 643 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 644 | "env": null, | Configuration field | Sets env to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 645 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 646 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 647 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 648 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 649 | "read_only_reason": "Fixed by the booster_t2_ros_bridge topic contract" | Configuration field | Sets read_only_reason to "Fixed by the booster_t2_ros_bridge topic contract". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 650 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 651 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 652 | "key": "booster_t2.topics.teleop_cmd_vel", | Configuration field | Sets key to "booster_t2.topics.teleop_cmd_vel",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 653 | "domain": "booster_t2", | Configuration field | Sets domain to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 654 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 655 | "label": "Bridge topic teleop_cmd_vel", | Configuration field | Sets label to "Bridge topic teleop_cmd_vel",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 656 | "description": "", | Configuration field | Sets description to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 657 | "type": "str", | Configuration field | Sets type to "str",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 658 | "effective_value": "/booster_t2/teleop/cmd_vel", | Configuration field | Sets effective_value to "/booster_t2/teleop/cmd_vel",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 659 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 660 | "default_value": "/booster_t2/teleop/cmd_vel", | Configuration field | Sets default_value to "/booster_t2/teleop/cmd_vel",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 661 | "source": "code", | Configuration field | Sets source to "code",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 662 | "units": null, | Configuration field | Sets units to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 663 | "editable": false, | Configuration field | Sets editable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 664 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 665 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 666 | "persistable": false, | Configuration field | Sets persistable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 667 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 668 | "env": null, | Configuration field | Sets env to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 669 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 670 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 671 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 672 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 673 | "read_only_reason": "Fixed by the booster_t2_ros_bridge topic contract" | Configuration field | Sets read_only_reason to "Fixed by the booster_t2_ros_bridge topic contract". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 674 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 675 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 676 | "key": "booster_t2.topics.teleop_deadman", | Configuration field | Sets key to "booster_t2.topics.teleop_deadman",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 677 | "domain": "booster_t2", | Configuration field | Sets domain to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 678 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 679 | "label": "Bridge topic teleop_deadman", | Configuration field | Sets label to "Bridge topic teleop_deadman",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 680 | "description": "", | Configuration field | Sets description to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 681 | "type": "str", | Configuration field | Sets type to "str",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 682 | "effective_value": "/booster_t2/teleop/deadman", | Configuration field | Sets effective_value to "/booster_t2/teleop/deadman",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 683 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 684 | "default_value": "/booster_t2/teleop/deadman", | Configuration field | Sets default_value to "/booster_t2/teleop/deadman",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 685 | "source": "code", | Configuration field | Sets source to "code",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 686 | "units": null, | Configuration field | Sets units to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 687 | "editable": false, | Configuration field | Sets editable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 688 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 689 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 690 | "persistable": false, | Configuration field | Sets persistable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 691 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 692 | "env": null, | Configuration field | Sets env to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 693 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 694 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 695 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 696 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 697 | "read_only_reason": "Fixed by the booster_t2_ros_bridge topic contract" | Configuration field | Sets read_only_reason to "Fixed by the booster_t2_ros_bridge topic contract". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 698 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 699 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 700 | "key": "booster_t2.topics.teleop_execute_enable", | Configuration field | Sets key to "booster_t2.topics.teleop_execute_enable",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 701 | "domain": "booster_t2", | Configuration field | Sets domain to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 702 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 703 | "label": "Bridge topic teleop_execute_enable", | Configuration field | Sets label to "Bridge topic teleop_execute_enable",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 704 | "description": "", | Configuration field | Sets description to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 705 | "type": "str", | Configuration field | Sets type to "str",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 706 | "effective_value": "/booster_t2/teleop/execute_enable", | Configuration field | Sets effective_value to "/booster_t2/teleop/execute_enable",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 707 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 708 | "default_value": "/booster_t2/teleop/execute_enable", | Configuration field | Sets default_value to "/booster_t2/teleop/execute_enable",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 709 | "source": "code", | Configuration field | Sets source to "code",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 710 | "units": null, | Configuration field | Sets units to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 711 | "editable": false, | Configuration field | Sets editable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 712 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 713 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 714 | "persistable": false, | Configuration field | Sets persistable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 715 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 716 | "env": null, | Configuration field | Sets env to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 717 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 718 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 719 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 720 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 721 | "read_only_reason": "Fixed by the booster_t2_ros_bridge topic contract" | Configuration field | Sets read_only_reason to "Fixed by the booster_t2_ros_bridge topic contract". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 722 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 723 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 724 | "key": "booster_t2.stale.robot_state_ms", | Configuration field | Sets key to "booster_t2.stale.robot_state_ms",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 725 | "domain": "booster_t2", | Configuration field | Sets domain to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 726 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 727 | "label": "/low_state stale after", | Configuration field | Sets label to "/low_state stale after",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 728 | "description": "", | Configuration field | Sets description to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 729 | "type": "int", | Configuration field | Sets type to "int",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 730 | "effective_value": 1000, | Configuration field | Sets effective_value to 1000,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 731 | "configured_value": 1500, | Configuration field | Sets configured_value to 1500,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 732 | "default_value": 1000, | Configuration field | Sets default_value to 1000,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 733 | "source": "default", | Configuration field | Sets source to "default",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 734 | "units": "ms", | Configuration field | Sets units to "ms",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 735 | "editable": true, | Configuration field | Sets editable to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 736 | "restart_required": true, | Configuration field | Sets restart_required to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 737 | "pending_restart": true, | Configuration field | Sets pending_restart to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 738 | "persistable": true, | Configuration field | Sets persistable to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 739 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 740 | "env": "DASHBOARD_ROBOT_STALE_MS", | Configuration field | Sets env to "DASHBOARD_ROBOT_STALE_MS",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 741 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 742 | "minimum": 100.0, | Configuration field | Sets minimum to 100.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 743 | "maximum": 60000.0, | Configuration field | Sets maximum to 60000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 744 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 745 | "read_only_reason": "" | Configuration field | Sets read_only_reason to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 746 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 747 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 748 | "key": "booster_t2.stale.robot_states_ms", | Configuration field | Sets key to "booster_t2.stale.robot_states_ms",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 749 | "domain": "booster_t2", | Configuration field | Sets domain to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 750 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 751 | "label": "/robot_states stale after", | Configuration field | Sets label to "/robot_states stale after",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 752 | "description": "", | Configuration field | Sets description to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 753 | "type": "int", | Configuration field | Sets type to "int",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 754 | "effective_value": 3000, | Configuration field | Sets effective_value to 3000,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 755 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 756 | "default_value": 3000, | Configuration field | Sets default_value to 3000,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 757 | "source": "default", | Configuration field | Sets source to "default",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 758 | "units": "ms", | Configuration field | Sets units to "ms",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 759 | "editable": true, | Configuration field | Sets editable to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 760 | "restart_required": true, | Configuration field | Sets restart_required to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 761 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 762 | "persistable": true, | Configuration field | Sets persistable to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 763 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 764 | "env": "DASHBOARD_ROBOT_STATES_STALE_MS", | Configuration field | Sets env to "DASHBOARD_ROBOT_STATES_STALE_MS",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 765 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 766 | "minimum": 100.0, | Configuration field | Sets minimum to 100.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 767 | "maximum": 60000.0, | Configuration field | Sets maximum to 60000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 768 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 769 | "read_only_reason": "" | Configuration field | Sets read_only_reason to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 770 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 771 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 772 | "key": "booster_t2.stale.bridge_status_ms", | Configuration field | Sets key to "booster_t2.stale.bridge_status_ms",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 773 | "domain": "booster_t2", | Configuration field | Sets domain to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 774 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 775 | "label": "Bridge status stale after", | Configuration field | Sets label to "Bridge status stale after",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 776 | "description": "", | Configuration field | Sets description to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 777 | "type": "int", | Configuration field | Sets type to "int",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 778 | "effective_value": 2000, | Configuration field | Sets effective_value to 2000,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 779 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 780 | "default_value": 2000, | Configuration field | Sets default_value to 2000,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 781 | "source": "default", | Configuration field | Sets source to "default",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 782 | "units": "ms", | Configuration field | Sets units to "ms",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 783 | "editable": true, | Configuration field | Sets editable to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 784 | "restart_required": true, | Configuration field | Sets restart_required to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 785 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 786 | "persistable": true, | Configuration field | Sets persistable to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 787 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 788 | "env": null, | Configuration field | Sets env to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 789 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 790 | "minimum": 100.0, | Configuration field | Sets minimum to 100.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 791 | "maximum": 60000.0, | Configuration field | Sets maximum to 60000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 792 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 793 | "read_only_reason": "" | Configuration field | Sets read_only_reason to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 794 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 795 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 796 | "key": "booster_t2.stale.capabilities_ms", | Configuration field | Sets key to "booster_t2.stale.capabilities_ms",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 797 | "domain": "booster_t2", | Configuration field | Sets domain to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 798 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 799 | "label": "Capabilities stale after", | Configuration field | Sets label to "Capabilities stale after",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 800 | "description": "", | Configuration field | Sets description to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 801 | "type": "int", | Configuration field | Sets type to "int",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 802 | "effective_value": 2000, | Configuration field | Sets effective_value to 2000,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 803 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 804 | "default_value": 2000, | Configuration field | Sets default_value to 2000,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 805 | "source": "default", | Configuration field | Sets source to "default",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 806 | "units": "ms", | Configuration field | Sets units to "ms",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 807 | "editable": true, | Configuration field | Sets editable to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 808 | "restart_required": true, | Configuration field | Sets restart_required to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 809 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 810 | "persistable": true, | Configuration field | Sets persistable to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 811 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 812 | "env": null, | Configuration field | Sets env to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 813 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 814 | "minimum": 100.0, | Configuration field | Sets minimum to 100.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 815 | "maximum": 60000.0, | Configuration field | Sets maximum to 60000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 816 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 817 | "read_only_reason": "" | Configuration field | Sets read_only_reason to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 818 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 819 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 820 | "key": "booster_t2.stale.teleop_status_ms", | Configuration field | Sets key to "booster_t2.stale.teleop_status_ms",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 821 | "domain": "booster_t2", | Configuration field | Sets domain to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 822 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 823 | "label": "Teleop status stale after", | Configuration field | Sets label to "Teleop status stale after",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 824 | "description": "", | Configuration field | Sets description to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 825 | "type": "int", | Configuration field | Sets type to "int",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 826 | "effective_value": 1000, | Configuration field | Sets effective_value to 1000,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 827 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 828 | "default_value": 1000, | Configuration field | Sets default_value to 1000,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 829 | "source": "default", | Configuration field | Sets source to "default",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 830 | "units": "ms", | Configuration field | Sets units to "ms",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 831 | "editable": true, | Configuration field | Sets editable to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 832 | "restart_required": true, | Configuration field | Sets restart_required to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 833 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 834 | "persistable": true, | Configuration field | Sets persistable to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 835 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 836 | "env": null, | Configuration field | Sets env to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 837 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 838 | "minimum": 100.0, | Configuration field | Sets minimum to 100.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 839 | "maximum": 60000.0, | Configuration field | Sets maximum to 60000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 840 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 841 | "read_only_reason": "" | Configuration field | Sets read_only_reason to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 842 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 843 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 844 | "key": "booster_t2.limits.vx_max", | Configuration field | Sets key to "booster_t2.limits.vx_max",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 845 | "domain": "booster_t2", | Configuration field | Sets domain to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 846 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 847 | "label": "vx limit", | Configuration field | Sets label to "vx limit",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 848 | "description": "", | Configuration field | Sets description to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 849 | "type": "float", | Configuration field | Sets type to "float",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 850 | "effective_value": 1.5, | Configuration field | Sets effective_value to 1.5,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 851 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 852 | "default_value": 1.5, | Configuration field | Sets default_value to 1.5,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 853 | "source": "code", | Configuration field | Sets source to "code",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 854 | "units": "m/s", | Configuration field | Sets units to "m/s",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 855 | "editable": false, | Configuration field | Sets editable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 856 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 857 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 858 | "persistable": false, | Configuration field | Sets persistable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 859 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 860 | "env": null, | Configuration field | Sets env to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 861 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 862 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 863 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 864 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 865 | "read_only_reason": "Safety-relevant: changed only in code review, never from the browser" | Configuration field | Sets read_only_reason to "Safety-relevant: changed only in code review, never from the browser". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 866 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 867 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 868 | "key": "booster_t2.teleop_defaults.vx", | Configuration field | Sets key to "booster_t2.teleop_defaults.vx",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 869 | "domain": "booster_t2", | Configuration field | Sets domain to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 870 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 871 | "label": "vx step default", | Configuration field | Sets label to "vx step default",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 872 | "description": "Keyboard teleop step (applied live)", | Configuration field | Sets description to "Keyboard teleop step (applied live)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 873 | "type": "float", | Configuration field | Sets type to "float",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 874 | "effective_value": 0.1, | Configuration field | Sets effective_value to 0.1,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 875 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 876 | "default_value": 0.08, | Configuration field | Sets default_value to 0.08,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 877 | "source": "persisted", | Configuration field | Sets source to "persisted",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 878 | "units": "m/s", | Configuration field | Sets units to "m/s",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 879 | "editable": true, | Configuration field | Sets editable to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 880 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 881 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 882 | "persistable": true, | Configuration field | Sets persistable to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 883 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 884 | "env": null, | Configuration field | Sets env to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 885 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 886 | "minimum": 0.01, | Configuration field | Sets minimum to 0.01,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 887 | "maximum": 10.0, | Configuration field | Sets maximum to 10.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 888 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 889 | "read_only_reason": "" | Configuration field | Sets read_only_reason to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 890 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 891 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 892 | "key": "booster_t2.limits.vy_max", | Configuration field | Sets key to "booster_t2.limits.vy_max",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 893 | "domain": "booster_t2", | Configuration field | Sets domain to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 894 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 895 | "label": "vy limit", | Configuration field | Sets label to "vy limit",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 896 | "description": "", | Configuration field | Sets description to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 897 | "type": "float", | Configuration field | Sets type to "float",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 898 | "effective_value": 0.5, | Configuration field | Sets effective_value to 0.5,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 899 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 900 | "default_value": 0.5, | Configuration field | Sets default_value to 0.5,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 901 | "source": "code", | Configuration field | Sets source to "code",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 902 | "units": "m/s", | Configuration field | Sets units to "m/s",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 903 | "editable": false, | Configuration field | Sets editable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 904 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 905 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 906 | "persistable": false, | Configuration field | Sets persistable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 907 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 908 | "env": null, | Configuration field | Sets env to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 909 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 910 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 911 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 912 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 913 | "read_only_reason": "Safety-relevant: changed only in code review, never from the browser" | Configuration field | Sets read_only_reason to "Safety-relevant: changed only in code review, never from the browser". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 914 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 915 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 916 | "key": "booster_t2.teleop_defaults.vy", | Configuration field | Sets key to "booster_t2.teleop_defaults.vy",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 917 | "domain": "booster_t2", | Configuration field | Sets domain to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 918 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 919 | "label": "vy step default", | Configuration field | Sets label to "vy step default",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 920 | "description": "Keyboard teleop step (applied live)", | Configuration field | Sets description to "Keyboard teleop step (applied live)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 921 | "type": "float", | Configuration field | Sets type to "float",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 922 | "effective_value": 0.06, | Configuration field | Sets effective_value to 0.06,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 923 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 924 | "default_value": 0.06, | Configuration field | Sets default_value to 0.06,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 925 | "source": "default", | Configuration field | Sets source to "default",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 926 | "units": "m/s", | Configuration field | Sets units to "m/s",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 927 | "editable": true, | Configuration field | Sets editable to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 928 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 929 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 930 | "persistable": true, | Configuration field | Sets persistable to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 931 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 932 | "env": null, | Configuration field | Sets env to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 933 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 934 | "minimum": 0.01, | Configuration field | Sets minimum to 0.01,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 935 | "maximum": 10.0, | Configuration field | Sets maximum to 10.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 936 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 937 | "read_only_reason": "" | Configuration field | Sets read_only_reason to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 938 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 939 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 940 | "key": "booster_t2.limits.vyaw_max", | Configuration field | Sets key to "booster_t2.limits.vyaw_max",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 941 | "domain": "booster_t2", | Configuration field | Sets domain to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 942 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 943 | "label": "vyaw limit", | Configuration field | Sets label to "vyaw limit",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 944 | "description": "", | Configuration field | Sets description to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 945 | "type": "float", | Configuration field | Sets type to "float",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 946 | "effective_value": 1.0, | Configuration field | Sets effective_value to 1.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 947 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 948 | "default_value": 1.0, | Configuration field | Sets default_value to 1.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 949 | "source": "code", | Configuration field | Sets source to "code",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 950 | "units": "rad/s", | Configuration field | Sets units to "rad/s",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 951 | "editable": false, | Configuration field | Sets editable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 952 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 953 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 954 | "persistable": false, | Configuration field | Sets persistable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 955 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 956 | "env": null, | Configuration field | Sets env to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 957 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 958 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 959 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 960 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 961 | "read_only_reason": "Safety-relevant: changed only in code review, never from the browser" | Configuration field | Sets read_only_reason to "Safety-relevant: changed only in code review, never from the browser". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 962 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 963 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 964 | "key": "booster_t2.teleop_defaults.vyaw", | Configuration field | Sets key to "booster_t2.teleop_defaults.vyaw",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 965 | "domain": "booster_t2", | Configuration field | Sets domain to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 966 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 967 | "label": "vyaw step default", | Configuration field | Sets label to "vyaw step default",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 968 | "description": "Keyboard teleop step (applied live)", | Configuration field | Sets description to "Keyboard teleop step (applied live)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 969 | "type": "float", | Configuration field | Sets type to "float",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 970 | "effective_value": 0.15, | Configuration field | Sets effective_value to 0.15,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 971 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 972 | "default_value": 0.15, | Configuration field | Sets default_value to 0.15,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 973 | "source": "default", | Configuration field | Sets source to "default",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 974 | "units": "rad/s", | Configuration field | Sets units to "rad/s",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 975 | "editable": true, | Configuration field | Sets editable to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 976 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 977 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 978 | "persistable": true, | Configuration field | Sets persistable to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 979 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 980 | "env": null, | Configuration field | Sets env to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 981 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 982 | "minimum": 0.01, | Configuration field | Sets minimum to 0.01,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 983 | "maximum": 10.0, | Configuration field | Sets maximum to 10.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 984 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 985 | "read_only_reason": "" | Configuration field | Sets read_only_reason to "". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 986 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 987 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 988 | "key": "booster_t2.deadman_lease_ms", | Configuration field | Sets key to "booster_t2.deadman_lease_ms",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 989 | "domain": "booster_t2", | Configuration field | Sets domain to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 990 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 991 | "label": "Deadman lease", | Configuration field | Sets label to "Deadman lease",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 992 | "description": "", | Configuration field | Sets description to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 993 | "type": "int", | Configuration field | Sets type to "int",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 994 | "effective_value": 1000, | Configuration field | Sets effective_value to 1000,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 995 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 996 | "default_value": 1000, | Configuration field | Sets default_value to 1000,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 997 | "source": "code", | Configuration field | Sets source to "code",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 998 | "units": "ms", | Configuration field | Sets units to "ms",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 999 | "editable": false, | Configuration field | Sets editable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1000 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1001 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1002 | "persistable": false, | Configuration field | Sets persistable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1003 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1004 | "env": null, | Configuration field | Sets env to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1005 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1006 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1007 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1008 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1009 | "read_only_reason": "Safety-relevant: changed only in code review, never from the browser" | Configuration field | Sets read_only_reason to "Safety-relevant: changed only in code review, never from the browser". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1010 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1011 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1012 | "key": "booster_t2.teleop_watchdog_ms", | Configuration field | Sets key to "booster_t2.teleop_watchdog_ms",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1013 | "domain": "booster_t2", | Configuration field | Sets domain to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1014 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1015 | "label": "Teleop watchdog", | Configuration field | Sets label to "Teleop watchdog",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1016 | "description": "", | Configuration field | Sets description to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1017 | "type": "int", | Configuration field | Sets type to "int",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1018 | "effective_value": 500, | Configuration field | Sets effective_value to 500,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1019 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1020 | "default_value": 500, | Configuration field | Sets default_value to 500,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1021 | "source": "code", | Configuration field | Sets source to "code",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1022 | "units": "ms", | Configuration field | Sets units to "ms",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1023 | "editable": false, | Configuration field | Sets editable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1024 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1025 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1026 | "persistable": false, | Configuration field | Sets persistable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1027 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1028 | "env": null, | Configuration field | Sets env to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1029 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1030 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1031 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1032 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1033 | "read_only_reason": "Owned by the teleop node (display only)" | Configuration field | Sets read_only_reason to "Owned by the teleop node (display only)". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1034 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1035 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1036 | "key": "booster_t2.robot_summary_hz", | Configuration field | Sets key to "booster_t2.robot_summary_hz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1037 | "domain": "booster_t2", | Configuration field | Sets domain to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1038 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1039 | "label": "Robot summary rate", | Configuration field | Sets label to "Robot summary rate",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1040 | "description": "", | Configuration field | Sets description to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1041 | "type": "float", | Configuration field | Sets type to "float",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1042 | "effective_value": 10.0, | Configuration field | Sets effective_value to 10.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1043 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1044 | "default_value": 10.0, | Configuration field | Sets default_value to 10.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1045 | "source": "code", | Configuration field | Sets source to "code",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1046 | "units": "Hz", | Configuration field | Sets units to "Hz",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1047 | "editable": false, | Configuration field | Sets editable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1048 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1049 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1050 | "persistable": false, | Configuration field | Sets persistable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1051 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1052 | "env": null, | Configuration field | Sets env to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1053 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1054 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1055 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1056 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1057 | "read_only_reason": "Fixed in code" | Configuration field | Sets read_only_reason to "Fixed in code". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1058 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1059 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1060 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1061 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1062 | "domain": "unitree_r1", | Configuration field | Sets domain to "unitree_r1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1063 | "robot_id": "unitree_r1", | Configuration field | Sets robot_id to "unitree_r1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1064 | "label": "Unitree R1", | Configuration field | Sets label to "Unitree R1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1065 | "fields": [ | Configuration field | Sets fields to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1066 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1067 | "key": "unitree_r1.network_interface", | Configuration field | Sets key to "unitree_r1.network_interface",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1068 | "domain": "unitree_r1", | Configuration field | Sets domain to "unitree_r1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1069 | "robot_id": "unitree_r1", | Configuration field | Sets robot_id to "unitree_r1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1070 | "label": "Network interface", | Configuration field | Sets label to "Network interface",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1071 | "description": "The NIC connected to the R1 (empty = not configured)", | Configuration field | Sets description to "The NIC connected to the R1 (empty = not configured)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1072 | "type": "str", | Configuration field | Sets type to "str",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1073 | "effective_value": "", | Configuration field | Sets effective_value to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1074 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1075 | "default_value": "", | Configuration field | Sets default_value to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1076 | "source": "default", | Configuration field | Sets source to "default",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1077 | "units": null, | Configuration field | Sets units to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1078 | "editable": false, | Configuration field | Sets editable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1079 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1080 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1081 | "persistable": false, | Configuration field | Sets persistable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1082 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1083 | "env": "DASHBOARD_UNITREE_R1_INTERFACE", | Configuration field | Sets env to "DASHBOARD_UNITREE_R1_INTERFACE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1084 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1085 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1086 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1087 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1088 | "read_only_reason": "Set by its environment variable when the backend starts" | Configuration field | Sets read_only_reason to "Set by its environment variable when the backend starts". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1089 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1090 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1091 | "key": "unitree_r1.initialize_dds", | Configuration field | Sets key to "unitree_r1.initialize_dds",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1092 | "domain": "unitree_r1", | Configuration field | Sets domain to "unitree_r1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1093 | "robot_id": "unitree_r1", | Configuration field | Sets robot_id to "unitree_r1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1094 | "label": "Initialize DDS (requested)", | Configuration field | Sets label to "Initialize DDS (requested)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1095 | "description": "Whether this process may initialize DDS for that interface", | Configuration field | Sets description to "Whether this process may initialize DDS for that interface",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1096 | "type": "bool", | Configuration field | Sets type to "bool",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1097 | "effective_value": false, | Configuration field | Sets effective_value to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1098 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1099 | "default_value": false, | Configuration field | Sets default_value to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1100 | "source": "default", | Configuration field | Sets source to "default",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1101 | "units": null, | Configuration field | Sets units to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1102 | "editable": false, | Configuration field | Sets editable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1103 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1104 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1105 | "persistable": false, | Configuration field | Sets persistable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1106 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1107 | "env": "DASHBOARD_UNITREE_R1_INITIALIZE_DDS", | Configuration field | Sets env to "DASHBOARD_UNITREE_R1_INITIALIZE_DDS",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1108 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1109 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1110 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1111 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1112 | "read_only_reason": "Set by its environment variable when the backend starts" | Configuration field | Sets read_only_reason to "Set by its environment variable when the backend starts". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1113 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1114 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1115 | "key": "unitree_r1.workspace", | Configuration field | Sets key to "unitree_r1.workspace",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1116 | "domain": "unitree_r1", | Configuration field | Sets domain to "unitree_r1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1117 | "robot_id": "unitree_r1", | Configuration field | Sets robot_id to "unitree_r1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1118 | "label": "Unitree R1 project", | Configuration field | Sets label to "Unitree R1 project",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1119 | "description": "", | Configuration field | Sets description to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1120 | "type": "path", | Configuration field | Sets type to "path",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1121 | "effective_value": "/home/member1/robot_project/unitree_r1", | Configuration field | Sets effective_value to "/home/member1/robot_project/unitree_r1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1122 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1123 | "default_value": "", | Configuration field | Sets default_value to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1124 | "source": "default", | Configuration field | Sets source to "default",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1125 | "units": null, | Configuration field | Sets units to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1126 | "editable": false, | Configuration field | Sets editable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1127 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1128 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1129 | "persistable": false, | Configuration field | Sets persistable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1130 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1131 | "env": "UNITREE_R1_ROOT", | Configuration field | Sets env to "UNITREE_R1_ROOT",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1132 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1133 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1134 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1135 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1136 | "read_only_reason": "Set by its environment variable when the backend starts" | Configuration field | Sets read_only_reason to "Set by its environment variable when the backend starts". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1137 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1138 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1139 | "key": "unitree_r1.audit_enabled", | Configuration field | Sets key to "unitree_r1.audit_enabled",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1140 | "domain": "unitree_r1", | Configuration field | Sets domain to "unitree_r1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1141 | "robot_id": "unitree_r1", | Configuration field | Sets robot_id to "unitree_r1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1142 | "label": "R1 command audit", | Configuration field | Sets label to "R1 command audit",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1143 | "description": "", | Configuration field | Sets description to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1144 | "type": "bool", | Configuration field | Sets type to "bool",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1145 | "effective_value": true, | Configuration field | Sets effective_value to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1146 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1147 | "default_value": true, | Configuration field | Sets default_value to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1148 | "source": "code", | Configuration field | Sets source to "code",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1149 | "units": null, | Configuration field | Sets units to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1150 | "editable": false, | Configuration field | Sets editable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1151 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1152 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1153 | "persistable": false, | Configuration field | Sets persistable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1154 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1155 | "env": null, | Configuration field | Sets env to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1156 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1157 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1158 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1159 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1160 | "read_only_reason": "The R1 project's own audit (read-only in the dashboard)" | Configuration field | Sets read_only_reason to "The R1 project's own audit (read-only in the dashboard)". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1161 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1162 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1163 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1164 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1165 | "domain": "protected", | Configuration field | Sets domain to "protected",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1166 | "robot_id": null, | Configuration field | Sets robot_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1167 | "label": "Protected runtime status", | Configuration field | Sets label to "Protected runtime status",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1168 | "fields": [ | Configuration field | Sets fields to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1169 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1170 | "key": "protected.active_robot", | Configuration field | Sets key to "protected.active_robot",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1171 | "domain": "protected", | Configuration field | Sets domain to "protected",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1172 | "robot_id": null, | Configuration field | Sets robot_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1173 | "label": "Active robot", | Configuration field | Sets label to "Active robot",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1174 | "description": "Operator selection (Robot selector), not a setting", | Configuration field | Sets description to "Operator selection (Robot selector), not a setting",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1175 | "type": "str", | Configuration field | Sets type to "str",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1176 | "effective_value": "booster_t2", | Configuration field | Sets effective_value to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1177 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1178 | "default_value": null, | Configuration field | Sets default_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1179 | "source": "runtime", | Configuration field | Sets source to "runtime",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1180 | "units": null, | Configuration field | Sets units to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1181 | "editable": false, | Configuration field | Sets editable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1182 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1183 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1184 | "persistable": false, | Configuration field | Sets persistable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1185 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1186 | "env": null, | Configuration field | Sets env to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1187 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1188 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1189 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1190 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1191 | "read_only_reason": "A runtime / safety fact, never a setting" | Configuration field | Sets read_only_reason to "A runtime / safety fact, never a setting". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1192 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1193 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1194 | "key": "protected.physical_execution_policy", | Configuration field | Sets key to "protected.physical_execution_policy",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1195 | "domain": "protected", | Configuration field | Sets domain to "protected",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1196 | "robot_id": null, | Configuration field | Sets robot_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1197 | "label": "Physical execution policy", | Configuration field | Sets label to "Physical execution policy",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1198 | "description": "", | Configuration field | Sets description to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1199 | "type": "str", | Configuration field | Sets type to "str",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1200 | "effective_value": "denied (production policy until Stage 43)", | Configuration field | Sets effective_value to "denied (production policy until Stage 43)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1201 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1202 | "default_value": null, | Configuration field | Sets default_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1203 | "source": "runtime", | Configuration field | Sets source to "runtime",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1204 | "units": null, | Configuration field | Sets units to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1205 | "editable": false, | Configuration field | Sets editable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1206 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1207 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1208 | "persistable": false, | Configuration field | Sets persistable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1209 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1210 | "env": null, | Configuration field | Sets env to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1211 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1212 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1213 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1214 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1215 | "read_only_reason": "A runtime / safety fact, never a setting" | Configuration field | Sets read_only_reason to "A runtime / safety fact, never a setting". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1216 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1217 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1218 | "key": "protected.booster_t2.runtime_owner", | Configuration field | Sets key to "protected.booster_t2.runtime_owner",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1219 | "domain": "protected", | Configuration field | Sets domain to "protected",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1220 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1221 | "label": "Booster T2: runtime owned here", | Configuration field | Sets label to "Booster T2: runtime owned here",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1222 | "description": "", | Configuration field | Sets description to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1223 | "type": "bool", | Configuration field | Sets type to "bool",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1224 | "effective_value": true, | Configuration field | Sets effective_value to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1225 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1226 | "default_value": null, | Configuration field | Sets default_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1227 | "source": "runtime", | Configuration field | Sets source to "runtime",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1228 | "units": null, | Configuration field | Sets units to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1229 | "editable": false, | Configuration field | Sets editable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1230 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1231 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1232 | "persistable": false, | Configuration field | Sets persistable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1233 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1234 | "env": null, | Configuration field | Sets env to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1235 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1236 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1237 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1238 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1239 | "read_only_reason": "A runtime / safety fact, never a setting" | Configuration field | Sets read_only_reason to "A runtime / safety fact, never a setting". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1240 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1241 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1242 | "key": "protected.booster_t2.runtime_state", | Configuration field | Sets key to "protected.booster_t2.runtime_state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1243 | "domain": "protected", | Configuration field | Sets domain to "protected",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1244 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1245 | "label": "Booster T2: runtime state", | Configuration field | Sets label to "Booster T2: runtime state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1246 | "description": "", | Configuration field | Sets description to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1247 | "type": "str", | Configuration field | Sets type to "str",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1248 | "effective_value": "RUNNING", | Configuration field | Sets effective_value to "RUNNING",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1249 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1250 | "default_value": null, | Configuration field | Sets default_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1251 | "source": "runtime", | Configuration field | Sets source to "runtime",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1252 | "units": null, | Configuration field | Sets units to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1253 | "editable": false, | Configuration field | Sets editable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1254 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1255 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1256 | "persistable": false, | Configuration field | Sets persistable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1257 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1258 | "env": null, | Configuration field | Sets env to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1259 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1260 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1261 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1262 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1263 | "read_only_reason": "A runtime / safety fact, never a setting" | Configuration field | Sets read_only_reason to "A runtime / safety fact, never a setting". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1264 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1265 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1266 | "key": "protected.booster_t2.connection_state", | Configuration field | Sets key to "protected.booster_t2.connection_state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1267 | "domain": "protected", | Configuration field | Sets domain to "protected",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1268 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1269 | "label": "Booster T2: connection", | Configuration field | Sets label to "Booster T2: connection",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1270 | "description": "", | Configuration field | Sets description to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1271 | "type": "str", | Configuration field | Sets type to "str",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1272 | "effective_value": "CONNECTED", | Configuration field | Sets effective_value to "CONNECTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1273 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1274 | "default_value": null, | Configuration field | Sets default_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1275 | "source": "runtime", | Configuration field | Sets source to "runtime",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1276 | "units": null, | Configuration field | Sets units to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1277 | "editable": false, | Configuration field | Sets editable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1278 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1279 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1280 | "persistable": false, | Configuration field | Sets persistable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1281 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1282 | "env": null, | Configuration field | Sets env to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1283 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1284 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1285 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1286 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1287 | "read_only_reason": "A runtime / safety fact, never a setting" | Configuration field | Sets read_only_reason to "A runtime / safety fact, never a setting". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1288 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1289 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1290 | "key": "protected.booster_t2.physical_execution_allowed", | Configuration field | Sets key to "protected.booster_t2.physical_execution_allowed",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1291 | "domain": "protected", | Configuration field | Sets domain to "protected",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1292 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1293 | "label": "Booster T2: physical execution allowed", | Configuration field | Sets label to "Booster T2: physical execution allowed",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1294 | "description": "", | Configuration field | Sets description to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1295 | "type": "bool", | Configuration field | Sets type to "bool",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1296 | "effective_value": false, | Configuration field | Sets effective_value to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1297 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1298 | "default_value": null, | Configuration field | Sets default_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1299 | "source": "runtime", | Configuration field | Sets source to "runtime",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1300 | "units": null, | Configuration field | Sets units to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1301 | "editable": false, | Configuration field | Sets editable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1302 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1303 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1304 | "persistable": false, | Configuration field | Sets persistable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1305 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1306 | "env": null, | Configuration field | Sets env to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1307 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1308 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1309 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1310 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1311 | "read_only_reason": "A runtime / safety fact, never a setting" | Configuration field | Sets read_only_reason to "A runtime / safety fact, never a setting". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1312 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1313 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1314 | "key": "protected.booster_t2.hardware_acceptance", | Configuration field | Sets key to "protected.booster_t2.hardware_acceptance",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1315 | "domain": "protected", | Configuration field | Sets domain to "protected",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1316 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1317 | "label": "Booster T2: hardware acceptance", | Configuration field | Sets label to "Booster T2: hardware acceptance",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1318 | "description": "", | Configuration field | Sets description to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1319 | "type": "str", | Configuration field | Sets type to "str",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1320 | "effective_value": "NOT_ACCEPTED", | Configuration field | Sets effective_value to "NOT_ACCEPTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1321 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1322 | "default_value": null, | Configuration field | Sets default_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1323 | "source": "runtime", | Configuration field | Sets source to "runtime",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1324 | "units": null, | Configuration field | Sets units to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1325 | "editable": false, | Configuration field | Sets editable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1326 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1327 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1328 | "persistable": false, | Configuration field | Sets persistable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1329 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1330 | "env": null, | Configuration field | Sets env to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1331 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1332 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1333 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1334 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1335 | "read_only_reason": "A runtime / safety fact, never a setting" | Configuration field | Sets read_only_reason to "A runtime / safety fact, never a setting". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1336 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1337 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1338 | "key": "protected.booster_t2.prerequisite.supports_physical", | Configuration field | Sets key to "protected.booster_t2.prerequisite.supports_physical",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1339 | "domain": "protected", | Configuration field | Sets domain to "protected",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1340 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1341 | "label": "Booster T2: Robot has a hardware adapter", | Configuration field | Sets label to "Booster T2: Robot has a hardware adapter",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1342 | "description": "", | Configuration field | Sets description to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1343 | "type": "bool", | Configuration field | Sets type to "bool",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1344 | "effective_value": true, | Configuration field | Sets effective_value to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1345 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1346 | "default_value": null, | Configuration field | Sets default_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1347 | "source": "runtime", | Configuration field | Sets source to "runtime",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1348 | "units": null, | Configuration field | Sets units to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1349 | "editable": false, | Configuration field | Sets editable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1350 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1351 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1352 | "persistable": false, | Configuration field | Sets persistable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1353 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1354 | "env": null, | Configuration field | Sets env to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1355 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1356 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1357 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1358 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1359 | "read_only_reason": "A runtime / safety fact, never a setting" | Configuration field | Sets read_only_reason to "A runtime / safety fact, never a setting". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1360 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1361 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1362 | "key": "protected.booster_t2.prerequisite.backend_configured", | Configuration field | Sets key to "protected.booster_t2.prerequisite.backend_configured",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1363 | "domain": "protected", | Configuration field | Sets domain to "protected",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1364 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1365 | "label": "Booster T2: Hardware backend configured", | Configuration field | Sets label to "Booster T2: Hardware backend configured",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1366 | "description": "no Booster RPC service is configured for this process; physical execution is disabled by policy", | Configuration field | Sets description to "no Booster RPC service is configured for this process; physical execution is disabled by policy",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1367 | "type": "bool", | Configuration field | Sets type to "bool",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1368 | "effective_value": false, | Configuration field | Sets effective_value to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1369 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1370 | "default_value": null, | Configuration field | Sets default_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1371 | "source": "runtime", | Configuration field | Sets source to "runtime",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1372 | "units": null, | Configuration field | Sets units to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1373 | "editable": false, | Configuration field | Sets editable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1374 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1375 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1376 | "persistable": false, | Configuration field | Sets persistable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1377 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1378 | "env": null, | Configuration field | Sets env to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1379 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1380 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1381 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1382 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1383 | "read_only_reason": "A runtime / safety fact, never a setting" | Configuration field | Sets read_only_reason to "A runtime / safety fact, never a setting". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1384 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1385 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1386 | "key": "protected.booster_t2.prerequisite.policy_enabled", | Configuration field | Sets key to "protected.booster_t2.prerequisite.policy_enabled",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1387 | "domain": "protected", | Configuration field | Sets domain to "protected",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1388 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1389 | "label": "Booster T2: Physical execution policy enabled", | Configuration field | Sets label to "Booster T2: Physical execution policy enabled",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1390 | "description": "", | Configuration field | Sets description to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1391 | "type": "bool", | Configuration field | Sets type to "bool",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1392 | "effective_value": false, | Configuration field | Sets effective_value to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1393 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1394 | "default_value": null, | Configuration field | Sets default_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1395 | "source": "runtime", | Configuration field | Sets source to "runtime",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1396 | "units": null, | Configuration field | Sets units to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1397 | "editable": false, | Configuration field | Sets editable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1398 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1399 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1400 | "persistable": false, | Configuration field | Sets persistable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1401 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1402 | "env": null, | Configuration field | Sets env to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1403 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1404 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1405 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1406 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1407 | "read_only_reason": "A runtime / safety fact, never a setting" | Configuration field | Sets read_only_reason to "A runtime / safety fact, never a setting". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1408 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1409 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1410 | "key": "protected.booster_t2.prerequisite.target_active", | Configuration field | Sets key to "protected.booster_t2.prerequisite.target_active",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1411 | "domain": "protected", | Configuration field | Sets domain to "protected",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1412 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1413 | "label": "Booster T2: Robot is the active robot", | Configuration field | Sets label to "Booster T2: Robot is the active robot",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1414 | "description": "", | Configuration field | Sets description to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1415 | "type": "bool", | Configuration field | Sets type to "bool",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1416 | "effective_value": true, | Configuration field | Sets effective_value to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1417 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1418 | "default_value": null, | Configuration field | Sets default_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1419 | "source": "runtime", | Configuration field | Sets source to "runtime",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1420 | "units": null, | Configuration field | Sets units to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1421 | "editable": false, | Configuration field | Sets editable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1422 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1423 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1424 | "persistable": false, | Configuration field | Sets persistable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1425 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1426 | "env": null, | Configuration field | Sets env to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1427 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1428 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1429 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1430 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1431 | "read_only_reason": "A runtime / safety fact, never a setting" | Configuration field | Sets read_only_reason to "A runtime / safety fact, never a setting". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1432 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1433 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1434 | "key": "protected.booster_t2.prerequisite.not_switching", | Configuration field | Sets key to "protected.booster_t2.prerequisite.not_switching",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1435 | "domain": "protected", | Configuration field | Sets domain to "protected",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1436 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1437 | "label": "Booster T2: No robot switch in progress", | Configuration field | Sets label to "Booster T2: No robot switch in progress",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1438 | "description": "", | Configuration field | Sets description to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1439 | "type": "bool", | Configuration field | Sets type to "bool",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1440 | "effective_value": true, | Configuration field | Sets effective_value to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1441 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1442 | "default_value": null, | Configuration field | Sets default_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1443 | "source": "runtime", | Configuration field | Sets source to "runtime",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1444 | "units": null, | Configuration field | Sets units to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1445 | "editable": false, | Configuration field | Sets editable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1446 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1447 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1448 | "persistable": false, | Configuration field | Sets persistable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1449 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1450 | "env": null, | Configuration field | Sets env to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1451 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1452 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1453 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1454 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1455 | "read_only_reason": "A runtime / safety fact, never a setting" | Configuration field | Sets read_only_reason to "A runtime / safety fact, never a setting". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1456 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1457 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1458 | "key": "protected.booster_t2.prerequisite.runtime_ready", | Configuration field | Sets key to "protected.booster_t2.prerequisite.runtime_ready",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1459 | "domain": "protected", | Configuration field | Sets domain to "protected",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1460 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1461 | "label": "Booster T2: Runtime running", | Configuration field | Sets label to "Booster T2: Runtime running",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1462 | "description": "", | Configuration field | Sets description to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1463 | "type": "bool", | Configuration field | Sets type to "bool",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1464 | "effective_value": true, | Configuration field | Sets effective_value to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1465 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1466 | "default_value": null, | Configuration field | Sets default_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1467 | "source": "runtime", | Configuration field | Sets source to "runtime",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1468 | "units": null, | Configuration field | Sets units to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1469 | "editable": false, | Configuration field | Sets editable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1470 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1471 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1472 | "persistable": false, | Configuration field | Sets persistable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1473 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1474 | "env": null, | Configuration field | Sets env to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1475 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1476 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1477 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1478 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1479 | "read_only_reason": "A runtime / safety fact, never a setting" | Configuration field | Sets read_only_reason to "A runtime / safety fact, never a setting". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1480 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1481 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1482 | "key": "protected.booster_t2.prerequisite.link_connected", | Configuration field | Sets key to "protected.booster_t2.prerequisite.link_connected",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1483 | "domain": "protected", | Configuration field | Sets domain to "protected",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1484 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1485 | "label": "Booster T2: Command path connected", | Configuration field | Sets label to "Booster T2: Command path connected",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1486 | "description": "", | Configuration field | Sets description to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1487 | "type": "bool", | Configuration field | Sets type to "bool",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1488 | "effective_value": true, | Configuration field | Sets effective_value to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1489 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1490 | "default_value": null, | Configuration field | Sets default_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1491 | "source": "runtime", | Configuration field | Sets source to "runtime",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1492 | "units": null, | Configuration field | Sets units to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1493 | "editable": false, | Configuration field | Sets editable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1494 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1495 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1496 | "persistable": false, | Configuration field | Sets persistable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1497 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1498 | "env": null, | Configuration field | Sets env to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1499 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1500 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1501 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1502 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1503 | "read_only_reason": "A runtime / safety fact, never a setting" | Configuration field | Sets read_only_reason to "A runtime / safety fact, never a setting". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1504 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1505 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1506 | "key": "protected.booster_t2.prerequisite.telemetry_fresh", | Configuration field | Sets key to "protected.booster_t2.prerequisite.telemetry_fresh",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1507 | "domain": "protected", | Configuration field | Sets domain to "protected",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1508 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1509 | "label": "Booster T2: Telemetry fresh", | Configuration field | Sets label to "Booster T2: Telemetry fresh",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1510 | "description": "", | Configuration field | Sets description to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1511 | "type": "bool", | Configuration field | Sets type to "bool",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1512 | "effective_value": true, | Configuration field | Sets effective_value to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1513 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1514 | "default_value": null, | Configuration field | Sets default_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1515 | "source": "runtime", | Configuration field | Sets source to "runtime",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1516 | "units": null, | Configuration field | Sets units to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1517 | "editable": false, | Configuration field | Sets editable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1518 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1519 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1520 | "persistable": false, | Configuration field | Sets persistable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1521 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1522 | "env": null, | Configuration field | Sets env to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1523 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1524 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1525 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1526 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1527 | "read_only_reason": "A runtime / safety fact, never a setting" | Configuration field | Sets read_only_reason to "A runtime / safety fact, never a setting". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1528 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1529 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1530 | "key": "protected.booster_t2.prerequisite.capability_available", | Configuration field | Sets key to "protected.booster_t2.prerequisite.capability_available",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1531 | "domain": "protected", | Configuration field | Sets domain to "protected",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1532 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1533 | "label": "Booster T2: Motions capability available", | Configuration field | Sets label to "Booster T2: Motions capability available",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1534 | "description": "", | Configuration field | Sets description to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1535 | "type": "bool", | Configuration field | Sets type to "bool",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1536 | "effective_value": true, | Configuration field | Sets effective_value to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1537 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1538 | "default_value": null, | Configuration field | Sets default_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1539 | "source": "runtime", | Configuration field | Sets source to "runtime",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1540 | "units": null, | Configuration field | Sets units to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1541 | "editable": false, | Configuration field | Sets editable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1542 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1543 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1544 | "persistable": false, | Configuration field | Sets persistable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1545 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1546 | "env": null, | Configuration field | Sets env to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1547 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1548 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1549 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1550 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1551 | "read_only_reason": "A runtime / safety fact, never a setting" | Configuration field | Sets read_only_reason to "A runtime / safety fact, never a setting". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1552 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1553 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1554 | "key": "protected.booster_t2.prerequisite.robot_prerequisites_met", | Configuration field | Sets key to "protected.booster_t2.prerequisite.robot_prerequisites_met",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1555 | "domain": "protected", | Configuration field | Sets domain to "protected",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1556 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1557 | "label": "Booster T2: Robot-specific prerequisites met", | Configuration field | Sets label to "Booster T2: Robot-specific prerequisites met",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1558 | "description": "", | Configuration field | Sets description to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1559 | "type": "bool", | Configuration field | Sets type to "bool",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1560 | "effective_value": false, | Configuration field | Sets effective_value to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1561 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1562 | "default_value": null, | Configuration field | Sets default_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1563 | "source": "runtime", | Configuration field | Sets source to "runtime",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1564 | "units": null, | Configuration field | Sets units to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1565 | "editable": false, | Configuration field | Sets editable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1566 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1567 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1568 | "persistable": false, | Configuration field | Sets persistable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1569 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1570 | "env": null, | Configuration field | Sets env to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1571 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1572 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1573 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1574 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1575 | "read_only_reason": "A runtime / safety fact, never a setting" | Configuration field | Sets read_only_reason to "A runtime / safety fact, never a setting". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1576 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1577 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1578 | "key": "protected.booster_t2.prerequisite.hardware_accepted", | Configuration field | Sets key to "protected.booster_t2.prerequisite.hardware_accepted",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1579 | "domain": "protected", | Configuration field | Sets domain to "protected",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1580 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1581 | "label": "Booster T2: Hardware acceptance complete", | Configuration field | Sets label to "Booster T2: Hardware acceptance complete",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1582 | "description": "hardware acceptance NOT_ACCEPTED", | Configuration field | Sets description to "hardware acceptance NOT_ACCEPTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1583 | "type": "bool", | Configuration field | Sets type to "bool",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1584 | "effective_value": false, | Configuration field | Sets effective_value to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1585 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1586 | "default_value": null, | Configuration field | Sets default_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1587 | "source": "runtime", | Configuration field | Sets source to "runtime",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1588 | "units": null, | Configuration field | Sets units to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1589 | "editable": false, | Configuration field | Sets editable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1590 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1591 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1592 | "persistable": false, | Configuration field | Sets persistable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1593 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1594 | "env": null, | Configuration field | Sets env to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1595 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1596 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1597 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1598 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1599 | "read_only_reason": "A runtime / safety fact, never a setting" | Configuration field | Sets read_only_reason to "A runtime / safety fact, never a setting". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1600 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1601 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1602 | "key": "protected.booster_t2.prerequisite.action_interface", | Configuration field | Sets key to "protected.booster_t2.prerequisite.action_interface",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1603 | "domain": "protected", | Configuration field | Sets domain to "protected",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1604 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1605 | "label": "Booster T2: Booster action interface loaded", | Configuration field | Sets label to "Booster T2: Booster action interface loaded",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1606 | "description": "", | Configuration field | Sets description to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1607 | "type": "bool", | Configuration field | Sets type to "bool",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1608 | "effective_value": true, | Configuration field | Sets effective_value to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1609 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1610 | "default_value": null, | Configuration field | Sets default_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1611 | "source": "runtime", | Configuration field | Sets source to "runtime",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1612 | "units": null, | Configuration field | Sets units to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1613 | "editable": false, | Configuration field | Sets editable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1614 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1615 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1616 | "persistable": false, | Configuration field | Sets persistable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1617 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1618 | "env": null, | Configuration field | Sets env to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1619 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1620 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1621 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1622 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1623 | "read_only_reason": "A runtime / safety fact, never a setting" | Configuration field | Sets read_only_reason to "A runtime / safety fact, never a setting". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1624 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1625 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1626 | "key": "protected.booster_t2.prerequisite.port_physical_gate", | Configuration field | Sets key to "protected.booster_t2.prerequisite.port_physical_gate",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1627 | "domain": "protected", | Configuration field | Sets domain to "protected",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1628 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1629 | "label": "Booster T2: Booster action port physical switch", | Configuration field | Sets label to "Booster T2: Booster action port physical switch",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1630 | "description": "The port is built with physical execution off", | Configuration field | Sets description to "The port is built with physical execution off",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1631 | "type": "bool", | Configuration field | Sets type to "bool",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1632 | "effective_value": false, | Configuration field | Sets effective_value to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1633 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1634 | "default_value": null, | Configuration field | Sets default_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1635 | "source": "runtime", | Configuration field | Sets source to "runtime",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1636 | "units": null, | Configuration field | Sets units to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1637 | "editable": false, | Configuration field | Sets editable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1638 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1639 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1640 | "persistable": false, | Configuration field | Sets persistable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1641 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1642 | "env": null, | Configuration field | Sets env to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1643 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1644 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1645 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1646 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1647 | "read_only_reason": "A runtime / safety fact, never a setting" | Configuration field | Sets read_only_reason to "A runtime / safety fact, never a setting". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1648 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1649 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1650 | "key": "protected.unitree_r1.runtime_owner", | Configuration field | Sets key to "protected.unitree_r1.runtime_owner",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1651 | "domain": "protected", | Configuration field | Sets domain to "protected",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1652 | "robot_id": "unitree_r1", | Configuration field | Sets robot_id to "unitree_r1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1653 | "label": "Unitree R1: runtime owned here", | Configuration field | Sets label to "Unitree R1: runtime owned here",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1654 | "description": "", | Configuration field | Sets description to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1655 | "type": "bool", | Configuration field | Sets type to "bool",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1656 | "effective_value": false, | Configuration field | Sets effective_value to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1657 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1658 | "default_value": null, | Configuration field | Sets default_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1659 | "source": "runtime", | Configuration field | Sets source to "runtime",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1660 | "units": null, | Configuration field | Sets units to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1661 | "editable": false, | Configuration field | Sets editable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1662 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1663 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1664 | "persistable": false, | Configuration field | Sets persistable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1665 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1666 | "env": null, | Configuration field | Sets env to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1667 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1668 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1669 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1670 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1671 | "read_only_reason": "A runtime / safety fact, never a setting" | Configuration field | Sets read_only_reason to "A runtime / safety fact, never a setting". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1672 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1673 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1674 | "key": "protected.unitree_r1.runtime_state", | Configuration field | Sets key to "protected.unitree_r1.runtime_state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1675 | "domain": "protected", | Configuration field | Sets domain to "protected",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1676 | "robot_id": "unitree_r1", | Configuration field | Sets robot_id to "unitree_r1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1677 | "label": "Unitree R1: runtime state", | Configuration field | Sets label to "Unitree R1: runtime state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1678 | "description": "", | Configuration field | Sets description to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1679 | "type": "str", | Configuration field | Sets type to "str",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1680 | "effective_value": "UNAVAILABLE", | Configuration field | Sets effective_value to "UNAVAILABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1681 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1682 | "default_value": null, | Configuration field | Sets default_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1683 | "source": "runtime", | Configuration field | Sets source to "runtime",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1684 | "units": null, | Configuration field | Sets units to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1685 | "editable": false, | Configuration field | Sets editable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1686 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1687 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1688 | "persistable": false, | Configuration field | Sets persistable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1689 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1690 | "env": null, | Configuration field | Sets env to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1691 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1692 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1693 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1694 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1695 | "read_only_reason": "A runtime / safety fact, never a setting" | Configuration field | Sets read_only_reason to "A runtime / safety fact, never a setting". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1696 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1697 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1698 | "key": "protected.unitree_r1.connection_state", | Configuration field | Sets key to "protected.unitree_r1.connection_state",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1699 | "domain": "protected", | Configuration field | Sets domain to "protected",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1700 | "robot_id": "unitree_r1", | Configuration field | Sets robot_id to "unitree_r1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1701 | "label": "Unitree R1: connection", | Configuration field | Sets label to "Unitree R1: connection",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1702 | "description": "", | Configuration field | Sets description to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1703 | "type": "str", | Configuration field | Sets type to "str",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1704 | "effective_value": "OFFLINE", | Configuration field | Sets effective_value to "OFFLINE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1705 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1706 | "default_value": null, | Configuration field | Sets default_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1707 | "source": "runtime", | Configuration field | Sets source to "runtime",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1708 | "units": null, | Configuration field | Sets units to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1709 | "editable": false, | Configuration field | Sets editable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1710 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1711 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1712 | "persistable": false, | Configuration field | Sets persistable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1713 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1714 | "env": null, | Configuration field | Sets env to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1715 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1716 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1717 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1718 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1719 | "read_only_reason": "A runtime / safety fact, never a setting" | Configuration field | Sets read_only_reason to "A runtime / safety fact, never a setting". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1720 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1721 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1722 | "key": "protected.unitree_r1.physical_execution_allowed", | Configuration field | Sets key to "protected.unitree_r1.physical_execution_allowed",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1723 | "domain": "protected", | Configuration field | Sets domain to "protected",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1724 | "robot_id": "unitree_r1", | Configuration field | Sets robot_id to "unitree_r1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1725 | "label": "Unitree R1: physical execution allowed", | Configuration field | Sets label to "Unitree R1: physical execution allowed",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1726 | "description": "", | Configuration field | Sets description to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1727 | "type": "bool", | Configuration field | Sets type to "bool",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1728 | "effective_value": false, | Configuration field | Sets effective_value to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1729 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1730 | "default_value": null, | Configuration field | Sets default_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1731 | "source": "runtime", | Configuration field | Sets source to "runtime",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1732 | "units": null, | Configuration field | Sets units to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1733 | "editable": false, | Configuration field | Sets editable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1734 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1735 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1736 | "persistable": false, | Configuration field | Sets persistable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1737 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1738 | "env": null, | Configuration field | Sets env to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1739 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1740 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1741 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1742 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1743 | "read_only_reason": "A runtime / safety fact, never a setting" | Configuration field | Sets read_only_reason to "A runtime / safety fact, never a setting". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1744 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1745 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1746 | "key": "protected.unitree_r1.hardware_acceptance", | Configuration field | Sets key to "protected.unitree_r1.hardware_acceptance",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1747 | "domain": "protected", | Configuration field | Sets domain to "protected",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1748 | "robot_id": "unitree_r1", | Configuration field | Sets robot_id to "unitree_r1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1749 | "label": "Unitree R1: hardware acceptance", | Configuration field | Sets label to "Unitree R1: hardware acceptance",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1750 | "description": "", | Configuration field | Sets description to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1751 | "type": "str", | Configuration field | Sets type to "str",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1752 | "effective_value": "NOT_ACCEPTED", | Configuration field | Sets effective_value to "NOT_ACCEPTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1753 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1754 | "default_value": null, | Configuration field | Sets default_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1755 | "source": "runtime", | Configuration field | Sets source to "runtime",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1756 | "units": null, | Configuration field | Sets units to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1757 | "editable": false, | Configuration field | Sets editable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1758 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1759 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1760 | "persistable": false, | Configuration field | Sets persistable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1761 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1762 | "env": null, | Configuration field | Sets env to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1763 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1764 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1765 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1766 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1767 | "read_only_reason": "A runtime / safety fact, never a setting" | Configuration field | Sets read_only_reason to "A runtime / safety fact, never a setting". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1768 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1769 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1770 | "key": "protected.unitree_r1.prerequisite.supports_physical", | Configuration field | Sets key to "protected.unitree_r1.prerequisite.supports_physical",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1771 | "domain": "protected", | Configuration field | Sets domain to "protected",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1772 | "robot_id": "unitree_r1", | Configuration field | Sets robot_id to "unitree_r1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1773 | "label": "Unitree R1: Robot has a hardware adapter", | Configuration field | Sets label to "Unitree R1: Robot has a hardware adapter",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1774 | "description": "", | Configuration field | Sets description to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1775 | "type": "bool", | Configuration field | Sets type to "bool",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1776 | "effective_value": true, | Configuration field | Sets effective_value to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1777 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1778 | "default_value": null, | Configuration field | Sets default_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1779 | "source": "runtime", | Configuration field | Sets source to "runtime",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1780 | "units": null, | Configuration field | Sets units to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1781 | "editable": false, | Configuration field | Sets editable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1782 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1783 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1784 | "persistable": false, | Configuration field | Sets persistable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1785 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1786 | "env": null, | Configuration field | Sets env to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1787 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1788 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1789 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1790 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1791 | "read_only_reason": "A runtime / safety fact, never a setting" | Configuration field | Sets read_only_reason to "A runtime / safety fact, never a setting". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1792 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1793 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1794 | "key": "protected.unitree_r1.prerequisite.backend_configured", | Configuration field | Sets key to "protected.unitree_r1.prerequisite.backend_configured",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1795 | "domain": "protected", | Configuration field | Sets domain to "protected",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1796 | "robot_id": "unitree_r1", | Configuration field | Sets robot_id to "unitree_r1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1797 | "label": "Unitree R1: Hardware backend configured", | Configuration field | Sets label to "Unitree R1: Hardware backend configured",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1798 | "description": "no network interface configured (DASHBOARD_UNITREE_R1_INTERFACE)", | Configuration field | Sets description to "no network interface configured (DASHBOARD_UNITREE_R1_INTERFACE)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1799 | "type": "bool", | Configuration field | Sets type to "bool",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1800 | "effective_value": false, | Configuration field | Sets effective_value to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1801 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1802 | "default_value": null, | Configuration field | Sets default_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1803 | "source": "runtime", | Configuration field | Sets source to "runtime",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1804 | "units": null, | Configuration field | Sets units to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1805 | "editable": false, | Configuration field | Sets editable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1806 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1807 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1808 | "persistable": false, | Configuration field | Sets persistable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1809 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1810 | "env": null, | Configuration field | Sets env to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1811 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1812 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1813 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1814 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1815 | "read_only_reason": "A runtime / safety fact, never a setting" | Configuration field | Sets read_only_reason to "A runtime / safety fact, never a setting". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1816 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1817 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1818 | "key": "protected.unitree_r1.prerequisite.policy_enabled", | Configuration field | Sets key to "protected.unitree_r1.prerequisite.policy_enabled",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1819 | "domain": "protected", | Configuration field | Sets domain to "protected",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1820 | "robot_id": "unitree_r1", | Configuration field | Sets robot_id to "unitree_r1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1821 | "label": "Unitree R1: Physical execution policy enabled", | Configuration field | Sets label to "Unitree R1: Physical execution policy enabled",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1822 | "description": "", | Configuration field | Sets description to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1823 | "type": "bool", | Configuration field | Sets type to "bool",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1824 | "effective_value": false, | Configuration field | Sets effective_value to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1825 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1826 | "default_value": null, | Configuration field | Sets default_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1827 | "source": "runtime", | Configuration field | Sets source to "runtime",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1828 | "units": null, | Configuration field | Sets units to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1829 | "editable": false, | Configuration field | Sets editable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1830 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1831 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1832 | "persistable": false, | Configuration field | Sets persistable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1833 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1834 | "env": null, | Configuration field | Sets env to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1835 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1836 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1837 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1838 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1839 | "read_only_reason": "A runtime / safety fact, never a setting" | Configuration field | Sets read_only_reason to "A runtime / safety fact, never a setting". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1840 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1841 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1842 | "key": "protected.unitree_r1.prerequisite.target_active", | Configuration field | Sets key to "protected.unitree_r1.prerequisite.target_active",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1843 | "domain": "protected", | Configuration field | Sets domain to "protected",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1844 | "robot_id": "unitree_r1", | Configuration field | Sets robot_id to "unitree_r1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1845 | "label": "Unitree R1: Robot is the active robot", | Configuration field | Sets label to "Unitree R1: Robot is the active robot",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1846 | "description": "", | Configuration field | Sets description to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1847 | "type": "bool", | Configuration field | Sets type to "bool",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1848 | "effective_value": false, | Configuration field | Sets effective_value to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1849 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1850 | "default_value": null, | Configuration field | Sets default_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1851 | "source": "runtime", | Configuration field | Sets source to "runtime",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1852 | "units": null, | Configuration field | Sets units to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1853 | "editable": false, | Configuration field | Sets editable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1854 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1855 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1856 | "persistable": false, | Configuration field | Sets persistable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1857 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1858 | "env": null, | Configuration field | Sets env to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1859 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1860 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1861 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1862 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1863 | "read_only_reason": "A runtime / safety fact, never a setting" | Configuration field | Sets read_only_reason to "A runtime / safety fact, never a setting". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1864 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1865 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1866 | "key": "protected.unitree_r1.prerequisite.not_switching", | Configuration field | Sets key to "protected.unitree_r1.prerequisite.not_switching",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1867 | "domain": "protected", | Configuration field | Sets domain to "protected",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1868 | "robot_id": "unitree_r1", | Configuration field | Sets robot_id to "unitree_r1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1869 | "label": "Unitree R1: No robot switch in progress", | Configuration field | Sets label to "Unitree R1: No robot switch in progress",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1870 | "description": "physical motion refused: the unitree_r1 runtime is UNLOADED", | Configuration field | Sets description to "physical motion refused: the unitree_r1 runtime is UNLOADED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1871 | "type": "bool", | Configuration field | Sets type to "bool",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1872 | "effective_value": true, | Configuration field | Sets effective_value to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1873 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1874 | "default_value": null, | Configuration field | Sets default_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1875 | "source": "runtime", | Configuration field | Sets source to "runtime",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1876 | "units": null, | Configuration field | Sets units to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1877 | "editable": false, | Configuration field | Sets editable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1878 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1879 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1880 | "persistable": false, | Configuration field | Sets persistable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1881 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1882 | "env": null, | Configuration field | Sets env to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1883 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1884 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1885 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1886 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1887 | "read_only_reason": "A runtime / safety fact, never a setting" | Configuration field | Sets read_only_reason to "A runtime / safety fact, never a setting". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1888 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1889 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1890 | "key": "protected.unitree_r1.prerequisite.runtime_ready", | Configuration field | Sets key to "protected.unitree_r1.prerequisite.runtime_ready",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1891 | "domain": "protected", | Configuration field | Sets domain to "protected",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1892 | "robot_id": "unitree_r1", | Configuration field | Sets robot_id to "unitree_r1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1893 | "label": "Unitree R1: Runtime running", | Configuration field | Sets label to "Unitree R1: Runtime running",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1894 | "description": "physical motion refused: the unitree_r1 runtime is UNLOADED", | Configuration field | Sets description to "physical motion refused: the unitree_r1 runtime is UNLOADED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1895 | "type": "bool", | Configuration field | Sets type to "bool",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1896 | "effective_value": false, | Configuration field | Sets effective_value to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1897 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1898 | "default_value": null, | Configuration field | Sets default_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1899 | "source": "runtime", | Configuration field | Sets source to "runtime",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1900 | "units": null, | Configuration field | Sets units to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1901 | "editable": false, | Configuration field | Sets editable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1902 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1903 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1904 | "persistable": false, | Configuration field | Sets persistable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1905 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1906 | "env": null, | Configuration field | Sets env to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1907 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1908 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1909 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1910 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1911 | "read_only_reason": "A runtime / safety fact, never a setting" | Configuration field | Sets read_only_reason to "A runtime / safety fact, never a setting". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1912 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1913 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1914 | "key": "protected.unitree_r1.prerequisite.link_connected", | Configuration field | Sets key to "protected.unitree_r1.prerequisite.link_connected",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1915 | "domain": "protected", | Configuration field | Sets domain to "protected",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1916 | "robot_id": "unitree_r1", | Configuration field | Sets robot_id to "unitree_r1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1917 | "label": "Unitree R1: Command path connected", | Configuration field | Sets label to "Unitree R1: Command path connected",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1918 | "description": "not evaluated: an earlier check refused", | Configuration field | Sets description to "not evaluated: an earlier check refused",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1919 | "type": "bool", | Configuration field | Sets type to "bool",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1920 | "effective_value": null, | Configuration field | Sets effective_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1921 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1922 | "default_value": null, | Configuration field | Sets default_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1923 | "source": "runtime", | Configuration field | Sets source to "runtime",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1924 | "units": null, | Configuration field | Sets units to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1925 | "editable": false, | Configuration field | Sets editable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1926 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1927 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1928 | "persistable": false, | Configuration field | Sets persistable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1929 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1930 | "env": null, | Configuration field | Sets env to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1931 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1932 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1933 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1934 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1935 | "read_only_reason": "A runtime / safety fact, never a setting" | Configuration field | Sets read_only_reason to "A runtime / safety fact, never a setting". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1936 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1937 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1938 | "key": "protected.unitree_r1.prerequisite.telemetry_fresh", | Configuration field | Sets key to "protected.unitree_r1.prerequisite.telemetry_fresh",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1939 | "domain": "protected", | Configuration field | Sets domain to "protected",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1940 | "robot_id": "unitree_r1", | Configuration field | Sets robot_id to "unitree_r1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1941 | "label": "Unitree R1: Telemetry fresh", | Configuration field | Sets label to "Unitree R1: Telemetry fresh",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1942 | "description": "not evaluated: an earlier check refused", | Configuration field | Sets description to "not evaluated: an earlier check refused",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1943 | "type": "bool", | Configuration field | Sets type to "bool",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1944 | "effective_value": null, | Configuration field | Sets effective_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1945 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1946 | "default_value": null, | Configuration field | Sets default_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1947 | "source": "runtime", | Configuration field | Sets source to "runtime",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1948 | "units": null, | Configuration field | Sets units to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1949 | "editable": false, | Configuration field | Sets editable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1950 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1951 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1952 | "persistable": false, | Configuration field | Sets persistable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1953 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1954 | "env": null, | Configuration field | Sets env to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1955 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1956 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1957 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1958 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1959 | "read_only_reason": "A runtime / safety fact, never a setting" | Configuration field | Sets read_only_reason to "A runtime / safety fact, never a setting". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1960 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1961 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1962 | "key": "protected.unitree_r1.prerequisite.capability_available", | Configuration field | Sets key to "protected.unitree_r1.prerequisite.capability_available",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1963 | "domain": "protected", | Configuration field | Sets domain to "protected",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1964 | "robot_id": "unitree_r1", | Configuration field | Sets robot_id to "unitree_r1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1965 | "label": "Unitree R1: Motions capability available", | Configuration field | Sets label to "Unitree R1: Motions capability available",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1966 | "description": "", | Configuration field | Sets description to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1967 | "type": "bool", | Configuration field | Sets type to "bool",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1968 | "effective_value": true, | Configuration field | Sets effective_value to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1969 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1970 | "default_value": null, | Configuration field | Sets default_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1971 | "source": "runtime", | Configuration field | Sets source to "runtime",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1972 | "units": null, | Configuration field | Sets units to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1973 | "editable": false, | Configuration field | Sets editable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1974 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1975 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1976 | "persistable": false, | Configuration field | Sets persistable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1977 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1978 | "env": null, | Configuration field | Sets env to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1979 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1980 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1981 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1982 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1983 | "read_only_reason": "A runtime / safety fact, never a setting" | Configuration field | Sets read_only_reason to "A runtime / safety fact, never a setting". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1984 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1985 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 1986 | "key": "protected.unitree_r1.prerequisite.robot_prerequisites_met", | Configuration field | Sets key to "protected.unitree_r1.prerequisite.robot_prerequisites_met",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1987 | "domain": "protected", | Configuration field | Sets domain to "protected",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1988 | "robot_id": "unitree_r1", | Configuration field | Sets robot_id to "unitree_r1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1989 | "label": "Unitree R1: Robot-specific prerequisites met", | Configuration field | Sets label to "Unitree R1: Robot-specific prerequisites met",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1990 | "description": "", | Configuration field | Sets description to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1991 | "type": "bool", | Configuration field | Sets type to "bool",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1992 | "effective_value": false, | Configuration field | Sets effective_value to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1993 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1994 | "default_value": null, | Configuration field | Sets default_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1995 | "source": "runtime", | Configuration field | Sets source to "runtime",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1996 | "units": null, | Configuration field | Sets units to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1997 | "editable": false, | Configuration field | Sets editable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1998 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 1999 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2000 | "persistable": false, | Configuration field | Sets persistable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2001 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2002 | "env": null, | Configuration field | Sets env to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2003 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2004 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2005 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2006 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2007 | "read_only_reason": "A runtime / safety fact, never a setting" | Configuration field | Sets read_only_reason to "A runtime / safety fact, never a setting". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2008 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 2009 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 2010 | "key": "protected.unitree_r1.prerequisite.hardware_accepted", | Configuration field | Sets key to "protected.unitree_r1.prerequisite.hardware_accepted",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2011 | "domain": "protected", | Configuration field | Sets domain to "protected",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2012 | "robot_id": "unitree_r1", | Configuration field | Sets robot_id to "unitree_r1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2013 | "label": "Unitree R1: Hardware acceptance complete", | Configuration field | Sets label to "Unitree R1: Hardware acceptance complete",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2014 | "description": "hardware acceptance NOT_ACCEPTED", | Configuration field | Sets description to "hardware acceptance NOT_ACCEPTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2015 | "type": "bool", | Configuration field | Sets type to "bool",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2016 | "effective_value": false, | Configuration field | Sets effective_value to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2017 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2018 | "default_value": null, | Configuration field | Sets default_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2019 | "source": "runtime", | Configuration field | Sets source to "runtime",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2020 | "units": null, | Configuration field | Sets units to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2021 | "editable": false, | Configuration field | Sets editable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2022 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2023 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2024 | "persistable": false, | Configuration field | Sets persistable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2025 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2026 | "env": null, | Configuration field | Sets env to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2027 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2028 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2029 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2030 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2031 | "read_only_reason": "A runtime / safety fact, never a setting" | Configuration field | Sets read_only_reason to "A runtime / safety fact, never a setting". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2032 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 2033 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 2034 | "key": "protected.unitree_r1.prerequisite.commands_enabled", | Configuration field | Sets key to "protected.unitree_r1.prerequisite.commands_enabled",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2035 | "domain": "protected", | Configuration field | Sets domain to "protected",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2036 | "robot_id": "unitree_r1", | Configuration field | Sets robot_id to "unitree_r1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2037 | "label": "Unitree R1: R1 commands enabled", | Configuration field | Sets label to "Unitree R1: R1 commands enabled",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2038 | "description": "adapter command_execution_enabled (off in the registry)", | Configuration field | Sets description to "adapter command_execution_enabled (off in the registry)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2039 | "type": "bool", | Configuration field | Sets type to "bool",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2040 | "effective_value": false, | Configuration field | Sets effective_value to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2041 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2042 | "default_value": null, | Configuration field | Sets default_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2043 | "source": "runtime", | Configuration field | Sets source to "runtime",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2044 | "units": null, | Configuration field | Sets units to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2045 | "editable": false, | Configuration field | Sets editable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2046 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2047 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2048 | "persistable": false, | Configuration field | Sets persistable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2049 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2050 | "env": null, | Configuration field | Sets env to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2051 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2052 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2053 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2054 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2055 | "read_only_reason": "A runtime / safety fact, never a setting" | Configuration field | Sets read_only_reason to "A runtime / safety fact, never a setting". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2056 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 2057 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 2058 | "key": "protected.unitree_r1.prerequisite.runtime_loaded", | Configuration field | Sets key to "protected.unitree_r1.prerequisite.runtime_loaded",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2059 | "domain": "protected", | Configuration field | Sets domain to "protected",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2060 | "robot_id": "unitree_r1", | Configuration field | Sets robot_id to "unitree_r1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2061 | "label": "Unitree R1: R1Robot runtime loaded", | Configuration field | Sets label to "Unitree R1: R1Robot runtime loaded",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2062 | "description": "", | Configuration field | Sets description to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2063 | "type": "bool", | Configuration field | Sets type to "bool",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2064 | "effective_value": false, | Configuration field | Sets effective_value to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2065 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2066 | "default_value": null, | Configuration field | Sets default_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2067 | "source": "runtime", | Configuration field | Sets source to "runtime",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2068 | "units": null, | Configuration field | Sets units to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2069 | "editable": false, | Configuration field | Sets editable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2070 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2071 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2072 | "persistable": false, | Configuration field | Sets persistable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2073 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2074 | "env": null, | Configuration field | Sets env to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2075 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2076 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2077 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2078 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2079 | "read_only_reason": "A runtime / safety fact, never a setting" | Configuration field | Sets read_only_reason to "A runtime / safety fact, never a setting". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2080 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 2081 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 2082 | "key": "protected.unitree_r1.prerequisite.initialized", | Configuration field | Sets key to "protected.unitree_r1.prerequisite.initialized",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2083 | "domain": "protected", | Configuration field | Sets domain to "protected",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2084 | "robot_id": "unitree_r1", | Configuration field | Sets robot_id to "unitree_r1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2085 | "label": "Unitree R1: R1 command client initialized", | Configuration field | Sets label to "Unitree R1: R1 command client initialized",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2086 | "description": "unknown: runtime not loaded", | Configuration field | Sets description to "unknown: runtime not loaded",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2087 | "type": "bool", | Configuration field | Sets type to "bool",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2088 | "effective_value": null, | Configuration field | Sets effective_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2089 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2090 | "default_value": null, | Configuration field | Sets default_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2091 | "source": "runtime", | Configuration field | Sets source to "runtime",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2092 | "units": null, | Configuration field | Sets units to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2093 | "editable": false, | Configuration field | Sets editable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2094 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2095 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2096 | "persistable": false, | Configuration field | Sets persistable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2097 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2098 | "env": null, | Configuration field | Sets env to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2099 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2100 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2101 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2102 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2103 | "read_only_reason": "A runtime / safety fact, never a setting" | Configuration field | Sets read_only_reason to "A runtime / safety fact, never a setting". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2104 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 2105 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 2106 | "key": "protected.unitree_r1.prerequisite.armed", | Configuration field | Sets key to "protected.unitree_r1.prerequisite.armed",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2107 | "domain": "protected", | Configuration field | Sets domain to "protected",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2108 | "robot_id": "unitree_r1", | Configuration field | Sets robot_id to "unitree_r1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2109 | "label": "Unitree R1: R1 command session armed", | Configuration field | Sets label to "Unitree R1: R1 command session armed",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2110 | "description": "unknown: runtime not loaded", | Configuration field | Sets description to "unknown: runtime not loaded",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2111 | "type": "bool", | Configuration field | Sets type to "bool",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2112 | "effective_value": null, | Configuration field | Sets effective_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2113 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2114 | "default_value": null, | Configuration field | Sets default_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2115 | "source": "runtime", | Configuration field | Sets source to "runtime",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2116 | "units": null, | Configuration field | Sets units to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2117 | "editable": false, | Configuration field | Sets editable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2118 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2119 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2120 | "persistable": false, | Configuration field | Sets persistable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2121 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2122 | "env": null, | Configuration field | Sets env to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2123 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2124 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2125 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2126 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2127 | "read_only_reason": "A runtime / safety fact, never a setting" | Configuration field | Sets read_only_reason to "A runtime / safety fact, never a setting". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2128 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 2129 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 2130 | "key": "protected.unitree_r1.prerequisite.dds_owned", | Configuration field | Sets key to "protected.unitree_r1.prerequisite.dds_owned",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2131 | "domain": "protected", | Configuration field | Sets domain to "protected",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2132 | "robot_id": "unitree_r1", | Configuration field | Sets robot_id to "unitree_r1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2133 | "label": "Unitree R1: DDS owned by this process", | Configuration field | Sets label to "Unitree R1: DDS owned by this process",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2134 | "description": "", | Configuration field | Sets description to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2135 | "type": "bool", | Configuration field | Sets type to "bool",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2136 | "effective_value": false, | Configuration field | Sets effective_value to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2137 | "configured_value": null, | Configuration field | Sets configured_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2138 | "default_value": null, | Configuration field | Sets default_value to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2139 | "source": "runtime", | Configuration field | Sets source to "runtime",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2140 | "units": null, | Configuration field | Sets units to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2141 | "editable": false, | Configuration field | Sets editable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2142 | "restart_required": false, | Configuration field | Sets restart_required to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2143 | "pending_restart": false, | Configuration field | Sets pending_restart to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2144 | "persistable": false, | Configuration field | Sets persistable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2145 | "sensitive": false, | Configuration field | Sets sensitive to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2146 | "env": null, | Configuration field | Sets env to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2147 | "enum_values": null, | Configuration field | Sets enum_values to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2148 | "minimum": null, | Configuration field | Sets minimum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2149 | "maximum": null, | Configuration field | Sets maximum to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2150 | "pattern": null, | Configuration field | Sets pattern to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2151 | "read_only_reason": "A runtime / safety fact, never a setting" | Configuration field | Sets read_only_reason to "A runtime / safety fact, never a setting". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2152 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 2153 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 2154 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 2155 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 2156 | "issues": [], | Configuration field | Sets issues to [],. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2157 | "persistence": { | Configuration field | Sets persistence to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2158 | "enabled": false, | Configuration field | Sets enabled to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2159 | "location": "", | Configuration field | Sets location to "",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2160 | "loaded": false, | Configuration field | Sets loaded to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2161 | "detail": "Configured values are kept in memory only (lost on restart)" | Configuration field | Sets detail to "Configured values are kept in memory only (lost on restart)". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2162 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 2163 | "browser_local": [ | Configuration field | Sets browser_local to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 2164 | "ui.theme", | Statement / continuation | Contributes "ui.theme", to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2165 | "ui.sidebar_collapsed" | Statement / continuation | Contributes "ui.sidebar_collapsed" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 2166 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 2167 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-22e53fb005b390"></a>

#### 10.648 Booster_T2/dashboard/frontend/src/test/fixtures/health_mock.json

- Package and format — · json · test/development. 382 lines.
- Role health mock — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```json
    1  {
    2    "status": "ok",
    3    "version": "0.1.0",
    4    "mode": "MOCK",
    5    "uptime_s": 0.0,
    6    "ros_link": "MOCK",
    7    "server_time": 1791058526636.71,
    8    "backend": {
    9      "level": "HEALTHY",
   10      "version": "0.1.0",
   11      "uptime_s": 0.0,
   12      "detail": "Serving API"
   13    },
   14    "active_robot_id": "booster_t2",
   15    "runtime_owner_robot_id": "booster_t2",
   16    "level": "HEALTHY",
   17    "robots": [
   18      {
   19        "robot_id": "booster_t2",
   20        "server_time": 1791058526635.6543,
   21        "name": "Booster T2",
   22        "integration_state": "active",
   23        "selectable": true,
   24        "selected": true,
   25        "status": "CONNECTED",
   26        "level": "HEALTHY",
   27        "detail": "Mock feed: simulated robot data",
   28        "runtime": {
   29          "robot_id": "booster_t2",
   30          "server_time": 1791058526635.6045,
   31          "selected": true,
   32          "runtime_owner": true,
   33          "adapter_attached": true,
   34          "runtime_state": "RUNNING",
   35          "runtime_loaded": true,
   36          "transport_initialized": null,
   37          "state_reception_started": null,
   38          "connection_state": "CONNECTED",
   39          "hops": [
   40            {
   41              "key": "feed",
   42              "label": "Mock feed",
   43              "state": "CONNECTED",
   44              "detail": "Simulated bridge and robot topics; ROS 2 and the robot are not used",
   45              "command_path": true
   46            }
   47          ],
   48          "telemetry": {
   49            "received": true,
   50            "last_update": 1791058526626.207,
   51            "age_ms": 8,
   52            "stale": false,
   53            "stale_after_ms": 1000
   54          },
   55          "commands_enabled": true,
   56          "command_block_code": null,
   57          "command_block_reason": null,
   58          "command_permissions": [
   59            {
   60              "kind": "movement",
   61              "allowed": true,
   62              "code": null,
   63              "reason": null,
   64              "message": null
   65            },
   66            {
   67              "kind": "stop",
   68              "allowed": true,
   69              "code": null,
   70              "reason": null,
   71              "message": null
   72            },
   73            {
   74              "kind": "software",
   75              "allowed": true,
   76              "code": null,
   77              "reason": null,
   78              "message": null
   79            }
   80          ],
   81          "physical_commands_enabled": false,
   82          "data_source": "MOCK",
   83          "execution_mode": "MOCK",
   84          "releasable": false,
   85          "release_detail": "The Booster feed can be stopped, but this backend's services are bound to its paths; restart the backend to host another robot's runtime",
   86          "detail": "Mock feed: simulated robot data",
   87          "last_transition": 1791058526625.3572,
   88          "error": null
   89        },
   90        "capabilities": [
   91          {
   92            "key": "telemetry",
   93            "support": "supported",
   94            "available": true,
   95            "detail": "MOCK telemetry path"
   96          },
   97          {
   98            "key": "teleop",
   99            "support": "supported",
  100            "available": true,
  101            "detail": "MOCK teleop path"
  102          },
  103          {
  104            "key": "motions",
  105            "support": "supported",
  106            "available": true,
  107            "detail": "MOCK motions path"
  108          },
  109          {
  110            "key": "sensors",
  111            "support": "supported",
  112            "available": null,
  113            "detail": "Supported; no dashboard path yet"
  114          },
  115          {
  116            "key": "perception",
  117            "support": "unsupported",
  118            "available": null,
  119            "detail": "Not provided by this robot"
  120          },
  121          {
  122            "key": "navigation",
  123            "support": "unsupported",
  124            "available": null,
  125            "detail": "Not provided by this robot"
  126          },
  127          {
  128            "key": "manipulation",
  129            "support": "supported",
  130            "available": null,
  131            "detail": "Supported; no dashboard path yet"
  132          },
  133          {
  134            "key": "audio",
  135            "support": "unsupported",
  136            "available": null,
  137            "detail": "Not provided by this robot"
  138          },
  139          {
  140            "key": "ai",
  141            "support": "unsupported",
  142            "available": null,
  143            "detail": "Not provided by this robot"
  144          }
  145        ],
  146        "issues": [
  147          {
  148            "code": "DATA_SIMULATED",
  149            "severity": "INFO",
  150            "message": "Mock mode: all robot data is simulated",
  151            "subsystem": "dashboard",
  152            "retryable": false,
  153            "timestamp": 1791058526635.2104
  154          }
  155        ],
  156        "extensions": {
  157          "subsystems": [
  158            {
  159              "key": "robot",
  160              "label": "Robot",
  161              "state": "MOCK",
  162              "detail": "Simulated robot topics"
  163            },
  164            {
  165              "key": "ros",
  166              "label": "ROS 2",
  167              "state": "MOCK",
  168              "detail": "Simulated topics"
  169            },
  170            {
  171              "key": "backend",
  172              "label": "Backend",
  173              "state": "OK",
  174              "detail": "Serving API"
  175            },
  176            {
  177              "key": "network",
  178              "label": "Network",
  179              "state": "MOCK",
  180              "detail": "Simulated"
  181            },
  182            {
  183              "key": "sensors",
  184              "label": "Sensors",
  185              "state": "MOCK",
  186              "detail": "Simulated IMU and joints"
  187            },
  188            {
  189              "key": "perception",
  190              "label": "Perception",
  191              "state": "NOT_CONFIGURED",
  192              "detail": "Not integrated yet"
  193            },
  194            {
  195              "key": "navigation",
  196              "label": "Navigation",
  197              "state": "NOT_CONFIGURED",
  198              "detail": "Not integrated yet"
  199            },
  200            {
  201              "key": "ai",
  202              "label": "AI",
  203              "state": "NOT_CONFIGURED",
  204              "detail": "Not integrated yet"
  205            }
  206          ],
  207          "application_state": "ACTIVE",
  208          "execution": "DRY_RUN"
  209        }
  210      },
  211      {
  212        "robot_id": "unitree_r1",
  213        "server_time": 1791058526636.5325,
  214        "name": "Unitree R1",
  215        "integration_state": "available",
  216        "selectable": true,
  217        "selected": false,
  218        "status": "OFFLINE",
  219        "level": "UNKNOWN",
  220        "detail": "no network interface configured (DASHBOARD_UNITREE_R1_INTERFACE)",
  221        "runtime": {
  222          "robot_id": "unitree_r1",
  223          "server_time": 1791058526636.4973,
  224          "selected": false,
  225          "runtime_owner": false,
  226          "adapter_attached": false,
  227          "runtime_state": "UNAVAILABLE",
  228          "runtime_loaded": false,
  229          "transport_initialized": false,
  230          "state_reception_started": false,
  231          "connection_state": "OFFLINE",
  232          "hops": [
  233            {
  234              "key": "runtime",
  235              "label": "R1 runtime",
  236              "state": "OFFLINE",
  237              "detail": "Not loaded",
  238              "command_path": true
  239            },
  240            {
  241              "key": "dds",
  242              "label": "DDS",
  243              "state": "OFFLINE",
  244              "detail": "Not initialized by this process",
  245              "command_path": true
  246            }
  247          ],
  248          "telemetry": null,
  249          "commands_enabled": false,
  250          "command_block_code": "ROBOT_COMMAND_TARGET_MISMATCH",
  251          "command_block_reason": "Unitree R1 is not the active robot; its commands are refused",
  252          "command_permissions": [
  253            {
  254              "kind": "movement",
  255              "allowed": false,
  256              "code": "ROBOT_COMMAND_TARGET_MISMATCH",
  257              "reason": "commands_disabled",
  258              "message": "Unitree R1 is not the active robot; its commands are refused"
  259            },
  260            {
  261              "kind": "stop",
  262              "allowed": false,
  263              "code": "ROBOT_COMMAND_TARGET_MISMATCH",
  264              "reason": "commands_disabled",
  265              "message": "Unitree R1 is not the active robot; its commands are refused"
  266            },
  267            {
  268              "kind": "software",
  269              "allowed": false,
  270              "code": "ROBOT_COMMAND_TARGET_MISMATCH",
  271              "reason": "commands_disabled",
  272              "message": "Unitree R1 is not the active robot; its commands are refused"
  273            }
  274          ],
  275          "physical_commands_enabled": false,
  276          "data_source": null,
  277          "execution_mode": null,
  278          "releasable": true,
  279          "release_detail": null,
  280          "detail": "no network interface configured (DASHBOARD_UNITREE_R1_INTERFACE)",
  281          "last_transition": null,
  282          "error": null
  283        },
  284        "capabilities": [
  285          {
  286            "key": "telemetry",
  287            "support": "integration_pending",
  288            "available": false,
  289            "detail": "Unitree R1: telemetry integration is pending"
  290          },
  291          {
  292            "key": "teleop",
  293            "support": "integration_pending",
  294            "available": false,
  295            "detail": "Unitree R1: teleop integration is pending"
  296          },
  297          {
  298            "key": "motions",
  299            "support": "test_later",
  300            "available": true,
  301            "detail": "motions path"
  302          },
  303          {
  304            "key": "sensors",
  305            "support": "integration_pending",
  306            "available": null,
  307            "detail": "The robot has it; the dashboard does not integrate it yet"
  308          },
  309          {
  310            "key": "perception",
  311            "support": "unsupported",
  312            "available": null,
  313            "detail": "Not provided by this robot"
  314          },
  315          {
  316            "key": "navigation",
  317            "support": "unsupported",
  318            "available": null,
  319            "detail": "Not provided by this robot"
  320          },
  321          {
  322            "key": "manipulation",
  323            "support": "unsupported",
  324            "available": null,
  325            "detail": "Not provided by this robot"
  326          },
  327          {
  328            "key": "audio",
  329            "support": "unsupported",
  330            "available": null,
  331            "detail": "Not provided by this robot"
  332          },
  333          {
  334            "key": "ai",
  335            "support": "unsupported",
  336            "available": null,
  337            "detail": "Not provided by this robot"
  338          }
  339        ],
  340        "issues": [
  341          {
  342            "code": "INTERFACE_NOT_CONFIGURED",
  343            "severity": "INFO",
  344            "message": "R1 runtime unavailable: no network interface configured (DASHBOARD_UNITREE_R1_INTERFACE)",
  345            "subsystem": "runtime",
  346            "retryable": false,
  347            "timestamp": 1791058526635.7969
  348          },
  349          {
  350            "code": "RUNTIME_NOT_LOADED",
  351            "severity": "INFO",
  352            "message": "R1Robot runtime not loaded in this backend process",
  353            "subsystem": "runtime",
  354            "retryable": false,
  355            "timestamp": 1791058526635.7969
  356          },
  357          {
  358            "code": "CAPABILITY_INTEGRATION_PENDING",
  359            "severity": "INFO",
  360            "message": "Not integrated in the dashboard yet: telemetry, teleop, sensors",
  361            "subsystem": "capabilities",
  362            "retryable": false,
  363            "timestamp": 1791058526636.5325
  364          },
  365          {
  366            "code": "CAPABILITY_TEST_LATER",
  367            "severity": "INFO",
  368            "message": "Implemented, hardware test later: motions",
  369            "subsystem": "capabilities",
  370            "retryable": false,
  371            "timestamp": 1791058526636.5325
  372          }
  373        ],
  374        "extensions": {
  375          "network_interface": null,
  376          "initialize_dds": false,
  377          "hardware_tested": false,
  378          "physical_state_reception": "test_later"
  379        }
  380      }
  381    ]
  382  }
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 2 | "status": "ok", | Configuration field | Sets status to "ok",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 3 | "version": "0.1.0", | Configuration field | Sets version to "0.1.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 4 | "mode": "MOCK", | Configuration field | Sets mode to "MOCK",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 5 | "uptime_s": 0.0, | Configuration field | Sets uptime_s to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 6 | "ros_link": "MOCK", | Configuration field | Sets ros_link to "MOCK",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 7 | "server_time": 1791058526636.71, | Configuration field | Sets server_time to 1791058526636.71,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 8 | "backend": { | Configuration field | Sets backend to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 9 | "level": "HEALTHY", | Configuration field | Sets level to "HEALTHY",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 10 | "version": "0.1.0", | Configuration field | Sets version to "0.1.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 11 | "uptime_s": 0.0, | Configuration field | Sets uptime_s to 0.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 12 | "detail": "Serving API" | Configuration field | Sets detail to "Serving API". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 13 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 14 | "active_robot_id": "booster_t2", | Configuration field | Sets active_robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 15 | "runtime_owner_robot_id": "booster_t2", | Configuration field | Sets runtime_owner_robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 16 | "level": "HEALTHY", | Configuration field | Sets level to "HEALTHY",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 17 | "robots": [ | Configuration field | Sets robots to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 18 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 19 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 20 | "server_time": 1791058526635.6543, | Configuration field | Sets server_time to 1791058526635.6543,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 21 | "name": "Booster T2", | Configuration field | Sets name to "Booster T2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 22 | "integration_state": "active", | Configuration field | Sets integration_state to "active",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 23 | "selectable": true, | Configuration field | Sets selectable to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 24 | "selected": true, | Configuration field | Sets selected to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 25 | "status": "CONNECTED", | Configuration field | Sets status to "CONNECTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 26 | "level": "HEALTHY", | Configuration field | Sets level to "HEALTHY",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 27 | "detail": "Mock feed: simulated robot data", | Configuration field | Sets detail to "Mock feed: simulated robot data",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 28 | "runtime": { | Configuration field | Sets runtime to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 29 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 30 | "server_time": 1791058526635.6045, | Configuration field | Sets server_time to 1791058526635.6045,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 31 | "selected": true, | Configuration field | Sets selected to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 32 | "runtime_owner": true, | Configuration field | Sets runtime_owner to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 33 | "adapter_attached": true, | Configuration field | Sets adapter_attached to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 34 | "runtime_state": "RUNNING", | Configuration field | Sets runtime_state to "RUNNING",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 35 | "runtime_loaded": true, | Configuration field | Sets runtime_loaded to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 36 | "transport_initialized": null, | Configuration field | Sets transport_initialized to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 37 | "state_reception_started": null, | Configuration field | Sets state_reception_started to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 38 | "connection_state": "CONNECTED", | Configuration field | Sets connection_state to "CONNECTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 39 | "hops": [ | Configuration field | Sets hops to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 40 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 41 | "key": "feed", | Configuration field | Sets key to "feed",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 42 | "label": "Mock feed", | Configuration field | Sets label to "Mock feed",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 43 | "state": "CONNECTED", | Configuration field | Sets state to "CONNECTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 44 | "detail": "Simulated bridge and robot topics; ROS 2 and the robot are not used", | Configuration field | Sets detail to "Simulated bridge and robot topics; ROS 2 and the robot are not used",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 45 | "command_path": true | Configuration field | Sets command_path to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 46 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 47 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 48 | "telemetry": { | Configuration field | Sets telemetry to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 49 | "received": true, | Configuration field | Sets received to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 50 | "last_update": 1791058526626.207, | Configuration field | Sets last_update to 1791058526626.207,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 51 | "age_ms": 8, | Configuration field | Sets age_ms to 8,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 52 | "stale": false, | Configuration field | Sets stale to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 53 | "stale_after_ms": 1000 | Configuration field | Sets stale_after_ms to 1000. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 54 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 55 | "commands_enabled": true, | Configuration field | Sets commands_enabled to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 56 | "command_block_code": null, | Configuration field | Sets command_block_code to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 57 | "command_block_reason": null, | Configuration field | Sets command_block_reason to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 58 | "command_permissions": [ | Configuration field | Sets command_permissions to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 59 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 60 | "kind": "movement", | Configuration field | Sets kind to "movement",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 61 | "allowed": true, | Configuration field | Sets allowed to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 62 | "code": null, | Configuration field | Sets code to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 63 | "reason": null, | Configuration field | Sets reason to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 64 | "message": null | Configuration field | Sets message to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 65 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 66 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 67 | "kind": "stop", | Configuration field | Sets kind to "stop",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 68 | "allowed": true, | Configuration field | Sets allowed to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 69 | "code": null, | Configuration field | Sets code to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 70 | "reason": null, | Configuration field | Sets reason to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 71 | "message": null | Configuration field | Sets message to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 72 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 73 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 74 | "kind": "software", | Configuration field | Sets kind to "software",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 75 | "allowed": true, | Configuration field | Sets allowed to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 76 | "code": null, | Configuration field | Sets code to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 77 | "reason": null, | Configuration field | Sets reason to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 78 | "message": null | Configuration field | Sets message to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 79 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 80 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 81 | "physical_commands_enabled": false, | Configuration field | Sets physical_commands_enabled to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 82 | "data_source": "MOCK", | Configuration field | Sets data_source to "MOCK",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 83 | "execution_mode": "MOCK", | Configuration field | Sets execution_mode to "MOCK",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 84 | "releasable": false, | Configuration field | Sets releasable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 85 | "release_detail": "The Booster feed can be stopped, but this backend's services are bound to its paths; restart the backend to host another robot's runtime", | Configuration field | Sets release_detail to "The Booster feed can be stopped, but this backend's services are bound to its paths; restart the backend to host another robot's runtime",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 86 | "detail": "Mock feed: simulated robot data", | Configuration field | Sets detail to "Mock feed: simulated robot data",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 87 | "last_transition": 1791058526625.3572, | Configuration field | Sets last_transition to 1791058526625.3572,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 88 | "error": null | Configuration field | Sets error to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 89 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 90 | "capabilities": [ | Configuration field | Sets capabilities to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 91 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 92 | "key": "telemetry", | Configuration field | Sets key to "telemetry",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 93 | "support": "supported", | Configuration field | Sets support to "supported",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 94 | "available": true, | Configuration field | Sets available to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 95 | "detail": "MOCK telemetry path" | Configuration field | Sets detail to "MOCK telemetry path". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 96 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 97 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 98 | "key": "teleop", | Configuration field | Sets key to "teleop",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 99 | "support": "supported", | Configuration field | Sets support to "supported",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 100 | "available": true, | Configuration field | Sets available to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 101 | "detail": "MOCK teleop path" | Configuration field | Sets detail to "MOCK teleop path". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 102 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 103 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 104 | "key": "motions", | Configuration field | Sets key to "motions",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 105 | "support": "supported", | Configuration field | Sets support to "supported",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 106 | "available": true, | Configuration field | Sets available to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 107 | "detail": "MOCK motions path" | Configuration field | Sets detail to "MOCK motions path". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 108 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 109 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 110 | "key": "sensors", | Configuration field | Sets key to "sensors",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 111 | "support": "supported", | Configuration field | Sets support to "supported",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 112 | "available": null, | Configuration field | Sets available to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 113 | "detail": "Supported; no dashboard path yet" | Configuration field | Sets detail to "Supported; no dashboard path yet". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 114 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 115 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 116 | "key": "perception", | Configuration field | Sets key to "perception",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 117 | "support": "unsupported", | Configuration field | Sets support to "unsupported",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 118 | "available": null, | Configuration field | Sets available to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 119 | "detail": "Not provided by this robot" | Configuration field | Sets detail to "Not provided by this robot". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 120 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 121 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 122 | "key": "navigation", | Configuration field | Sets key to "navigation",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 123 | "support": "unsupported", | Configuration field | Sets support to "unsupported",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 124 | "available": null, | Configuration field | Sets available to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 125 | "detail": "Not provided by this robot" | Configuration field | Sets detail to "Not provided by this robot". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 126 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 127 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 128 | "key": "manipulation", | Configuration field | Sets key to "manipulation",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 129 | "support": "supported", | Configuration field | Sets support to "supported",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 130 | "available": null, | Configuration field | Sets available to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 131 | "detail": "Supported; no dashboard path yet" | Configuration field | Sets detail to "Supported; no dashboard path yet". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 132 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 133 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 134 | "key": "audio", | Configuration field | Sets key to "audio",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 135 | "support": "unsupported", | Configuration field | Sets support to "unsupported",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 136 | "available": null, | Configuration field | Sets available to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 137 | "detail": "Not provided by this robot" | Configuration field | Sets detail to "Not provided by this robot". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 138 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 139 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 140 | "key": "ai", | Configuration field | Sets key to "ai",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 141 | "support": "unsupported", | Configuration field | Sets support to "unsupported",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 142 | "available": null, | Configuration field | Sets available to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 143 | "detail": "Not provided by this robot" | Configuration field | Sets detail to "Not provided by this robot". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 144 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 145 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 146 | "issues": [ | Configuration field | Sets issues to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 147 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 148 | "code": "DATA_SIMULATED", | Configuration field | Sets code to "DATA_SIMULATED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 149 | "severity": "INFO", | Configuration field | Sets severity to "INFO",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 150 | "message": "Mock mode: all robot data is simulated", | Configuration field | Sets message to "Mock mode: all robot data is simulated",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 151 | "subsystem": "dashboard", | Configuration field | Sets subsystem to "dashboard",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 152 | "retryable": false, | Configuration field | Sets retryable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 153 | "timestamp": 1791058526635.2104 | Configuration field | Sets timestamp to 1791058526635.2104. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 154 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 155 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 156 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 157 | "subsystems": [ | Configuration field | Sets subsystems to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 158 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 159 | "key": "robot", | Configuration field | Sets key to "robot",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 160 | "label": "Robot", | Configuration field | Sets label to "Robot",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 161 | "state": "MOCK", | Configuration field | Sets state to "MOCK",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 162 | "detail": "Simulated robot topics" | Configuration field | Sets detail to "Simulated robot topics". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 163 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 164 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 165 | "key": "ros", | Configuration field | Sets key to "ros",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 166 | "label": "ROS 2", | Configuration field | Sets label to "ROS 2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 167 | "state": "MOCK", | Configuration field | Sets state to "MOCK",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 168 | "detail": "Simulated topics" | Configuration field | Sets detail to "Simulated topics". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 169 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 170 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 171 | "key": "backend", | Configuration field | Sets key to "backend",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 172 | "label": "Backend", | Configuration field | Sets label to "Backend",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 173 | "state": "OK", | Configuration field | Sets state to "OK",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 174 | "detail": "Serving API" | Configuration field | Sets detail to "Serving API". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 175 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 176 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 177 | "key": "network", | Configuration field | Sets key to "network",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 178 | "label": "Network", | Configuration field | Sets label to "Network",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 179 | "state": "MOCK", | Configuration field | Sets state to "MOCK",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 180 | "detail": "Simulated" | Configuration field | Sets detail to "Simulated". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 181 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 182 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 183 | "key": "sensors", | Configuration field | Sets key to "sensors",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 184 | "label": "Sensors", | Configuration field | Sets label to "Sensors",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 185 | "state": "MOCK", | Configuration field | Sets state to "MOCK",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 186 | "detail": "Simulated IMU and joints" | Configuration field | Sets detail to "Simulated IMU and joints". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 187 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 188 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 189 | "key": "perception", | Configuration field | Sets key to "perception",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 190 | "label": "Perception", | Configuration field | Sets label to "Perception",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 191 | "state": "NOT_CONFIGURED", | Configuration field | Sets state to "NOT_CONFIGURED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 192 | "detail": "Not integrated yet" | Configuration field | Sets detail to "Not integrated yet". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 193 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 194 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 195 | "key": "navigation", | Configuration field | Sets key to "navigation",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 196 | "label": "Navigation", | Configuration field | Sets label to "Navigation",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 197 | "state": "NOT_CONFIGURED", | Configuration field | Sets state to "NOT_CONFIGURED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 198 | "detail": "Not integrated yet" | Configuration field | Sets detail to "Not integrated yet". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 199 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 200 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 201 | "key": "ai", | Configuration field | Sets key to "ai",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 202 | "label": "AI", | Configuration field | Sets label to "AI",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 203 | "state": "NOT_CONFIGURED", | Configuration field | Sets state to "NOT_CONFIGURED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 204 | "detail": "Not integrated yet" | Configuration field | Sets detail to "Not integrated yet". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 205 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 206 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 207 | "application_state": "ACTIVE", | Configuration field | Sets application_state to "ACTIVE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 208 | "execution": "DRY_RUN" | Configuration field | Sets execution to "DRY_RUN". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 209 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 210 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 211 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 212 | "robot_id": "unitree_r1", | Configuration field | Sets robot_id to "unitree_r1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 213 | "server_time": 1791058526636.5325, | Configuration field | Sets server_time to 1791058526636.5325,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 214 | "name": "Unitree R1", | Configuration field | Sets name to "Unitree R1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 215 | "integration_state": "available", | Configuration field | Sets integration_state to "available",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 216 | "selectable": true, | Configuration field | Sets selectable to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 217 | "selected": false, | Configuration field | Sets selected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 218 | "status": "OFFLINE", | Configuration field | Sets status to "OFFLINE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 219 | "level": "UNKNOWN", | Configuration field | Sets level to "UNKNOWN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 220 | "detail": "no network interface configured (DASHBOARD_UNITREE_R1_INTERFACE)", | Configuration field | Sets detail to "no network interface configured (DASHBOARD_UNITREE_R1_INTERFACE)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 221 | "runtime": { | Configuration field | Sets runtime to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 222 | "robot_id": "unitree_r1", | Configuration field | Sets robot_id to "unitree_r1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 223 | "server_time": 1791058526636.4973, | Configuration field | Sets server_time to 1791058526636.4973,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 224 | "selected": false, | Configuration field | Sets selected to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 225 | "runtime_owner": false, | Configuration field | Sets runtime_owner to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 226 | "adapter_attached": false, | Configuration field | Sets adapter_attached to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 227 | "runtime_state": "UNAVAILABLE", | Configuration field | Sets runtime_state to "UNAVAILABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 228 | "runtime_loaded": false, | Configuration field | Sets runtime_loaded to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 229 | "transport_initialized": false, | Configuration field | Sets transport_initialized to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 230 | "state_reception_started": false, | Configuration field | Sets state_reception_started to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 231 | "connection_state": "OFFLINE", | Configuration field | Sets connection_state to "OFFLINE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 232 | "hops": [ | Configuration field | Sets hops to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 233 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 234 | "key": "runtime", | Configuration field | Sets key to "runtime",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 235 | "label": "R1 runtime", | Configuration field | Sets label to "R1 runtime",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 236 | "state": "OFFLINE", | Configuration field | Sets state to "OFFLINE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 237 | "detail": "Not loaded", | Configuration field | Sets detail to "Not loaded",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 238 | "command_path": true | Configuration field | Sets command_path to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 239 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 240 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 241 | "key": "dds", | Configuration field | Sets key to "dds",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 242 | "label": "DDS", | Configuration field | Sets label to "DDS",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 243 | "state": "OFFLINE", | Configuration field | Sets state to "OFFLINE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 244 | "detail": "Not initialized by this process", | Configuration field | Sets detail to "Not initialized by this process",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 245 | "command_path": true | Configuration field | Sets command_path to true. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 246 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 247 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 248 | "telemetry": null, | Configuration field | Sets telemetry to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 249 | "commands_enabled": false, | Configuration field | Sets commands_enabled to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 250 | "command_block_code": "ROBOT_COMMAND_TARGET_MISMATCH", | Configuration field | Sets command_block_code to "ROBOT_COMMAND_TARGET_MISMATCH",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 251 | "command_block_reason": "Unitree R1 is not the active robot; its commands are refused", | Configuration field | Sets command_block_reason to "Unitree R1 is not the active robot; its commands are refused",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 252 | "command_permissions": [ | Configuration field | Sets command_permissions to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 253 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 254 | "kind": "movement", | Configuration field | Sets kind to "movement",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 255 | "allowed": false, | Configuration field | Sets allowed to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 256 | "code": "ROBOT_COMMAND_TARGET_MISMATCH", | Configuration field | Sets code to "ROBOT_COMMAND_TARGET_MISMATCH",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 257 | "reason": "commands_disabled", | Configuration field | Sets reason to "commands_disabled",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 258 | "message": "Unitree R1 is not the active robot; its commands are refused" | Configuration field | Sets message to "Unitree R1 is not the active robot; its commands are refused". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 259 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 260 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 261 | "kind": "stop", | Configuration field | Sets kind to "stop",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 262 | "allowed": false, | Configuration field | Sets allowed to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 263 | "code": "ROBOT_COMMAND_TARGET_MISMATCH", | Configuration field | Sets code to "ROBOT_COMMAND_TARGET_MISMATCH",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 264 | "reason": "commands_disabled", | Configuration field | Sets reason to "commands_disabled",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 265 | "message": "Unitree R1 is not the active robot; its commands are refused" | Configuration field | Sets message to "Unitree R1 is not the active robot; its commands are refused". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 266 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 267 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 268 | "kind": "software", | Configuration field | Sets kind to "software",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 269 | "allowed": false, | Configuration field | Sets allowed to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 270 | "code": "ROBOT_COMMAND_TARGET_MISMATCH", | Configuration field | Sets code to "ROBOT_COMMAND_TARGET_MISMATCH",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 271 | "reason": "commands_disabled", | Configuration field | Sets reason to "commands_disabled",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 272 | "message": "Unitree R1 is not the active robot; its commands are refused" | Configuration field | Sets message to "Unitree R1 is not the active robot; its commands are refused". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 273 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 274 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 275 | "physical_commands_enabled": false, | Configuration field | Sets physical_commands_enabled to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 276 | "data_source": null, | Configuration field | Sets data_source to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 277 | "execution_mode": null, | Configuration field | Sets execution_mode to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 278 | "releasable": true, | Configuration field | Sets releasable to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 279 | "release_detail": null, | Configuration field | Sets release_detail to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 280 | "detail": "no network interface configured (DASHBOARD_UNITREE_R1_INTERFACE)", | Configuration field | Sets detail to "no network interface configured (DASHBOARD_UNITREE_R1_INTERFACE)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 281 | "last_transition": null, | Configuration field | Sets last_transition to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 282 | "error": null | Configuration field | Sets error to null. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 283 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 284 | "capabilities": [ | Configuration field | Sets capabilities to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 285 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 286 | "key": "telemetry", | Configuration field | Sets key to "telemetry",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 287 | "support": "integration_pending", | Configuration field | Sets support to "integration_pending",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 288 | "available": false, | Configuration field | Sets available to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 289 | "detail": "Unitree R1: telemetry integration is pending" | Configuration field | Sets detail to "Unitree R1: telemetry integration is pending". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 290 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 291 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 292 | "key": "teleop", | Configuration field | Sets key to "teleop",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 293 | "support": "integration_pending", | Configuration field | Sets support to "integration_pending",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 294 | "available": false, | Configuration field | Sets available to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 295 | "detail": "Unitree R1: teleop integration is pending" | Configuration field | Sets detail to "Unitree R1: teleop integration is pending". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 296 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 297 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 298 | "key": "motions", | Configuration field | Sets key to "motions",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 299 | "support": "test_later", | Configuration field | Sets support to "test_later",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 300 | "available": true, | Configuration field | Sets available to true,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 301 | "detail": "motions path" | Configuration field | Sets detail to "motions path". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 302 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 303 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 304 | "key": "sensors", | Configuration field | Sets key to "sensors",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 305 | "support": "integration_pending", | Configuration field | Sets support to "integration_pending",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 306 | "available": null, | Configuration field | Sets available to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 307 | "detail": "The robot has it; the dashboard does not integrate it yet" | Configuration field | Sets detail to "The robot has it; the dashboard does not integrate it yet". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 308 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 309 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 310 | "key": "perception", | Configuration field | Sets key to "perception",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 311 | "support": "unsupported", | Configuration field | Sets support to "unsupported",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 312 | "available": null, | Configuration field | Sets available to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 313 | "detail": "Not provided by this robot" | Configuration field | Sets detail to "Not provided by this robot". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 314 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 315 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 316 | "key": "navigation", | Configuration field | Sets key to "navigation",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 317 | "support": "unsupported", | Configuration field | Sets support to "unsupported",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 318 | "available": null, | Configuration field | Sets available to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 319 | "detail": "Not provided by this robot" | Configuration field | Sets detail to "Not provided by this robot". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 320 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 321 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 322 | "key": "manipulation", | Configuration field | Sets key to "manipulation",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 323 | "support": "unsupported", | Configuration field | Sets support to "unsupported",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 324 | "available": null, | Configuration field | Sets available to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 325 | "detail": "Not provided by this robot" | Configuration field | Sets detail to "Not provided by this robot". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 326 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 327 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 328 | "key": "audio", | Configuration field | Sets key to "audio",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 329 | "support": "unsupported", | Configuration field | Sets support to "unsupported",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 330 | "available": null, | Configuration field | Sets available to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 331 | "detail": "Not provided by this robot" | Configuration field | Sets detail to "Not provided by this robot". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 332 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 333 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 334 | "key": "ai", | Configuration field | Sets key to "ai",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 335 | "support": "unsupported", | Configuration field | Sets support to "unsupported",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 336 | "available": null, | Configuration field | Sets available to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 337 | "detail": "Not provided by this robot" | Configuration field | Sets detail to "Not provided by this robot". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 338 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 339 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 340 | "issues": [ | Configuration field | Sets issues to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 341 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 342 | "code": "INTERFACE_NOT_CONFIGURED", | Configuration field | Sets code to "INTERFACE_NOT_CONFIGURED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 343 | "severity": "INFO", | Configuration field | Sets severity to "INFO",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 344 | "message": "R1 runtime unavailable: no network interface configured (DASHBOARD_UNITREE_R1_INTERFACE)", | Configuration field | Sets message to "R1 runtime unavailable: no network interface configured (DASHBOARD_UNITREE_R1_INTERFACE)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 345 | "subsystem": "runtime", | Configuration field | Sets subsystem to "runtime",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 346 | "retryable": false, | Configuration field | Sets retryable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 347 | "timestamp": 1791058526635.7969 | Configuration field | Sets timestamp to 1791058526635.7969. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 348 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 349 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 350 | "code": "RUNTIME_NOT_LOADED", | Configuration field | Sets code to "RUNTIME_NOT_LOADED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 351 | "severity": "INFO", | Configuration field | Sets severity to "INFO",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 352 | "message": "R1Robot runtime not loaded in this backend process", | Configuration field | Sets message to "R1Robot runtime not loaded in this backend process",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 353 | "subsystem": "runtime", | Configuration field | Sets subsystem to "runtime",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 354 | "retryable": false, | Configuration field | Sets retryable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 355 | "timestamp": 1791058526635.7969 | Configuration field | Sets timestamp to 1791058526635.7969. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 356 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 357 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 358 | "code": "CAPABILITY_INTEGRATION_PENDING", | Configuration field | Sets code to "CAPABILITY_INTEGRATION_PENDING",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 359 | "severity": "INFO", | Configuration field | Sets severity to "INFO",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 360 | "message": "Not integrated in the dashboard yet: telemetry, teleop, sensors", | Configuration field | Sets message to "Not integrated in the dashboard yet: telemetry, teleop, sensors",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 361 | "subsystem": "capabilities", | Configuration field | Sets subsystem to "capabilities",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 362 | "retryable": false, | Configuration field | Sets retryable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 363 | "timestamp": 1791058526636.5325 | Configuration field | Sets timestamp to 1791058526636.5325. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 364 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 365 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 366 | "code": "CAPABILITY_TEST_LATER", | Configuration field | Sets code to "CAPABILITY_TEST_LATER",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 367 | "severity": "INFO", | Configuration field | Sets severity to "INFO",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 368 | "message": "Implemented, hardware test later: motions", | Configuration field | Sets message to "Implemented, hardware test later: motions",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 369 | "subsystem": "capabilities", | Configuration field | Sets subsystem to "capabilities",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 370 | "retryable": false, | Configuration field | Sets retryable to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 371 | "timestamp": 1791058526636.5325 | Configuration field | Sets timestamp to 1791058526636.5325. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 372 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 373 | ], | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 374 | "extensions": { | Configuration field | Sets extensions to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 375 | "network_interface": null, | Configuration field | Sets network_interface to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 376 | "initialize_dds": false, | Configuration field | Sets initialize_dds to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 377 | "hardware_tested": false, | Configuration field | Sets hardware_tested to false,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 378 | "physical_state_reception": "test_later" | Configuration field | Sets physical_state_reception to "test_later". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 379 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 380 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 381 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 382 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

<a id="f-b17f8c05c02eb7"></a>

#### 10.649 Booster_T2/dashboard/frontend/src/test/fixtures/logs_mixed.json

- Package and format — · json · test/development. 429 lines.
- Role logs mixed — Dashboard web frontend/backend, camera decoding, safety/teleop UI or a fixture.
- Entry Loaded as configuration/data or inspected.
- References No local static filename match.
- Referenced by No incoming static filename match.

**Original source with line numbers**

```json
    1  [
    2    {
    3      "seq": 1,
    4      "timestamp": 1790000000000.0,
    5      "severity": "INFO",
    6      "subsystem": "runtime",
    7      "message": "booster_t2 runtime: UNLOADED -> LOADING",
    8      "robot_id": "booster_t2",
    9      "category": "runtime",
   10      "code": "runtime_transition",
   11      "request_id": null,
   12      "task_id": null,
   13      "session_id": null,
   14      "execution_mode": null,
   15      "source": "dashboard",
   16      "details": {
   17        "from": "UNLOADED",
   18        "to": "LOADING"
   19      }
   20    },
   21    {
   22      "seq": 2,
   23      "timestamp": 1790000001000.0,
   24      "severity": "INFO",
   25      "subsystem": "runtime",
   26      "message": "booster_t2 runtime: LOADING -> LOADED",
   27      "robot_id": "booster_t2",
   28      "category": "runtime",
   29      "code": "runtime_transition",
   30      "request_id": null,
   31      "task_id": null,
   32      "session_id": null,
   33      "execution_mode": null,
   34      "source": "dashboard",
   35      "details": {
   36        "from": "LOADING",
   37        "to": "LOADED"
   38      }
   39    },
   40    {
   41      "seq": 3,
   42      "timestamp": 1790000002000.0,
   43      "severity": "INFO",
   44      "subsystem": "dashboard",
   45      "message": "Backend 0.1.0 started in ROS mode",
   46      "robot_id": null,
   47      "category": "backend",
   48      "code": "backend_started",
   49      "request_id": null,
   50      "task_id": null,
   51      "session_id": null,
   52      "execution_mode": null,
   53      "source": "dashboard",
   54      "details": {}
   55    },
   56    {
   57      "seq": 4,
   58      "timestamp": 1790000003000.0,
   59      "severity": "INFO",
   60      "subsystem": "runtime",
   61      "message": "booster_t2 runtime: LOADED -> STARTING",
   62      "robot_id": "booster_t2",
   63      "category": "runtime",
   64      "code": "runtime_transition",
   65      "request_id": null,
   66      "task_id": null,
   67      "session_id": null,
   68      "execution_mode": null,
   69      "source": "dashboard",
   70      "details": {
   71        "from": "LOADED",
   72        "to": "STARTING"
   73      }
   74    },
   75    {
   76      "seq": 5,
   77      "timestamp": 1790000004000.0,
   78      "severity": "INFO",
   79      "subsystem": "runtime",
   80      "message": "booster_t2 runtime: STARTING -> RUNNING",
   81      "robot_id": "booster_t2",
   82      "category": "runtime",
   83      "code": "runtime_transition",
   84      "request_id": null,
   85      "task_id": null,
   86      "session_id": null,
   87      "execution_mode": null,
   88      "source": "dashboard",
   89      "details": {
   90        "from": "STARTING",
   91        "to": "RUNNING"
   92      }
   93    },
   94    {
   95      "seq": 6,
   96      "timestamp": 1790000005000.0,
   97      "severity": "INFO",
   98      "subsystem": "ros",
   99      "message": "Backend<->ROS link: CONNECTED",
  100      "robot_id": "booster_t2",
  101      "category": "connection",
  102      "code": "state_transition",
  103      "request_id": null,
  104      "task_id": null,
  105      "session_id": null,
  106      "execution_mode": "ROS",
  107      "source": "dashboard",
  108      "details": {
  109        "to": "CONNECTED"
  110      }
  111    },
  112    {
  113      "seq": 7,
  114      "timestamp": 1790000006000.0,
  115      "severity": "INFO",
  116      "subsystem": "application",
  117      "message": "Application state: UNKNOWN",
  118      "robot_id": "booster_t2",
  119      "category": "runtime",
  120      "code": "state_transition",
  121      "request_id": null,
  122      "task_id": null,
  123      "session_id": null,
  124      "execution_mode": "ROS",
  125      "source": "dashboard",
  126      "details": {
  127        "to": "UNKNOWN"
  128      }
  129    },
  130    {
  131      "seq": 8,
  132      "timestamp": 1790000007000.0,
  133      "severity": "INFO",
  134      "subsystem": "execution",
  135      "message": "Execution state: UNAVAILABLE",
  136      "robot_id": "booster_t2",
  137      "category": "safety",
  138      "code": "state_transition",
  139      "request_id": null,
  140      "task_id": null,
  141      "session_id": null,
  142      "execution_mode": "ROS",
  143      "source": "dashboard",
  144      "details": {
  145        "to": "UNAVAILABLE"
  146      }
  147    },
  148    {
  149      "seq": 9,
  150      "timestamp": 1790000008000.0,
  151      "severity": "INFO",
  152      "subsystem": "robot",
  153      "message": "Robot link: CONNECTED",
  154      "robot_id": "booster_t2",
  155      "category": "connection",
  156      "code": "state_transition",
  157      "request_id": null,
  158      "task_id": null,
  159      "session_id": null,
  160      "execution_mode": "ROS",
  161      "source": "dashboard",
  162      "details": {
  163        "to": "CONNECTED"
  164      }
  165    },
  166    {
  167      "seq": 10,
  168      "timestamp": 1790000009000.0,
  169      "severity": "INFO",
  170      "subsystem": "robot",
  171      "message": "Fall state: NO_DATA",
  172      "robot_id": "booster_t2",
  173      "category": "safety",
  174      "code": "state_transition",
  175      "request_id": null,
  176      "task_id": null,
  177      "session_id": null,
  178      "execution_mode": "ROS",
  179      "source": "dashboard",
  180      "details": {
  181        "to": "NO_DATA"
  182      }
  183    },
  184    {
  185      "seq": 11,
  186      "timestamp": 1790000010000.0,
  187      "severity": "INFO",
  188      "subsystem": "robot",
  189      "message": "Robot mode: PREPARE",
  190      "robot_id": "booster_t2",
  191      "category": "health",
  192      "code": "state_transition",
  193      "request_id": null,
  194      "task_id": null,
  195      "session_id": null,
  196      "execution_mode": "ROS",
  197      "source": "dashboard",
  198      "details": {
  199        "to": "PREPARE"
  200      }
  201    },
  202    {
  203      "seq": 12,
  204      "timestamp": 1790000011000.0,
  205      "severity": "INFO",
  206      "subsystem": "teleop",
  207      "message": "Teleop state: UNAVAILABLE",
  208      "robot_id": "booster_t2",
  209      "category": "teleop",
  210      "code": "state_transition",
  211      "request_id": null,
  212      "task_id": null,
  213      "session_id": null,
  214      "execution_mode": "ROS",
  215      "source": "dashboard",
  216      "details": {
  217        "to": "UNAVAILABLE"
  218      }
  219    },
  220    {
  221      "seq": 13,
  222      "timestamp": 1790000012000.0,
  223      "severity": "INFO",
  224      "subsystem": "ros",
  225      "message": "Topic bridge status: NO_DATA",
  226      "robot_id": "booster_t2",
  227      "category": "connection",
  228      "code": "state_transition",
  229      "request_id": null,
  230      "task_id": null,
  231      "session_id": null,
  232      "execution_mode": "ROS",
  233      "source": "dashboard",
  234      "details": {
  235        "to": "NO_DATA"
  236      }
  237    },
  238    {
  239      "seq": 14,
  240      "timestamp": 1790000013000.0,
  241      "severity": "INFO",
  242      "subsystem": "ros",
  243      "message": "Topic teleop status: NO_DATA",
  244      "robot_id": "booster_t2",
  245      "category": "connection",
  246      "code": "state_transition",
  247      "request_id": null,
  248      "task_id": null,
  249      "session_id": null,
  250      "execution_mode": "ROS",
  251      "source": "dashboard",
  252      "details": {
  253        "to": "NO_DATA"
  254      }
  255    },
  256    {
  257      "seq": 15,
  258      "timestamp": 1790000014000.0,
  259      "severity": "INFO",
  260      "subsystem": "teleop",
  261      "message": "cmd_vel forwarded: vx=0.2 vy=0.0 vyaw=0.0",
  262      "robot_id": "booster_t2",
  263      "category": "teleop",
  264      "code": "command_forwarded",
  265      "request_id": "web-1",
  266      "task_id": null,
  267      "session_id": null,
  268      "execution_mode": "DRY_RUN",
  269      "source": "dashboard",
  270      "details": {
  271        "command": "cmd_vel"
  272      }
  273    },
  274    {
  275      "seq": 16,
  276      "timestamp": 1790000015000.0,
  277      "severity": "INFO",
  278      "subsystem": "motions",
  279      "message": "booster_t2 dry_run Wave Hand (web-2): VALIDATED",
  280      "robot_id": "booster_t2",
  281      "category": "motion",
  282      "code": "motion_validated",
  283      "request_id": "web-2",
  284      "task_id": null,
  285      "session_id": null,
  286      "execution_mode": "dry_run",
  287      "source": "dashboard",
  288      "details": {
  289        "action_id": "wave_hand",
  290        "backend": "validation",
  291        "physical": false
  292      }
  293    },
  294    {
  295      "seq": 17,
  296      "timestamp": 1790000016000.0,
  297      "severity": "INFO",
  298      "subsystem": "ai",
  299      "message": "AI task proposed for booster_t2: READY, 3 step(s)",
  300      "robot_id": "booster_t2",
  301      "category": "ai",
  302      "code": "task_proposed",
  303      "request_id": null,
  304      "task_id": "booster_t2-task-1",
  305      "session_id": null,
  306      "execution_mode": "dry_run",
  307      "source": "dashboard",
  308      "details": {
  309        "status": "READY",
  310        "planner": "mock"
  311      }
  312    },
  313    {
  314      "seq": 18,
  315      "timestamp": 1790000017000.0,
  316      "severity": "INFO",
  317      "subsystem": "motions",
  318      "message": "booster_t2 dry_run Wave Hand (booster_t2-task-1-s2): VALIDATED",
  319      "robot_id": "booster_t2",
  320      "category": "motion",
  321      "code": "motion_validated",
  322      "request_id": "booster_t2-task-1-s2",
  323      "task_id": null,
  324      "session_id": null,
  325      "execution_mode": "dry_run",
  326      "source": "dashboard",
  327      "details": {
  328        "action_id": "wave_hand",
  329        "backend": "validation",
  330        "physical": false
  331      }
  332    },
  333    {
  334      "seq": 19,
  335      "timestamp": 1790000018000.0,
  336      "severity": "INFO",
  337      "subsystem": "ai",
  338      "message": "AI task run on booster_t2: COMPLETED",
  339      "robot_id": "booster_t2",
  340      "category": "ai",
  341      "code": "task_run",
  342      "request_id": null,
  343      "task_id": "booster_t2-task-1",
  344      "session_id": null,
  345      "execution_mode": "dry_run",
  346      "source": "dashboard",
  347      "details": {
  348        "status": "COMPLETED",
  349        "dispatched_requests": [
  350          "booster_t2-task-1-s2"
  351        ]
  352      }
  353    },
  354    {
  355      "seq": 20,
  356      "timestamp": 1790000019000.0,
  357      "severity": "INFO",
  358      "subsystem": "replay",
  359      "message": "Replay session fixture-session imported as s.replay.jsonl",
  360      "robot_id": "unitree_r1",
  361      "category": "replay",
  362      "code": "replay_imported",
  363      "request_id": null,
  364      "task_id": null,
  365      "session_id": "fixture-session",
  366      "execution_mode": null,
  367      "source": "dashboard",
  368      "details": {
  369        "frames": 1
  370      }
  371    },
  372    {
  373      "seq": 21,
  374      "timestamp": 1790000020000.0,
  375      "severity": "INFO",
  376      "subsystem": "runtime",
  377      "message": "Active robot: booster_t2 -> unitree_r1 (runtime owner: booster_t2; no runtime moved)",
  378      "robot_id": null,
  379      "category": "runtime",
  380      "code": "active_robot_changed",
  381      "request_id": null,
  382      "task_id": null,
  383      "session_id": null,
  384      "execution_mode": null,
  385      "source": "dashboard",
  386      "details": {
  387        "from": "booster_t2",
  388        "to": "unitree_r1"
  389      }
  390    },
  391    {
  392      "seq": 22,
  393      "timestamp": 1790000021000.0,
  394      "severity": "INFO",
  395      "subsystem": "motions",
  396      "message": "unitree_r1 dry_run Wave Hand (continuous) (web-3): VALIDATED",
  397      "robot_id": "unitree_r1",
  398      "category": "motion",
  399      "code": "motion_validated",
  400      "request_id": "web-3",
  401      "task_id": null,
  402      "session_id": null,
  403      "execution_mode": "dry_run",
  404      "source": "dashboard",
  405      "details": {
  406        "action_id": "wave_hand_continuous",
  407        "backend": "validation",
  408        "physical": false
  409      }
  410    },
  411    {
  412      "seq": 23,
  413      "timestamp": 1790000022000.0,
  414      "severity": "ERROR",
  415      "subsystem": "backend",
  416      "message": "<script>alert(1)</script> password=[REDACTED]",
  417      "robot_id": null,
  418      "category": "backend",
  419      "code": null,
  420      "request_id": null,
  421      "task_id": null,
  422      "session_id": null,
  423      "execution_mode": null,
  424      "source": "dashboard",
  425      "details": {
  426        "token": "[REDACTED]"
  427      }
  428    }
  429  ]
```

**Line annotations**

| Line | Original code | Syntax | Function | Runtime behavior | Related code |
| --- | --- | --- | --- | --- | --- |
| 1 | [ | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 2 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 3 | "seq": 1, | Configuration field | Sets seq to 1,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 4 | "timestamp": 1790000000000.0, | Configuration field | Sets timestamp to 1790000000000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 5 | "severity": "INFO", | Configuration field | Sets severity to "INFO",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 6 | "subsystem": "runtime", | Configuration field | Sets subsystem to "runtime",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 7 | "message": "booster_t2 runtime: UNLOADED -&gt; LOADING", | Configuration field | Sets message to "booster_t2 runtime: UNLOADED -&gt; LOADING",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 8 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 9 | "category": "runtime", | Configuration field | Sets category to "runtime",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 10 | "code": "runtime_transition", | Configuration field | Sets code to "runtime_transition",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 11 | "request_id": null, | Configuration field | Sets request_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 12 | "task_id": null, | Configuration field | Sets task_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 13 | "session_id": null, | Configuration field | Sets session_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 14 | "execution_mode": null, | Configuration field | Sets execution_mode to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 15 | "source": "dashboard", | Configuration field | Sets source to "dashboard",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 16 | "details": { | Configuration field | Sets details to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 17 | "from": "UNLOADED", | Configuration field | Sets from to "UNLOADED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 18 | "to": "LOADING" | Configuration field | Sets to to "LOADING". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 19 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 20 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 21 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 22 | "seq": 2, | Configuration field | Sets seq to 2,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 23 | "timestamp": 1790000001000.0, | Configuration field | Sets timestamp to 1790000001000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 24 | "severity": "INFO", | Configuration field | Sets severity to "INFO",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 25 | "subsystem": "runtime", | Configuration field | Sets subsystem to "runtime",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 26 | "message": "booster_t2 runtime: LOADING -&gt; LOADED", | Configuration field | Sets message to "booster_t2 runtime: LOADING -&gt; LOADED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 27 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 28 | "category": "runtime", | Configuration field | Sets category to "runtime",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 29 | "code": "runtime_transition", | Configuration field | Sets code to "runtime_transition",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 30 | "request_id": null, | Configuration field | Sets request_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 31 | "task_id": null, | Configuration field | Sets task_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 32 | "session_id": null, | Configuration field | Sets session_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 33 | "execution_mode": null, | Configuration field | Sets execution_mode to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 34 | "source": "dashboard", | Configuration field | Sets source to "dashboard",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 35 | "details": { | Configuration field | Sets details to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 36 | "from": "LOADING", | Configuration field | Sets from to "LOADING",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 37 | "to": "LOADED" | Configuration field | Sets to to "LOADED". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 38 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 39 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 40 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 41 | "seq": 3, | Configuration field | Sets seq to 3,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 42 | "timestamp": 1790000002000.0, | Configuration field | Sets timestamp to 1790000002000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 43 | "severity": "INFO", | Configuration field | Sets severity to "INFO",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 44 | "subsystem": "dashboard", | Configuration field | Sets subsystem to "dashboard",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 45 | "message": "Backend 0.1.0 started in ROS mode", | Configuration field | Sets message to "Backend 0.1.0 started in ROS mode",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 46 | "robot_id": null, | Configuration field | Sets robot_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 47 | "category": "backend", | Configuration field | Sets category to "backend",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 48 | "code": "backend_started", | Configuration field | Sets code to "backend_started",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 49 | "request_id": null, | Configuration field | Sets request_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 50 | "task_id": null, | Configuration field | Sets task_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 51 | "session_id": null, | Configuration field | Sets session_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 52 | "execution_mode": null, | Configuration field | Sets execution_mode to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 53 | "source": "dashboard", | Configuration field | Sets source to "dashboard",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 54 | "details": {} | Configuration field | Sets details to {}. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 55 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 56 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 57 | "seq": 4, | Configuration field | Sets seq to 4,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 58 | "timestamp": 1790000003000.0, | Configuration field | Sets timestamp to 1790000003000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 59 | "severity": "INFO", | Configuration field | Sets severity to "INFO",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 60 | "subsystem": "runtime", | Configuration field | Sets subsystem to "runtime",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 61 | "message": "booster_t2 runtime: LOADED -&gt; STARTING", | Configuration field | Sets message to "booster_t2 runtime: LOADED -&gt; STARTING",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 62 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 63 | "category": "runtime", | Configuration field | Sets category to "runtime",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 64 | "code": "runtime_transition", | Configuration field | Sets code to "runtime_transition",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 65 | "request_id": null, | Configuration field | Sets request_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 66 | "task_id": null, | Configuration field | Sets task_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 67 | "session_id": null, | Configuration field | Sets session_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 68 | "execution_mode": null, | Configuration field | Sets execution_mode to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 69 | "source": "dashboard", | Configuration field | Sets source to "dashboard",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 70 | "details": { | Configuration field | Sets details to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 71 | "from": "LOADED", | Configuration field | Sets from to "LOADED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 72 | "to": "STARTING" | Configuration field | Sets to to "STARTING". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 73 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 74 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 75 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 76 | "seq": 5, | Configuration field | Sets seq to 5,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 77 | "timestamp": 1790000004000.0, | Configuration field | Sets timestamp to 1790000004000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 78 | "severity": "INFO", | Configuration field | Sets severity to "INFO",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 79 | "subsystem": "runtime", | Configuration field | Sets subsystem to "runtime",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 80 | "message": "booster_t2 runtime: STARTING -&gt; RUNNING", | Configuration field | Sets message to "booster_t2 runtime: STARTING -&gt; RUNNING",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 81 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 82 | "category": "runtime", | Configuration field | Sets category to "runtime",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 83 | "code": "runtime_transition", | Configuration field | Sets code to "runtime_transition",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 84 | "request_id": null, | Configuration field | Sets request_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 85 | "task_id": null, | Configuration field | Sets task_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 86 | "session_id": null, | Configuration field | Sets session_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 87 | "execution_mode": null, | Configuration field | Sets execution_mode to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 88 | "source": "dashboard", | Configuration field | Sets source to "dashboard",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 89 | "details": { | Configuration field | Sets details to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 90 | "from": "STARTING", | Configuration field | Sets from to "STARTING",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 91 | "to": "RUNNING" | Configuration field | Sets to to "RUNNING". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 92 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 93 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 94 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 95 | "seq": 6, | Configuration field | Sets seq to 6,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 96 | "timestamp": 1790000005000.0, | Configuration field | Sets timestamp to 1790000005000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 97 | "severity": "INFO", | Configuration field | Sets severity to "INFO",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 98 | "subsystem": "ros", | Configuration field | Sets subsystem to "ros",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 99 | "message": "Backend&lt;-&gt;ROS link: CONNECTED", | Configuration field | Sets message to "Backend&lt;-&gt;ROS link: CONNECTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 100 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 101 | "category": "connection", | Configuration field | Sets category to "connection",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 102 | "code": "state_transition", | Configuration field | Sets code to "state_transition",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 103 | "request_id": null, | Configuration field | Sets request_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 104 | "task_id": null, | Configuration field | Sets task_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 105 | "session_id": null, | Configuration field | Sets session_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 106 | "execution_mode": "ROS", | Configuration field | Sets execution_mode to "ROS",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 107 | "source": "dashboard", | Configuration field | Sets source to "dashboard",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 108 | "details": { | Configuration field | Sets details to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 109 | "to": "CONNECTED" | Configuration field | Sets to to "CONNECTED". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 110 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 111 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 112 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 113 | "seq": 7, | Configuration field | Sets seq to 7,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 114 | "timestamp": 1790000006000.0, | Configuration field | Sets timestamp to 1790000006000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 115 | "severity": "INFO", | Configuration field | Sets severity to "INFO",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 116 | "subsystem": "application", | Configuration field | Sets subsystem to "application",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 117 | "message": "Application state: UNKNOWN", | Configuration field | Sets message to "Application state: UNKNOWN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 118 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 119 | "category": "runtime", | Configuration field | Sets category to "runtime",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 120 | "code": "state_transition", | Configuration field | Sets code to "state_transition",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 121 | "request_id": null, | Configuration field | Sets request_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 122 | "task_id": null, | Configuration field | Sets task_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 123 | "session_id": null, | Configuration field | Sets session_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 124 | "execution_mode": "ROS", | Configuration field | Sets execution_mode to "ROS",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 125 | "source": "dashboard", | Configuration field | Sets source to "dashboard",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 126 | "details": { | Configuration field | Sets details to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 127 | "to": "UNKNOWN" | Configuration field | Sets to to "UNKNOWN". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 128 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 129 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 130 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 131 | "seq": 8, | Configuration field | Sets seq to 8,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 132 | "timestamp": 1790000007000.0, | Configuration field | Sets timestamp to 1790000007000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 133 | "severity": "INFO", | Configuration field | Sets severity to "INFO",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 134 | "subsystem": "execution", | Configuration field | Sets subsystem to "execution",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 135 | "message": "Execution state: UNAVAILABLE", | Configuration field | Sets message to "Execution state: UNAVAILABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 136 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 137 | "category": "safety", | Configuration field | Sets category to "safety",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 138 | "code": "state_transition", | Configuration field | Sets code to "state_transition",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 139 | "request_id": null, | Configuration field | Sets request_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 140 | "task_id": null, | Configuration field | Sets task_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 141 | "session_id": null, | Configuration field | Sets session_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 142 | "execution_mode": "ROS", | Configuration field | Sets execution_mode to "ROS",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 143 | "source": "dashboard", | Configuration field | Sets source to "dashboard",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 144 | "details": { | Configuration field | Sets details to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 145 | "to": "UNAVAILABLE" | Configuration field | Sets to to "UNAVAILABLE". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 146 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 147 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 148 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 149 | "seq": 9, | Configuration field | Sets seq to 9,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 150 | "timestamp": 1790000008000.0, | Configuration field | Sets timestamp to 1790000008000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 151 | "severity": "INFO", | Configuration field | Sets severity to "INFO",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 152 | "subsystem": "robot", | Configuration field | Sets subsystem to "robot",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 153 | "message": "Robot link: CONNECTED", | Configuration field | Sets message to "Robot link: CONNECTED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 154 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 155 | "category": "connection", | Configuration field | Sets category to "connection",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 156 | "code": "state_transition", | Configuration field | Sets code to "state_transition",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 157 | "request_id": null, | Configuration field | Sets request_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 158 | "task_id": null, | Configuration field | Sets task_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 159 | "session_id": null, | Configuration field | Sets session_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 160 | "execution_mode": "ROS", | Configuration field | Sets execution_mode to "ROS",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 161 | "source": "dashboard", | Configuration field | Sets source to "dashboard",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 162 | "details": { | Configuration field | Sets details to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 163 | "to": "CONNECTED" | Configuration field | Sets to to "CONNECTED". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 164 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 165 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 166 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 167 | "seq": 10, | Configuration field | Sets seq to 10,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 168 | "timestamp": 1790000009000.0, | Configuration field | Sets timestamp to 1790000009000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 169 | "severity": "INFO", | Configuration field | Sets severity to "INFO",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 170 | "subsystem": "robot", | Configuration field | Sets subsystem to "robot",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 171 | "message": "Fall state: NO_DATA", | Configuration field | Sets message to "Fall state: NO_DATA",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 172 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 173 | "category": "safety", | Configuration field | Sets category to "safety",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 174 | "code": "state_transition", | Configuration field | Sets code to "state_transition",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 175 | "request_id": null, | Configuration field | Sets request_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 176 | "task_id": null, | Configuration field | Sets task_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 177 | "session_id": null, | Configuration field | Sets session_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 178 | "execution_mode": "ROS", | Configuration field | Sets execution_mode to "ROS",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 179 | "source": "dashboard", | Configuration field | Sets source to "dashboard",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 180 | "details": { | Configuration field | Sets details to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 181 | "to": "NO_DATA" | Configuration field | Sets to to "NO_DATA". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 182 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 183 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 184 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 185 | "seq": 11, | Configuration field | Sets seq to 11,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 186 | "timestamp": 1790000010000.0, | Configuration field | Sets timestamp to 1790000010000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 187 | "severity": "INFO", | Configuration field | Sets severity to "INFO",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 188 | "subsystem": "robot", | Configuration field | Sets subsystem to "robot",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 189 | "message": "Robot mode: PREPARE", | Configuration field | Sets message to "Robot mode: PREPARE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 190 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 191 | "category": "health", | Configuration field | Sets category to "health",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 192 | "code": "state_transition", | Configuration field | Sets code to "state_transition",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 193 | "request_id": null, | Configuration field | Sets request_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 194 | "task_id": null, | Configuration field | Sets task_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 195 | "session_id": null, | Configuration field | Sets session_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 196 | "execution_mode": "ROS", | Configuration field | Sets execution_mode to "ROS",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 197 | "source": "dashboard", | Configuration field | Sets source to "dashboard",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 198 | "details": { | Configuration field | Sets details to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 199 | "to": "PREPARE" | Configuration field | Sets to to "PREPARE". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 200 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 201 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 202 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 203 | "seq": 12, | Configuration field | Sets seq to 12,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 204 | "timestamp": 1790000011000.0, | Configuration field | Sets timestamp to 1790000011000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 205 | "severity": "INFO", | Configuration field | Sets severity to "INFO",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 206 | "subsystem": "teleop", | Configuration field | Sets subsystem to "teleop",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 207 | "message": "Teleop state: UNAVAILABLE", | Configuration field | Sets message to "Teleop state: UNAVAILABLE",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 208 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 209 | "category": "teleop", | Configuration field | Sets category to "teleop",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 210 | "code": "state_transition", | Configuration field | Sets code to "state_transition",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 211 | "request_id": null, | Configuration field | Sets request_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 212 | "task_id": null, | Configuration field | Sets task_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 213 | "session_id": null, | Configuration field | Sets session_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 214 | "execution_mode": "ROS", | Configuration field | Sets execution_mode to "ROS",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 215 | "source": "dashboard", | Configuration field | Sets source to "dashboard",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 216 | "details": { | Configuration field | Sets details to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 217 | "to": "UNAVAILABLE" | Configuration field | Sets to to "UNAVAILABLE". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 218 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 219 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 220 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 221 | "seq": 13, | Configuration field | Sets seq to 13,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 222 | "timestamp": 1790000012000.0, | Configuration field | Sets timestamp to 1790000012000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 223 | "severity": "INFO", | Configuration field | Sets severity to "INFO",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 224 | "subsystem": "ros", | Configuration field | Sets subsystem to "ros",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 225 | "message": "Topic bridge status: NO_DATA", | Configuration field | Sets message to "Topic bridge status: NO_DATA",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 226 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 227 | "category": "connection", | Configuration field | Sets category to "connection",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 228 | "code": "state_transition", | Configuration field | Sets code to "state_transition",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 229 | "request_id": null, | Configuration field | Sets request_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 230 | "task_id": null, | Configuration field | Sets task_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 231 | "session_id": null, | Configuration field | Sets session_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 232 | "execution_mode": "ROS", | Configuration field | Sets execution_mode to "ROS",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 233 | "source": "dashboard", | Configuration field | Sets source to "dashboard",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 234 | "details": { | Configuration field | Sets details to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 235 | "to": "NO_DATA" | Configuration field | Sets to to "NO_DATA". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 236 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 237 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 238 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 239 | "seq": 14, | Configuration field | Sets seq to 14,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 240 | "timestamp": 1790000013000.0, | Configuration field | Sets timestamp to 1790000013000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 241 | "severity": "INFO", | Configuration field | Sets severity to "INFO",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 242 | "subsystem": "ros", | Configuration field | Sets subsystem to "ros",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 243 | "message": "Topic teleop status: NO_DATA", | Configuration field | Sets message to "Topic teleop status: NO_DATA",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 244 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 245 | "category": "connection", | Configuration field | Sets category to "connection",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 246 | "code": "state_transition", | Configuration field | Sets code to "state_transition",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 247 | "request_id": null, | Configuration field | Sets request_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 248 | "task_id": null, | Configuration field | Sets task_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 249 | "session_id": null, | Configuration field | Sets session_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 250 | "execution_mode": "ROS", | Configuration field | Sets execution_mode to "ROS",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 251 | "source": "dashboard", | Configuration field | Sets source to "dashboard",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 252 | "details": { | Configuration field | Sets details to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 253 | "to": "NO_DATA" | Configuration field | Sets to to "NO_DATA". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 254 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 255 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 256 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 257 | "seq": 15, | Configuration field | Sets seq to 15,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 258 | "timestamp": 1790000014000.0, | Configuration field | Sets timestamp to 1790000014000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 259 | "severity": "INFO", | Configuration field | Sets severity to "INFO",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 260 | "subsystem": "teleop", | Configuration field | Sets subsystem to "teleop",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 261 | "message": "cmd_vel forwarded: vx=0.2 vy=0.0 vyaw=0.0", | Configuration field | Sets message to "cmd_vel forwarded: vx=0.2 vy=0.0 vyaw=0.0",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 262 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 263 | "category": "teleop", | Configuration field | Sets category to "teleop",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 264 | "code": "command_forwarded", | Configuration field | Sets code to "command_forwarded",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 265 | "request_id": "web-1", | Configuration field | Sets request_id to "web-1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 266 | "task_id": null, | Configuration field | Sets task_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 267 | "session_id": null, | Configuration field | Sets session_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 268 | "execution_mode": "DRY_RUN", | Configuration field | Sets execution_mode to "DRY_RUN",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 269 | "source": "dashboard", | Configuration field | Sets source to "dashboard",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 270 | "details": { | Configuration field | Sets details to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 271 | "command": "cmd_vel" | Configuration field | Sets command to "cmd_vel". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 272 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 273 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 274 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 275 | "seq": 16, | Configuration field | Sets seq to 16,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 276 | "timestamp": 1790000015000.0, | Configuration field | Sets timestamp to 1790000015000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 277 | "severity": "INFO", | Configuration field | Sets severity to "INFO",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 278 | "subsystem": "motions", | Configuration field | Sets subsystem to "motions",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 279 | "message": "booster_t2 dry_run Wave Hand (web-2): VALIDATED", | Configuration field | Sets message to "booster_t2 dry_run Wave Hand (web-2): VALIDATED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 280 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 281 | "category": "motion", | Configuration field | Sets category to "motion",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 282 | "code": "motion_validated", | Configuration field | Sets code to "motion_validated",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 283 | "request_id": "web-2", | Configuration field | Sets request_id to "web-2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 284 | "task_id": null, | Configuration field | Sets task_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 285 | "session_id": null, | Configuration field | Sets session_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 286 | "execution_mode": "dry_run", | Configuration field | Sets execution_mode to "dry_run",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 287 | "source": "dashboard", | Configuration field | Sets source to "dashboard",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 288 | "details": { | Configuration field | Sets details to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 289 | "action_id": "wave_hand", | Configuration field | Sets action_id to "wave_hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 290 | "backend": "validation", | Configuration field | Sets backend to "validation",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 291 | "physical": false | Configuration field | Sets physical to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 292 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 293 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 294 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 295 | "seq": 17, | Configuration field | Sets seq to 17,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 296 | "timestamp": 1790000016000.0, | Configuration field | Sets timestamp to 1790000016000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 297 | "severity": "INFO", | Configuration field | Sets severity to "INFO",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 298 | "subsystem": "ai", | Configuration field | Sets subsystem to "ai",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 299 | "message": "AI task proposed for booster_t2: READY, 3 step(s)", | Configuration field | Sets message to "AI task proposed for booster_t2: READY, 3 step(s)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 300 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 301 | "category": "ai", | Configuration field | Sets category to "ai",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 302 | "code": "task_proposed", | Configuration field | Sets code to "task_proposed",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 303 | "request_id": null, | Configuration field | Sets request_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 304 | "task_id": "booster_t2-task-1", | Configuration field | Sets task_id to "booster_t2-task-1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 305 | "session_id": null, | Configuration field | Sets session_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 306 | "execution_mode": "dry_run", | Configuration field | Sets execution_mode to "dry_run",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 307 | "source": "dashboard", | Configuration field | Sets source to "dashboard",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 308 | "details": { | Configuration field | Sets details to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 309 | "status": "READY", | Configuration field | Sets status to "READY",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 310 | "planner": "mock" | Configuration field | Sets planner to "mock". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 311 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 312 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 313 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 314 | "seq": 18, | Configuration field | Sets seq to 18,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 315 | "timestamp": 1790000017000.0, | Configuration field | Sets timestamp to 1790000017000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 316 | "severity": "INFO", | Configuration field | Sets severity to "INFO",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 317 | "subsystem": "motions", | Configuration field | Sets subsystem to "motions",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 318 | "message": "booster_t2 dry_run Wave Hand (booster_t2-task-1-s2): VALIDATED", | Configuration field | Sets message to "booster_t2 dry_run Wave Hand (booster_t2-task-1-s2): VALIDATED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 319 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 320 | "category": "motion", | Configuration field | Sets category to "motion",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 321 | "code": "motion_validated", | Configuration field | Sets code to "motion_validated",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 322 | "request_id": "booster_t2-task-1-s2", | Configuration field | Sets request_id to "booster_t2-task-1-s2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 323 | "task_id": null, | Configuration field | Sets task_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 324 | "session_id": null, | Configuration field | Sets session_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 325 | "execution_mode": "dry_run", | Configuration field | Sets execution_mode to "dry_run",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 326 | "source": "dashboard", | Configuration field | Sets source to "dashboard",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 327 | "details": { | Configuration field | Sets details to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 328 | "action_id": "wave_hand", | Configuration field | Sets action_id to "wave_hand",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 329 | "backend": "validation", | Configuration field | Sets backend to "validation",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 330 | "physical": false | Configuration field | Sets physical to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 331 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 332 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 333 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 334 | "seq": 19, | Configuration field | Sets seq to 19,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 335 | "timestamp": 1790000018000.0, | Configuration field | Sets timestamp to 1790000018000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 336 | "severity": "INFO", | Configuration field | Sets severity to "INFO",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 337 | "subsystem": "ai", | Configuration field | Sets subsystem to "ai",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 338 | "message": "AI task run on booster_t2: COMPLETED", | Configuration field | Sets message to "AI task run on booster_t2: COMPLETED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 339 | "robot_id": "booster_t2", | Configuration field | Sets robot_id to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 340 | "category": "ai", | Configuration field | Sets category to "ai",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 341 | "code": "task_run", | Configuration field | Sets code to "task_run",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 342 | "request_id": null, | Configuration field | Sets request_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 343 | "task_id": "booster_t2-task-1", | Configuration field | Sets task_id to "booster_t2-task-1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 344 | "session_id": null, | Configuration field | Sets session_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 345 | "execution_mode": "dry_run", | Configuration field | Sets execution_mode to "dry_run",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 346 | "source": "dashboard", | Configuration field | Sets source to "dashboard",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 347 | "details": { | Configuration field | Sets details to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 348 | "status": "COMPLETED", | Configuration field | Sets status to "COMPLETED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 349 | "dispatched_requests": [ | Configuration field | Sets dispatched_requests to [. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 350 | "booster_t2-task-1-s2" | Statement / continuation | Contributes "booster_t2-task-1-s2" to the surrounding expression, declaration or configuration. | Interpreted in module / file scope; effects depend on adjacent lines. | Enclosing construct |
| 351 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 352 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 353 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 354 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 355 | "seq": 20, | Configuration field | Sets seq to 20,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 356 | "timestamp": 1790000019000.0, | Configuration field | Sets timestamp to 1790000019000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 357 | "severity": "INFO", | Configuration field | Sets severity to "INFO",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 358 | "subsystem": "replay", | Configuration field | Sets subsystem to "replay",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 359 | "message": "Replay session fixture-session imported as s.replay.jsonl", | Configuration field | Sets message to "Replay session fixture-session imported as s.replay.jsonl",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 360 | "robot_id": "unitree_r1", | Configuration field | Sets robot_id to "unitree_r1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 361 | "category": "replay", | Configuration field | Sets category to "replay",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 362 | "code": "replay_imported", | Configuration field | Sets code to "replay_imported",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 363 | "request_id": null, | Configuration field | Sets request_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 364 | "task_id": null, | Configuration field | Sets task_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 365 | "session_id": "fixture-session", | Configuration field | Sets session_id to "fixture-session",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 366 | "execution_mode": null, | Configuration field | Sets execution_mode to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 367 | "source": "dashboard", | Configuration field | Sets source to "dashboard",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 368 | "details": { | Configuration field | Sets details to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 369 | "frames": 1 | Configuration field | Sets frames to 1. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 370 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 371 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 372 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 373 | "seq": 21, | Configuration field | Sets seq to 21,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 374 | "timestamp": 1790000020000.0, | Configuration field | Sets timestamp to 1790000020000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 375 | "severity": "INFO", | Configuration field | Sets severity to "INFO",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 376 | "subsystem": "runtime", | Configuration field | Sets subsystem to "runtime",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 377 | "message": "Active robot: booster_t2 -&gt; unitree_r1 (runtime owner: booster_t2; no runtime moved)", | Configuration field | Sets message to "Active robot: booster_t2 -&gt; unitree_r1 (runtime owner: booster_t2; no runtime moved)",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 378 | "robot_id": null, | Configuration field | Sets robot_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 379 | "category": "runtime", | Configuration field | Sets category to "runtime",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 380 | "code": "active_robot_changed", | Configuration field | Sets code to "active_robot_changed",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 381 | "request_id": null, | Configuration field | Sets request_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 382 | "task_id": null, | Configuration field | Sets task_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 383 | "session_id": null, | Configuration field | Sets session_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 384 | "execution_mode": null, | Configuration field | Sets execution_mode to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 385 | "source": "dashboard", | Configuration field | Sets source to "dashboard",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 386 | "details": { | Configuration field | Sets details to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 387 | "from": "booster_t2", | Configuration field | Sets from to "booster_t2",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 388 | "to": "unitree_r1" | Configuration field | Sets to to "unitree_r1". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 389 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 390 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 391 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 392 | "seq": 22, | Configuration field | Sets seq to 22,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 393 | "timestamp": 1790000021000.0, | Configuration field | Sets timestamp to 1790000021000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 394 | "severity": "INFO", | Configuration field | Sets severity to "INFO",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 395 | "subsystem": "motions", | Configuration field | Sets subsystem to "motions",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 396 | "message": "unitree_r1 dry_run Wave Hand (continuous) (web-3): VALIDATED", | Configuration field | Sets message to "unitree_r1 dry_run Wave Hand (continuous) (web-3): VALIDATED",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 397 | "robot_id": "unitree_r1", | Configuration field | Sets robot_id to "unitree_r1",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 398 | "category": "motion", | Configuration field | Sets category to "motion",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 399 | "code": "motion_validated", | Configuration field | Sets code to "motion_validated",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 400 | "request_id": "web-3", | Configuration field | Sets request_id to "web-3",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 401 | "task_id": null, | Configuration field | Sets task_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 402 | "session_id": null, | Configuration field | Sets session_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 403 | "execution_mode": "dry_run", | Configuration field | Sets execution_mode to "dry_run",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 404 | "source": "dashboard", | Configuration field | Sets source to "dashboard",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 405 | "details": { | Configuration field | Sets details to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 406 | "action_id": "wave_hand_continuous", | Configuration field | Sets action_id to "wave_hand_continuous",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 407 | "backend": "validation", | Configuration field | Sets backend to "validation",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 408 | "physical": false | Configuration field | Sets physical to false. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 409 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 410 | }, | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 411 | { | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 412 | "seq": 23, | Configuration field | Sets seq to 23,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 413 | "timestamp": 1790000022000.0, | Configuration field | Sets timestamp to 1790000022000.0,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 414 | "severity": "ERROR", | Configuration field | Sets severity to "ERROR",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 415 | "subsystem": "backend", | Configuration field | Sets subsystem to "backend",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 416 | "message": "&lt;script&gt;alert(1)&lt;/script&gt; password=[REDACTED]", | Configuration field | Sets message to "&lt;script&gt;alert(1)&lt;/script&gt; password=[REDACTED]",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 417 | "robot_id": null, | Configuration field | Sets robot_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 418 | "category": "backend", | Configuration field | Sets category to "backend",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 419 | "code": null, | Configuration field | Sets code to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 420 | "request_id": null, | Configuration field | Sets request_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 421 | "task_id": null, | Configuration field | Sets task_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 422 | "session_id": null, | Configuration field | Sets session_id to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 423 | "execution_mode": null, | Configuration field | Sets execution_mode to null,. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 424 | "source": "dashboard", | Configuration field | Sets source to "dashboard",. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 425 | "details": { | Configuration field | Sets details to {. | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 426 | "token": "[REDACTED]" | Configuration field | Sets token to "[REDACTED]". | Read by the owning loader when this profile is selected. | Package/launch or asset loader |
| 427 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 428 | } | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |
| 429 | ] | Structural token | Delimits or preserves the shape of the enclosing block. | Interpreted with adjacent lines. | Enclosing expression or block |

